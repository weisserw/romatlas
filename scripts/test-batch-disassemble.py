#!/usr/bin/env python3
"""ROM-free protocol and batch lifecycle regressions; never calls a real agent."""
import importlib.util
import json
from pathlib import Path
import tempfile
import subprocess
import sys
from types import SimpleNamespace
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('batch', Path(__file__).with_name('batch-disassemble.py'))
batch = importlib.util.module_from_spec(spec)
spec.loader.exec_module(batch)

FAKE = '''#!/usr/bin/env python3
import json, sys
status = 'active'
for line in sys.stdin:
    msg = json.loads(line)
    method = msg['method']
    if 'id' not in msg:
        continue
    if method == 'initialize':
        assert msg['params']['capabilities']['experimentalApi']
        result = {}
    elif method == 'account/rateLimits/read':
        result = {'rateLimits': {'primary': {'usedPercent': 99, 'windowDurationMins': 300}, 'secondary': {'usedPercent': 25, 'windowDurationMins': 10080, 'resetsAt': 9999999999}}}
    elif method == 'thread/start':
        assert msg['params']['approvalPolicy'] == 'never'
        result = {'thread': {'id': 'thread-1'}}
    elif method == 'thread/goal/set':
        assert msg['params']['origin'] == 'user'
        assert len(msg['params'].get('objective', '')) <= 4000
        result = {'goal': {'status': 'active'}}
    elif method == 'thread/goal/get':
        result = {'goal': {'status': status}}
        status = 'complete'
    else:
        raise RuntimeError(method)
    print(json.dumps({'id': msg['id'], 'result': result}), flush=True)
'''


FAKE_CLAUDE = '''#!/usr/bin/env python3
import json, os, sys
config = json.load(open(os.environ['FAKE_CLAUDE_CONFIG']))
log = os.environ['FAKE_CLAUDE_CONFIG'] + '.calls'
argv = sys.argv[1:]
def emit(value):
    print(json.dumps(value), flush=True)
def usage(utilization):
    return {'type': 'rate_limit_event', 'rate_limit_info': {'status': 'allowed', 'rateLimitType': 'five_hour',
            'unifiedWindows': {'five_hour': {'utilization': 0.99, 'resetsAt': 1},
                               'seven_day': {'utilization': utilization, 'resetsAt': 4102444800}}}}
if '--max-turns' in argv:  # usage probe
    emit(usage(config['probe_utilization']))
    emit({'type': 'result', 'subtype': 'success', 'is_error': False, 'session_id': 'probe'})
    sys.exit(0)
prompt = sys.stdin.read()
calls = json.load(open(log)) if os.path.exists(log) else []
calls.append({'argv': argv, 'prompt': prompt, 'cwd': os.getcwd()})
json.dump(calls, open(log, 'w'))
session = argv[argv.index('--resume' if '--resume' in argv else '--session-id') + 1]
emit({'type': 'system', 'subtype': 'init', 'session_id': session})
emit({'type': 'assistant', 'parent_tool_use_id': None, 'message': {'id': 'm%d' % len(calls), 'content': [
      {'type': 'text', 'text': 'working'}, {'type': 'tool_use', 'id': 'agent-1', 'name': 'Agent', 'input': {'prompt': 'private'}}],
      'usage': {'input_tokens': 10, 'output_tokens': config.get('output_tokens', 5)}}})
emit({'type': 'assistant', 'parent_tool_use_id': 'agent-1', 'message': {'id': 'w%d' % len(calls), 'content': [
      {'type': 'tool_use', 'id': 'bash-1', 'name': 'Bash', 'input': {'command': 'private'}}], 'usage': {'output_tokens': 1}}})
emit(usage(config['stream_utilization']))
status = config['statuses'][min(len(calls), len(config['statuses'])) - 1]
emit({'type': 'result', 'subtype': 'success', 'is_error': False, 'session_id': session,
      'structured_output': {'status': status, 'summary': 'run %d' % len(calls)}})
'''


ACCEPT = batch.accept_completed_disassembly


class Tests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.jobs = self.base / 'jobs'
        self.jobs.mkdir()
        self.rom = self.base / 'Example (USA).gb'
        self.rom.write_bytes(b'synthetic fixture, not a ROM')
        self.args = SimpleNamespace(binary=Path('/unused'), archives=self.base / 'archives', cleanup=True,
                                    timeout=10, model=None, full_access=False, token_budget=100, archive_repair_attempts=0,
                                    codex=str(self.base / 'codex'), claude=str(self.base / 'claude'),
                                    claims=self.base / 'claims')
        self.directory = self.jobs / batch.digest(self.rom)
        self.directory.mkdir()
        batch.save(self.directory / 'research.json', {'status': 'not_found', 'summary': 'Searched primary projects.', 'sources': []})
        # Pipeline tests use synthetic workspaces; acceptance is tested separately.
        acceptance = patch.object(batch, 'accept_completed_disassembly')
        acceptance.start()
        self.addCleanup(acceptance.stop)

    def initialize(self, rom, workspace, binary):
        workspace.mkdir()
        batch.save(workspace / 'workspace.json', {'sha256': batch.digest(rom)})
        (workspace / 'retained.txt').write_text('valuable work')
        batch.save(workspace / 'archive-options.json', {'documents': [], 'omitted_documents': []})

    def test_log_retention_compacts_completed_jobs_but_keeps_failure_details(self):
        import os
        payload = (json.dumps({'message': 'detail' * 100}) + '\n').encode() * 300
        record = {'sha256': self.directory.name, 'status': 'archived'}
        batch.save(self.directory / 'job.json', record)
        event = self.directory / 'events.jsonl'
        event.write_bytes(payload)
        (self.directory / 'workspace').mkdir()
        (self.directory / 'workspace/evidence').write_text('keep evidence')
        research = (self.directory / 'research.json').read_bytes()
        failed = self.jobs / ('a' * 64)
        failed.mkdir()
        batch.save(failed / 'job.json', {'sha256': failed.name, 'status': 'ready_to_archive', 'error': 'diagnostic'})
        failed_log = failed / 'events.jsonl'
        failed_log.write_bytes(payload)
        batch.maintain_logs(self.args, self.jobs)
        self.assertLessEqual(event.stat().st_size, batch.LOG_TAIL_BYTES)
        self.assertTrue(event.read_bytes())
        for line in event.read_text().splitlines():
            json.loads(line)
        self.assertEqual(failed_log.read_bytes(), payload)
        self.assertEqual(json.loads((self.directory / 'job.json').read_text()), record)
        self.assertEqual((self.directory / 'research.json').read_bytes(), research)
        self.assertEqual((self.directory / 'workspace/evidence').read_text(), 'keep evidence')
        os.utime(failed_log, (batch.time.time() - 8 * 86400,) * 2)
        batch.maintain_logs(self.args, self.jobs)
        self.assertLessEqual(failed_log.stat().st_size, batch.LOG_TAIL_BYTES)

    def test_global_log_budget_prunes_oldest_and_preserves_metadata(self):
        import os
        self.args.log_budget_mib = 1
        # Many diagnostic tails alone exceed the budget, exercising the final
        # pruning path as well as compaction without touching job metadata.
        paths = []
        for index in range(20):
            directory = self.jobs / f'{index:064x}'
            directory.mkdir(exist_ok=True)
            batch.save(directory / 'job.json', {'sha256': directory.name, 'status': 'new', 'error': 'keep this error'})
            path = directory / 'codex.stderr'
            path.write_bytes(b'diagnostic\n' * 6000)
            os.utime(path, (batch.time.time() - 1000 + index,) * 2)
            paths.append(path)
        batch.maintain_logs(self.args, self.jobs)
        self.assertLessEqual(sum(p.stat().st_size for p in paths if p.exists()), 1024 * 1024)
        self.assertFalse(paths[0].exists())
        self.assertTrue(paths[-1].exists())
        self.assertEqual(json.loads(paths[0].with_name('job.json').read_text())['error'], 'keep this error')

    def test_recent_log_limit_failure_is_compacted_before_retry(self):
        batch.save(self.directory / 'job.json', {'sha256': self.directory.name, 'status': 'new', 'error': 'runner log limit reached'})
        path = self.directory / 'events.jsonl'
        path.write_bytes((b'{"event":"detail"}\n') * 10000)
        batch.maintain_logs(self.args, self.jobs)
        self.assertLessEqual(path.stat().st_size, batch.LOG_TAIL_BYTES)
        self.assertTrue(path.read_bytes())

    def test_log_retention_ignores_symlinks_and_unrecognized_directories(self):
        target = self.base / 'external.log'
        target.write_bytes(b'x' * (batch.LOG_TAIL_BYTES + 100))
        (self.directory / 'events.jsonl').symlink_to(target)
        batch.save(self.directory / 'job.json', {'sha256': self.directory.name, 'status': 'archived'})
        unknown = self.jobs / 'unrelated'
        unknown.mkdir()
        (unknown / 'events.jsonl').write_bytes(target.read_bytes())
        batch.maintain_logs(self.args, self.jobs)
        self.assertEqual(target.stat().st_size, batch.LOG_TAIL_BYTES + 100)
        self.assertEqual((unknown / 'events.jsonl').stat().st_size, batch.LOG_TAIL_BYTES + 100)
        self.assertTrue((self.directory / 'events.jsonl').is_symlink())

    def test_log_timestamps_every_message_line_in_utc(self):
        import io
        output = io.StringIO()
        with patch.object(batch.time, 'strftime', return_value='2026-10-30 13:00:00 UTC'):
            batch.log('First line\n\nSecond line\n', file=output)
        self.assertEqual(output.getvalue(), '[2026-10-30 13:00:00 UTC] First line\n\n[2026-10-30 13:00:00 UTC] Second line\n')

    def test_status_reports_worker_activity_even_when_coordinator_is_quiet(self):
        with patch.object(batch.time, 'monotonic', return_value=0):
            activity = batch.Activity()
        with patch.object(batch.time, 'monotonic', return_value=10):
            activity.observe({'method': 'turn/started', 'params': {'threadId': 'worker-1'}}, 'root')
            activity.observe({'method': 'item/completed', 'params': {'threadId': 'worker-1', 'item': {'type': 'commandExecution', 'command': 'private source bytes'}}}, 'root')
        with patch.object(batch.time, 'monotonic', return_value=55):
            activity.observe({'id': 1, 'result': {'goal': {'status': 'active'}}}, 'root')
        with patch.object(batch.time, 'monotonic', return_value=60), patch('builtins.print') as output:
            activity.report('root', True)
            message = output.call_args.args[0]
            self.assertIn('1 active worker(s)', message)
            self.assertIn('worker commandExecution completed 50s ago', message)
            self.assertIn('last API response 5s ago', message)
            self.assertNotIn('private source', message)
            activity.report('root', True)
            output.assert_called_once()
        with patch.object(batch.time, 'monotonic', return_value=65):
            activity.observe({'method': 'turn/completed', 'params': {'threadId': 'worker-1'}}, 'root')
            self.assertFalse(activity.active_threads)

    def test_claude_status_names_workers_and_their_current_step(self):
        with patch.object(batch.time, 'monotonic', return_value=0):
            activity = batch.Activity('CLI event')
        events = [
            {'type': 'system', 'subtype': 'init'},
            {'type': 'system', 'subtype': 'task_started', 'task_id': 'w1', 'task_type': 'local_agent',
             'description': 'Round 1 redirect worker', 'subagent_type': 'general-purpose', 'prompt': 'private prompt'},
            {'type': 'system', 'subtype': 'task_started', 'task_id': 'b1', 'task_type': 'local_bash', 'description': 'Background probe'},
            {'type': 'system', 'subtype': 'task_progress', 'task_id': 'w1', 'description': 'Running Coverage probe',
             'usage': {'total_tokens': 380036, 'tool_uses': 203, 'duration_ms': 3461640}},
            {'type': 'system', 'subtype': 'task_progress', 'task_id': 'w1', 'description': 'Running Coverage probe'},
        ]
        with patch.object(batch.time, 'monotonic', return_value=60), patch('builtins.print') as output:
            for event in events:
                activity.observe_claude(event)
            activity.report(None, True)
            printed = [call.args[0] for call in output.call_args_list]
        self.assertEqual(len(printed), 3)
        self.assertIn('[worker] started: Round 1 redirect worker (general-purpose)', printed[0])
        self.assertIn('[worker] Round 1 redirect worker: Running Coverage probe', printed[1])
        self.assertIn('1 active worker(s); Round 1 redirect worker: Running Coverage probe (57m, 203 tool uses, 380k tokens)', printed[2])
        self.assertFalse(any('private prompt' in line or 'Background probe' in line for line in printed))
        finished = [
            {'type': 'system', 'subtype': 'task_updated', 'task_id': 'w1', 'patch': {'status': 'completed'}},
            {'type': 'system', 'subtype': 'task_notification', 'task_id': 'w1', 'status': 'completed',
             'summary': '**Status: COMPLETE.** Handoff written.\nDetails follow.'},
            {'type': 'system', 'subtype': 'task_started', 'task_id': 'w2', 'description': 'Next worker'},
            {'type': 'system', 'subtype': 'init'},
        ]
        with patch.object(batch.time, 'monotonic', return_value=180), patch('builtins.print') as output:
            for event in finished:
                activity.observe_claude(event)
            printed = [call.args[0] for call in output.call_args_list]
        self.assertEqual(len(printed), 3)
        self.assertIn('[worker] completed: Round 1 redirect worker after 2m - Status: COMPLETE. Handoff written.', printed[0])
        self.assertIn('[worker] interrupted: Next worker', printed[2])
        self.assertFalse(any(task['active'] for task in activity.tasks.values()))

    def test_unanswered_rpc_has_bounded_wait_and_shows_activity(self):
        fake = Path(self.args.codex)
        fake.write_text(FAKE.replace('import json, sys', 'import json, sys, time').replace("    if method == 'initialize':", "    if method == 'initialize':\n        while True:\n            print(json.dumps({'method': 'thread/status/changed', 'params': {}}), flush=True)\n            time.sleep(0.01)"))
        fake.chmod(0o755)
        with patch.object(batch, 'RPC_TIMEOUT_SECONDS', 0.2), patch.object(batch, 'STATUS_INTERVAL_SECONDS', 0.02), patch('builtins.print') as output:
            server = batch.Server(self.args, self.directory)
            try:
                with self.assertRaisesRegex(TimeoutError, 'RPC initialize did not respond'):
                    server.request('initialize', {})
                self.assertTrue(any('[batch]' in str(call) for call in output.call_args_list))
            finally:
                server.close()

    def test_ctrl_c_exits_cleanly_and_keeps_resume_instructions(self):
        with patch.object(batch, 'main', side_effect=KeyboardInterrupt), patch('builtins.print') as output:
            with self.assertRaises(SystemExit) as stopped:
                batch.cli()
            self.assertEqual(stopped.exception.code, 130)
            self.assertIn('rerunning the same command', output.call_args.args[0])

    def test_weekly_threshold_and_window_selection(self):
        for used, expected in [(79, False), (80, True), (81, True), (100, True)]:
            snapshot = {'rateLimits': {'primary': {'usedPercent': 100, 'windowDurationMins': 300}, 'secondary': {'usedPercent': used, 'windowDurationMins': 10080}}}
            self.assertEqual(batch.weekly_quota_reason(snapshot, 20) is not None, expected)
        self.assertIsNotNone(batch.weekly_quota_reason({'rateLimits': {}}, 20))
        snapshot = {'rateLimits': {}, 'rateLimitsByLimitId': {'codex': {'primary': {'usedPercent': 20, 'windowDurationMins': 10080}}}}
        self.assertIsNone(batch.weekly_quota_reason(snapshot, 20))

    def test_low_weekly_preflight_starts_no_thread(self):
        fake = Path(self.args.codex)
        fake.write_text(FAKE.replace("'usedPercent': 25", "'usedPercent': 81"))
        fake.chmod(0o755)
        server = batch.Server(self.args, self.directory)
        try:
            with self.assertRaises(batch.WeeklyQuotaPaused):
                server.goal(self.args, self.directory, 'test objective', {}, 'research')
            self.assertIsNone(server.thread)
        finally:
            server.close()

    def test_weekly_pause_waits_and_rechecks_before_resuming(self):
        from unittest.mock import MagicMock
        low, recovered = MagicMock(), MagicMock()
        low.goal.side_effect = batch.WeeklyQuotaPaused('19% remaining')
        recovered.goal.return_value = {'status': 'complete'}
        record = {}
        with patch.object(batch, 'Server', side_effect=[low, recovered]), patch.object(batch.time, 'sleep') as sleep:
            result = batch.run_goal(self.args, self.directory, 'objective', record, 'research')
        self.assertEqual(result['status'], 'complete')
        self.assertEqual(sleep.call_count, 5)
        self.assertEqual(sum(c.args[0] for c in sleep.call_args_list), 300)
        low.close.assert_called_once()
        recovered.close.assert_called_once()
        self.assertIn('usage_pause', json.loads((self.directory / 'job.json').read_text()))

    def test_midrun_quota_pause_stops_goal_and_active_turn(self):
        server = object.__new__(batch.Server)
        server.thread = 'thread-1'
        server.turn_active = True
        server.turn_id = 'turn-1'
        snapshot = {'rateLimits': {'secondary': {'usedPercent': 82, 'windowDurationMins': 10080}}}
        from unittest.mock import MagicMock
        server.request = MagicMock(side_effect=[snapshot, {}, {}])
        with self.assertRaises(batch.WeeklyQuotaPaused):
            server.check_weekly_quota(self.args)
        self.assertEqual(server.request.call_args_list[1].args, ('thread/goal/set', {'threadId': 'thread-1', 'status': 'paused', 'origin': 'user'}))
        self.assertEqual(server.request.call_args_list[2].args, ('turn/interrupt', {'threadId': 'thread-1', 'turnId': 'turn-1'}))

    def test_real_transport_without_model(self):
        fake = Path(self.args.codex)
        fake.write_text(FAKE)
        fake.chmod(0o755)
        record = {}
        result = batch.run_goal(self.args, self.directory, 'test objective', record, 'research')
        self.assertEqual(result['status'], 'complete')
        self.assertEqual(record['threads'][0]['id'], 'thread-1')
        events = [json.loads(line) for line in (self.directory / 'events.jsonl').read_text().splitlines()]
        self.assertGreaterEqual(len(events), 5)

    def test_goal_budget_stop_is_failure(self):
        fake = Path(self.args.codex)
        fake.write_text(FAKE.replace("status = 'active'", "status = 'budgetLimited'"))
        fake.chmod(0o755)
        with self.assertRaisesRegex(RuntimeError, 'budgetLimited'):
            batch.run_goal(self.args, self.directory, 'test objective', {}, 'research')

    def test_interactive_request_fails_explicitly(self):
        fake = Path(self.args.codex)
        injected = "print(json.dumps({'id': 'question', 'method': 'item/tool/requestUserInput', 'params': {}}), flush=True)"
        fake.write_text(FAKE.replace("result = {'goal': {'status': status}}", injected + "\n        result = {'goal': {'status': status}}"))
        fake.chmod(0o755)
        with self.assertRaisesRegex(RuntimeError, 'interactive Codex request'):
            batch.run_goal(self.args, self.directory, 'test objective', {}, 'research')

    def fake_claude(self, statuses, probe=0.1, stream=0.1, **extra):
        import os
        fake = Path(self.args.claude)
        fake.write_text(FAKE_CLAUDE)
        fake.chmod(0o755)
        config = self.base / 'fake-claude.json'
        batch.save(config, dict(statuses=statuses, probe_utilization=probe, stream_utilization=stream, **extra))
        self.args.agent = 'claude'
        self.args.weekly_min_remaining = 20
        self.args.max_continuations = 5
        patcher = patch.dict(os.environ, {'FAKE_CLAUDE_CONFIG': str(config)})
        patcher.start()
        self.addCleanup(patcher.stop)
        return Path(str(config) + '.calls')

    def test_claude_goal_resumes_same_session_until_complete(self):
        calls = self.fake_claude(['incomplete', 'incomplete', 'complete'])
        record = {}
        with patch('builtins.print') as output:
            result = batch.run_goal(self.args, self.directory, 'test objective', record, 'research')
        self.assertEqual(result['status'], 'complete')
        runs = json.loads(calls.read_text())
        self.assertEqual(len(runs), 3)
        session = record['threads'][0]['id']
        self.assertEqual(record['threads'][0]['agent'], 'claude')
        self.assertEqual(runs[0]['argv'][runs[0]['argv'].index('--session-id') + 1], session)
        for run in runs[1:]:
            self.assertEqual(run['argv'][run['argv'].index('--resume') + 1], session)
        self.assertIn('test objective', runs[0]['prompt'])
        self.assertIn('status "blocked"', runs[0]['prompt'])
        self.assertIn('Continue the same objective', runs[1]['prompt'])
        self.assertEqual(runs[0]['cwd'], str(self.directory))
        self.assertTrue((self.directory / 'events.jsonl').exists())
        self.assertTrue((self.directory / 'claude.stderr').exists())
        self.assertNotIn('private', ''.join(str(c) for c in output.call_args_list))
        self.assertEqual(json.loads((self.directory / 'job.json').read_text())['threads'][0]['id'], session)

    def test_claude_blocked_and_continuation_limit_are_goal_stops(self):
        self.fake_claude(['blocked'])
        with self.assertRaises(batch.GoalStopped) as stopped:
            batch.run_goal(self.args, self.directory, 'objective', {}, 'research')
        self.assertEqual(stopped.exception.status, 'blocked')
        calls = self.fake_claude(['incomplete'])
        calls.unlink()
        self.args.max_continuations = 2
        with self.assertRaises(batch.GoalStopped) as stopped:
            batch.run_goal(self.args, self.directory, 'objective', {}, 'research')
        self.assertEqual(stopped.exception.status, 'continuationLimited')
        self.assertEqual(len(json.loads(calls.read_text())), 3)

    def test_claude_token_budget_stops_goal(self):
        self.fake_claude(['incomplete'], output_tokens=200)
        with self.assertRaises(batch.GoalStopped) as stopped:
            batch.run_goal(self.args, self.directory, 'objective', {}, 'research')
        self.assertEqual(stopped.exception.status, 'budgetLimited')

    def test_claude_low_weekly_preflight_starts_no_session(self):
        calls = self.fake_claude(['complete'], probe=0.85)
        session = batch.ClaudeSession(self.args, self.directory)
        try:
            with self.assertRaises(batch.WeeklyQuotaPaused) as paused:
                session.goal(self.args, self.directory, 'objective', {}, 'research')
            self.assertEqual(paused.exception.resume_at, 4102444800)
            self.assertIsNone(session.thread)
            self.assertFalse(calls.exists())
        finally:
            session.close()

    def test_claude_midrun_weekly_reserve_pauses_and_waits_bounded(self):
        self.fake_claude(['complete'], stream=0.9)
        record = {}
        waits = []
        real_sleep = batch.time.sleep
        def sleep(seconds):
            if seconds < 60:  # subprocess internals
                return real_sleep(seconds)
            waits.append(seconds)
            raise KeyboardInterrupt
        with patch.object(batch.time, 'sleep', side_effect=sleep):
            with self.assertRaises(KeyboardInterrupt):
                batch.run_goal(self.args, self.directory, 'objective', record, 'research')
        self.assertEqual(waits, [60])
        pause = json.loads((self.directory / 'job.json').read_text())['usage_pause']
        self.assertIn('weekly allowance 10% remaining', pause['reason'])
        self.assertEqual(pause['resets_at'], 4102444800)
        # A far reset is waited for in bounded intervals, rechecking hourly.
        self.assertEqual(batch.pause_seconds(batch.WeeklyQuotaPaused('x', 4102444800)), 3600)
        self.assertEqual(batch.pause_seconds(batch.WeeklyQuotaPaused('x', 0)), 300)
        self.assertEqual(batch.pause_seconds(batch.WeeklyQuotaPaused('x')), 300)

    def test_claude_usage_reason(self):
        def info(weekly, status='allowed', **extra):
            windows = {'five_hour': {'utilization': 0.99, 'resetsAt': 1}}
            if weekly is not None:
                windows['seven_day'] = {'utilization': weekly, 'resetsAt': 2}
            return dict(status=status, unifiedWindows=windows, **extra)
        for used, expected in [(0.79, False), (0.80, True), (0.95, True), (1.2, True)]:
            self.assertEqual(batch.claude_usage_reason(info(used), 20)[0] is not None, expected)
        self.assertIn('unavailable', batch.claude_usage_reason(info(None), 20)[0])
        self.assertIsNone(batch.claude_usage_reason(info(None), 0)[0])
        rejected = info(0.1, status='rejected', rateLimitType='five_hour', resetsAt=5)
        self.assertEqual(batch.claude_usage_reason(rejected, 0), ('Claude usage limit reached (five_hour, resetsAt=5)', 5))
        self.assertIsNone(batch.claude_usage_reason(dict(rejected, isUsingOverage=True), 0)[0])

    def test_claude_permissions_default_to_sandbox_and_protect_toolkit(self):
        self.args.agent = 'claude'
        session = batch.ClaudeSession(self.args, self.directory)
        try:
            command = session.command(self.args, [Path('/tmp/probe')])
            settings = json.loads(command[command.index('--settings') + 1])['sandbox']
            self.assertTrue(settings['enabled'] and settings['failIfUnavailable'])
            self.assertFalse(settings['allowUnsandboxedCommands'])
            self.assertEqual(settings['filesystem']['allowWrite'], ['/tmp/probe'])
            self.assertEqual(command[command.index('--permission-mode') + 1], 'acceptEdits')
            self.assertIn(f"Edit(/{batch.ROOT}/**)", command[command.index('--disallowedTools') + 1])
            self.assertNotIn('bypassPermissions', command)
            self.args.full_access = True
            command = session.command(self.args)
            self.assertEqual(command[command.index('--permission-mode') + 1], 'bypassPermissions')
        finally:
            session.close()

    def test_claim_defers_rom_held_by_another_runner(self):
        import fcntl
        self.args.claims.mkdir()
        with (self.args.claims / f'{batch.digest(self.rom)}.lock').open('a') as other:
            fcntl.flock(other, fcntl.LOCK_EX | fcntl.LOCK_NB)
            with patch.object(batch, 'run_goal') as goal:
                with self.assertRaises(batch.ClaimBusy):
                    batch.process(self.args, self.rom, self.jobs)
                goal.assert_not_called()
            self.assertFalse((self.directory / 'job.json').exists())
        with patch.object(batch.disassemble, 'initialize', side_effect=self.initialize), patch.object(batch, 'run_goal'), patch.object(batch.archive, 'archive', return_value={'ok': True, 'byte_identical': True, 'exact_source': True}):
            batch.process(self.args, self.rom, self.jobs)

    def test_rom_archived_by_another_runner_is_skipped(self):
        identity = batch.digest(self.rom)
        shared = self.args.archives / 'gb' / 'other-name' / identity
        shared.mkdir(parents=True)
        batch.save(shared / 'archive.json', {})
        (self.directory / 'research.json').unlink()
        with patch.object(batch, 'run_goal') as goal, patch.object(batch.archive, 'archive') as arch:
            batch.process(self.args, self.rom, self.jobs)
            goal.assert_not_called()
            arch.assert_not_called()
        record = json.loads((self.directory / 'job.json').read_text())
        self.assertEqual(record['status'], 'archived_existing')
        self.assertEqual(record['archive']['archive'], str(shared))

    def test_cleanup_retries_completed_and_shared_archives(self):
        for status in ['archived', 'new']:
            with self.subTest(status=status):
                workspace = self.directory / 'workspace'
                self.initialize(self.rom, workspace, self.args.binary)
                identity = batch.digest(self.rom)
                destination = self.args.archives / 'gb' / 'example' / identity
                destination.mkdir(parents=True, exist_ok=True)
                artifact = destination / 'map.json'
                artifact.write_text('preserved')
                batch.save(destination / 'archive.json', {
                    'version': 1, 'rom_sha256': identity,
                    'artifacts': {'map.json': batch.digest(artifact)}})
                batch.save(self.directory / 'job.json', {
                    'sha256': identity, 'status': status,
                    'archive': {'archive': str(destination)}})
                artifact.write_text('corrupted')
                with self.assertRaisesRegex(ValueError, 'artifact mismatch'):
                    batch.process(self.args, self.rom, self.jobs)
                self.assertTrue(workspace.exists())
                artifact.write_text('preserved')
                batch.process(self.args, self.rom, self.jobs)
                self.assertFalse(workspace.exists())

    def test_success_archives_before_cleanup_and_deduplicates(self):
        def archive(workspace, *unused):
            self.assertTrue((workspace / 'retained.txt').exists())
            return {'ok': True, 'byte_identical': True, 'exact_source': True}
        with patch.object(batch.disassemble, 'initialize', side_effect=self.initialize) as init, patch.object(batch, 'run_goal') as goal, patch.object(batch.archive, 'archive', side_effect=archive) as arch:
            batch.process(self.args, self.rom, self.jobs)
            self.assertFalse((self.directory / 'workspace').exists())
            batch.process(self.args, self.rom, self.jobs)
            self.assertEqual(init.call_count, 1)
            self.assertEqual(goal.call_count, 1)
            self.assertEqual(arch.call_count, 1)

    def test_nes_coordinator_passes_public_profile_to_archive(self):
        workspace = self.directory / 'workspace'
        self.initialize(self.rom, workspace, self.args.binary)
        batch.save(workspace / 'workspace.json', {'sha256': self.directory.name, 'platform': 'nes'})
        game = {'title': 'Example', 'description': 'Example is a puzzle game.'}
        result = {'ok': True, 'byte_identical': True, 'exact_source': True}
        with patch.object(batch, 'run_goal') as goal, patch.object(batch.archive, 'archive', return_value=result) as arch:
            with self.assertRaisesRegex(ValueError, 'invalid NES game'):
                batch.process(self.args, self.rom, self.jobs)
            self.assertIn(batch.NES_PROFILE, goal.call_args.args[2])
            arch.assert_not_called()
            batch.save(workspace / 'archive-options.json', {'documents': [], 'omitted_documents': [], 'game': game})
            batch.process(self.args, self.rom, self.jobs)
            self.assertEqual(arch.call_args.kwargs['game'], game)
            self.assertEqual(goal.call_count, 1)

    def test_nes_guides_and_named_variants(self):
        root = self.args.archives / 'nes'
        game = {'title': 'The Example', 'description': 'The Example is a puzzle game.'}
        for slug, char in [('example', 'a'), ('example-rev-b', 'b')]:
            directory = root / slug
            directory.mkdir(parents=True)
            batch.save(directory / 'archive.json', {'name': slug, 'platform': 'nes',
                       'rom_sha256': char * 64, 'game': game, 'artifacts': {}})
            self.assertEqual(batch.existing_archive(self.args, char * 64), directory)
        batch.nes_readmes.refresh(root, regenerate=True)
        index = (root / 'README.md').read_text()
        self.assertIn('## E', index)
        self.assertIn('2 games', index)
        self.assertNotIn('fingerprint', index.lower())
        self.assertIn('an existing disassembly elsewhere on the internet', index)
        self.assertIn('iNES or NES 2.0', index)
        for path in root.glob('*/archive.json'):
            slug = path.parent.name
            readme = path.parent / 'README.md'
            self.assertIn(f']({slug}/README.md)', index)
            self.assertIn(f'atlas/nes/{slug} ', readme.read_text())
            self.assertIn('[Browse all NES games](../README.md)', readme.read_text())
            self.assertEqual(batch.digest(readme), json.loads(path.read_text())['artifacts']['README.md'])
        self.assertNotIn('../../', batch.nes_readmes.guide(directory, 'example', game, standalone=True))
        with self.assertRaises(ValueError):
            batch.nes_readmes.profile(dict(game, description='[untrusted](link)'))

    def test_default_atlas_delegates_platform_layout_to_archiver(self):
        self.args.archives = (batch.ROOT / 'atlas').resolve()
        destination = self.args.archives / 'gb' / 'example-usa' / batch.digest(self.rom)
        result = {'ok': True, 'byte_identical': True, 'exact_source': True, 'archive': str(destination)}
        with patch.object(batch.disassemble, 'initialize', side_effect=self.initialize), patch.object(batch, 'run_goal'), patch.object(batch.archive, 'archive', return_value=result) as arch:
            batch.process(self.args, self.rom, self.jobs)
            self.assertIsNone(arch.call_args.args[1])
        roms = self.base / 'empty-roms'
        roms.mkdir()
        command = [sys.executable, str(Path(batch.__file__)), str(roms), '--state', str(self.jobs), '--dry-run']
        preview = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(preview.returncode, 0, preview.stderr)

    def test_failed_archive_retains_workspace_and_skips_agent_on_retry(self):
        with patch.object(batch.disassemble, 'initialize', side_effect=self.initialize), patch.object(batch, 'run_goal') as goal, patch.object(batch.archive, 'archive', side_effect=ValueError('bad source')):
            for _ in range(2):
                with self.assertRaisesRegex(ValueError, 'bad source'):
                    batch.process(self.args, self.rom, self.jobs)
            self.assertEqual(goal.call_count, 1)
            self.assertTrue((self.directory / 'workspace/retained.txt').exists())

    def test_failed_agent_retains_workspace_and_retries(self):
        with patch.object(batch.disassemble, 'initialize', side_effect=self.initialize), patch.object(batch, 'run_goal', side_effect=RuntimeError('budgetLimited')) as goal, patch.object(batch.archive, 'archive') as arch:
            for _ in range(2):
                with self.assertRaisesRegex(RuntimeError, 'budgetLimited'):
                    batch.process(self.args, self.rom, self.jobs)
            self.assertEqual(goal.call_count, 2)
            arch.assert_not_called()
            self.assertTrue((self.directory / 'workspace/retained.txt').exists())

    def test_research_policy_counts_variants_but_excludes_sequels_and_prequels(self):
        prompt = batch.research_prompt(self.rom, 'hash', {})
        self.assertIn('pirate or', prompt)
        self.assertIn('multicart variant', prompt)
        self.assertIn('sequel, prequel, spin-off or different game does NOT count', prompt)
        self.assertIn('variant-specific menus/modifications need not be covered', prompt)

    def test_archive_repair_reloads_options_and_independently_validates(self):
        self.args.archive_repair_attempts = 2
        workspace = self.directory / 'workspace'
        result = {'ok': True, 'byte_identical': True, 'exact_source': True}
        def agent(args, cwd, objective, record, stage, **unused):
            if stage == 'archive-repair':
                self.assertIn('Last archive failure', objective)
                self.assertIn('unknown final documents', objective)
                self.assertIn('never the real atlas destination', objective)
                self.assertIn('not editing the', objective)
                self.assertLessEqual(len(objective), 4000)
                batch.save(cwd / 'archive-options.json', {'documents': ['commentary/archive-repair.md'], 'omitted_documents': []})
        with patch.object(batch.disassemble, 'initialize', side_effect=self.initialize), patch.object(batch, 'run_goal', side_effect=agent) as goal, patch.object(batch.archive, 'archive', side_effect=[ValueError('unknown final documents'), result]) as arch:
            batch.process(self.args, self.rom, self.jobs)
            self.assertEqual([c.args[-1] for c in goal.call_args_list], ['disassembly', 'archive-repair'])
            self.assertEqual(arch.call_count, 2)
            self.assertEqual(arch.call_args.args[4], ['commentary/archive-repair.md'])
            self.assertFalse(workspace.exists())
        record = json.loads((self.directory / 'job.json').read_text())
        self.assertEqual(record['status'], 'archived')
        self.assertEqual(record['archive_repairs'][0]['error'], 'unknown final documents')

    def test_failed_archive_repairs_are_bounded_and_preserve_workspace(self):
        self.args.archive_repair_attempts = 2
        with patch.object(batch.disassemble, 'initialize', side_effect=self.initialize), patch.object(batch, 'run_goal') as goal, patch.object(batch.archive, 'archive', side_effect=ValueError('still invalid')) as arch:
            with self.assertRaisesRegex(ValueError, 'still invalid'):
                batch.process(self.args, self.rom, self.jobs)
            self.assertEqual(arch.call_count, 3)
            self.assertEqual([c.args[-1] for c in goal.call_args_list], ['disassembly', 'archive-repair', 'archive-repair'])
            self.assertTrue((self.directory / 'workspace/retained.txt').exists())
        self.assertEqual(json.loads((self.directory / 'job.json').read_text())['status'], 'ready_to_archive')

    def test_archive_repair_blocker_preserves_workspace_without_cleanup(self):
        self.args.archive_repair_attempts = 2
        with patch.object(batch.disassemble, 'initialize', side_effect=self.initialize), patch.object(batch, 'run_goal', side_effect=[None, batch.GoalStopped('blocked')]), patch.object(batch.archive, 'archive', side_effect=ValueError('tool bug')) as arch, patch.object(batch, 'finish_small_residual_rom') as fallback:
            with self.assertRaises(batch.GoalStopped):
                batch.process(self.args, self.rom, self.jobs)
            arch.assert_called_once()
            fallback.assert_not_called()
            self.assertTrue((self.directory / 'workspace/retained.txt').exists())

    def test_archive_repair_cannot_bypass_validation_by_returning_success(self):
        self.args.archive_repair_attempts = 1
        bad = {'ok': True, 'exact_source': True, 'byte_identical': False}
        with patch.object(batch.disassemble, 'initialize', side_effect=self.initialize), patch.object(batch, 'run_goal'), patch.object(batch.archive, 'archive', return_value=bad) as arch:
            with self.assertRaisesRegex(ValueError, 'exact restoration'):
                batch.process(self.args, self.rom, self.jobs)
            self.assertEqual(arch.call_count, 2)
            self.assertTrue((self.directory / 'workspace/retained.txt').exists())

    def test_missing_archive_options_are_repaired_without_repeating_disassembly(self):
        self.args.archive_repair_attempts = 1
        workspace = self.directory / 'workspace'
        self.initialize(self.rom, workspace, self.args.binary)
        (workspace / 'archive-options.json').unlink()
        batch.save(self.directory / 'job.json', {'sha256': batch.digest(self.rom), 'rom': str(self.rom), 'status': 'ready_to_archive'})
        def repair(args, cwd, objective, record, stage, **unused):
            self.assertEqual(stage, 'archive-repair')
            batch.save(cwd / 'archive-options.json', {'documents': [], 'omitted_documents': []})
        with patch.object(batch.disassemble, 'initialize') as initialize, patch.object(batch, 'run_goal', side_effect=repair) as goal, patch.object(batch.archive, 'archive', return_value={'ok': True, 'exact_source': True, 'byte_identical': True}) as arch:
            batch.process(self.args, self.rom, self.jobs)
            initialize.assert_not_called()
            goal.assert_called_once()
            arch.assert_called_once()

    def test_archive_repair_stage_uses_parent_job_state_and_logs(self):
        workspace = self.directory / 'workspace'
        self.initialize(self.rom, workspace, self.args.binary)
        fake = Path(self.args.codex)
        fake.write_text(FAKE)
        fake.chmod(0o755)
        record = {}
        batch.run_goal(self.args, workspace, 'repair objective', record, 'archive-repair')
        self.assertEqual(json.loads((self.directory / 'job.json').read_text())['threads'][0]['stage'], 'archive-repair')
        self.assertTrue((self.directory / 'events.jsonl').exists())
        self.assertFalse((workspace / 'job.json').exists())
        self.assertFalse((workspace / 'events.jsonl').exists())

    def test_fragmented_nes_recovery_fits_codex_goal(self):
        fake = Path(self.args.codex)
        fake.write_text(FAKE)
        fake.chmod(0o755)
        workspace = self.directory / 'workspace'
        workspace.mkdir()
        objective = batch.COORDINATOR_OBJECTIVE + '\n' + batch.NES_PROFILE
        ranges = [{'offset': 10000000 + 2 * i, 'length': 1} for i in range(10)]
        record = {}
        with (patch.object(batch, 'run_goal', wraps=batch.run_goal) as goal,
              patch.object(batch, 'unknown_ranges', side_effect=[ranges, []]),
              patch.object(batch.archive.phase, 'workspace', return_value=(workspace, {}, self.rom)),
              patch.object(batch.archive, 'editorial_status', return_value={'complete': True}),
              patch.object(batch.archive.phase, 'audit', return_value={'ok': True, 'byte_identical': True, 'editorial_audit': True})):
            batch.finish_small_residual_rom(self.args, workspace, record, objective, 'terminal_incomplete')
        prompt = goal.call_args.args[2]
        self.assertLessEqual(len(prompt), 4000)
        self.assertTrue(prompt.endswith(objective))
        for row in ranges:
            self.assertIn(f"[{row['offset']},1]", prompt)
        self.assertEqual(record['blocked_recovery']['ranges'], ranges)
        self.assertTrue(record['blocked_recovery']['final_audit_complete'])

    def test_blocked_small_residual_recovery_then_archive(self):
        for count in [0, 1, 10]:
            with self.subTest(count=count):
                workspace = self.directory / 'workspace'
                batch.shutil.rmtree(workspace, ignore_errors=True)
                (self.directory / 'job.json').unlink(missing_ok=True)
                ranges = [{'offset': 100, 'length': count}] if count else []
                result = {'ok': True, 'byte_identical': True, 'exact_source': True, 'editorial_complete': True}
                with patch.object(batch.disassemble, 'initialize', side_effect=self.initialize), patch.object(batch, 'run_goal', side_effect=[batch.GoalStopped('blocked'), None]) as goal, patch.object(batch, 'unknown_ranges', side_effect=[ranges, []]), patch.object(batch.archive.phase, 'workspace', return_value=(workspace, {}, self.rom)), patch.object(batch.archive, 'editorial_status', return_value={'complete': True}), patch.object(batch.archive.phase, 'audit', return_value={'ok': True, 'byte_identical': True, 'editorial_audit': True}), patch.object(batch.archive, 'archive', return_value=result) as arch:
                    batch.process(self.args, self.rom, self.jobs)
                    self.assertEqual(goal.call_count, 2)
                    self.assertIn('Manual provenance', goal.call_args.args[2])
                    self.assertIn('strict editorial audit', goal.call_args.args[2])
                    self.assertLessEqual(len(goal.call_args.args[2]), 4000)
                    arch.assert_called_once()
                    self.assertFalse(workspace.exists())
                    record = json.loads((self.directory / 'job.json').read_text())
                    self.assertEqual(record['blocked_recovery']['unknown_bytes_before'], count)
                    self.assertTrue(record['blocked_recovery']['final_audit_complete'])

    def run_completed_disassembly(self, unknown, editorial):
        """A coordinator goal that returns complete, then the batch acceptance check."""
        workspace = self.directory / 'workspace'
        batch.shutil.rmtree(workspace, ignore_errors=True)
        (self.directory / 'job.json').unlink(missing_ok=True)
        ranges = [{'offset': 100, 'length': unknown}] if unknown else []
        recovers = unknown <= 10 and not (unknown == 0 and editorial)
        result = {'ok': True, 'byte_identical': True, 'exact_source': True, 'editorial_complete': editorial or recovers}
        # Acceptance reads editorial status only when no bytes remain; recovery reads it after its audit.
        statuses = ([{'complete': editorial}] if unknown == 0 else []) + [{'complete': True}]
        with patch.object(batch, 'accept_completed_disassembly', ACCEPT), patch.object(batch.disassemble, 'initialize', side_effect=self.initialize), patch.object(batch, 'run_goal', side_effect=[None, None]) as goal, patch.object(batch, 'unknown_ranges', side_effect=[ranges, ranges, []]), patch.object(batch.archive.phase, 'workspace', return_value=(workspace, {}, self.rom)), patch.object(batch.archive, 'editorial_status', side_effect=statuses), patch.object(batch.archive.phase, 'audit', return_value={'ok': True, 'byte_identical': True, 'editorial_audit': True}), patch.object(batch.archive, 'archive', return_value=result) as arch, patch('builtins.print'):
            batch.process(self.args, self.rom, self.jobs)
        return goal, arch, json.loads((self.directory / 'job.json').read_text())

    def test_terminal_incomplete_small_residual_is_audited_before_archive(self):
        for unknown, editorial in [(8, False), (1, True), (0, False)]:
            with self.subTest(unknown=unknown, editorial=editorial):
                goal, arch, record = self.run_completed_disassembly(unknown, editorial)
                self.assertEqual(goal.call_count, 2)
                self.assertIn('terminal incomplete handoff', goal.call_args.args[2])
                self.assertIn('strict editorial audit', goal.call_args.args[2])
                self.assertEqual(record['blocked_recovery']['trigger'], 'terminal_incomplete')
                self.assertEqual(record['blocked_recovery']['unknown_bytes_before'], unknown)
                self.assertTrue(record['blocked_recovery']['final_audit_complete'])
                arch.assert_called_once()

    def test_completed_disassembly_without_residual_or_pending_audit_archives_directly(self):
        for unknown, editorial in [(0, True), (11, False)]:
            with self.subTest(unknown=unknown, editorial=editorial):
                goal, arch, record = self.run_completed_disassembly(unknown, editorial)
                self.assertEqual(goal.call_count, 1)
                self.assertNotIn('blocked_recovery', record)
                self.assertEqual(record['status'], 'archived')
                arch.assert_called_once()

    def test_blocked_above_threshold_does_not_recover(self):
        with patch.object(batch.disassemble, 'initialize', side_effect=self.initialize), patch.object(batch, 'run_goal', side_effect=batch.GoalStopped('blocked')) as goal, patch.object(batch, 'unknown_ranges', return_value=[{'offset': 0, 'length': 11}]), patch.object(batch.archive, 'archive') as arch:
            with self.assertRaises(batch.GoalStopped):
                batch.process(self.args, self.rom, self.jobs)
            self.assertEqual(goal.call_count, 1)
            arch.assert_not_called()
            self.assertTrue((self.directory / 'workspace/retained.txt').exists())

    def test_nonblocked_stop_does_not_check_residuals(self):
        with patch.object(batch.disassemble, 'initialize', side_effect=self.initialize), patch.object(batch, 'run_goal', side_effect=batch.GoalStopped('budgetLimited')), patch.object(batch, 'unknown_ranges') as count:
            with self.assertRaises(batch.GoalStopped):
                batch.process(self.args, self.rom, self.jobs)
            count.assert_not_called()

    def test_recovery_failure_never_archives(self):
        workspace = self.directory / 'workspace'
        for failure in ['blocked', 'residual', 'audit', 'strict_audit']:
            with self.subTest(failure=failure):
                batch.shutil.rmtree(workspace, ignore_errors=True)
                (self.directory / 'job.json').unlink(missing_ok=True)
                ranges = [{'offset': 0, 'length': 10}]
                outcomes = [batch.GoalStopped('blocked'), batch.GoalStopped('blocked') if failure == 'blocked' else None]
                with patch.object(batch.disassemble, 'initialize', side_effect=self.initialize), patch.object(batch, 'run_goal', side_effect=outcomes), patch.object(batch, 'unknown_ranges', side_effect=[ranges, ranges if failure == 'residual' else []]), patch.object(batch.archive.phase, 'workspace', return_value=(workspace, {}, self.rom)), patch.object(batch.archive, 'editorial_status', return_value={'complete': failure == 'strict_audit'}), patch.object(batch.archive.phase, 'audit', side_effect=ValueError('strict audit failed')), patch.object(batch.archive, 'archive') as arch:
                    with self.assertRaises((batch.GoalStopped, ValueError)):
                        batch.process(self.args, self.rom, self.jobs)
                    arch.assert_not_called()
                    self.assertTrue((workspace / 'retained.txt').exists())

    def test_unknown_complement_counts_gaps_and_explicit_unknown(self):
        workspace = self.directory / 'workspace'
        self.initialize(self.rom, workspace, self.args.binary)
        (workspace / 'analysis').mkdir()
        state = {'image_size': self.rom.stat().st_size, 'image_sha256': batch.digest(self.rom), 'regions': {
            '1': {'start': {'space': 'cartridge-rom', 'offset': 2}, 'length': 3, 'kind': 'Unknown'},
            '2': {'start': {'space': 'cartridge-rom', 'offset': 5}, 'length': 10, 'kind': 'Data'}}}
        batch.save(workspace / 'analysis/state.json', state)
        with patch.object(batch.archive.phase, 'workspace', return_value=(workspace, {'sha256': batch.digest(self.rom)}, self.rom)), patch.object(batch.archive.phase, 'call') as validate:
            ranges = batch.unknown_ranges(self.args, workspace)
            self.assertEqual(ranges, [{'offset': 0, 'length': 2}, {'offset': 2, 'length': 3}, {'offset': 15, 'length': self.rom.stat().st_size - 15}])
            validate.assert_called_once()
            state['image_sha256'] = 'wrong'
            batch.save(workspace / 'analysis/state.json', state)
            with self.assertRaisesRegex(ValueError, 'identity mismatch'):
                batch.unknown_ranges(self.args, workspace)

    def test_found_skips_uncertain_stops(self):
        for status in ['found', 'uncertain']:
            batch.save(self.directory / 'research.json', {'status': status, 'summary': 'Evidence', 'sources': [{'url': 'https://example.org/project', 'evidence': 'Full build instructions'}]})
            (self.directory / 'job.json').unlink(missing_ok=True)
            with patch.object(batch.disassemble, 'initialize') as init:
                if status == 'uncertain':
                    with self.assertRaisesRegex(RuntimeError, 'uncertain'):
                        batch.process(self.args, self.rom, self.jobs)
                else:
                    batch.process(self.args, self.rom, self.jobs)
                init.assert_not_called()

    def test_dry_run_has_no_side_effects_and_overlap_is_rejected(self):
        roms = self.base / 'roms'
        roms.mkdir()
        (roms / 'synthetic.gb').write_bytes(b'fixture')
        state = self.base / 'new-state'
        archives = self.base / 'new-archives'
        command = [sys.executable, str(Path(batch.__file__)), str(roms),
                   '--state', str(state), '--archives', str(archives), '--dry-run']
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn('synthetic.gb', result.stdout)
        self.assertFalse(state.exists())
        self.assertFalse(archives.exists())
        command[command.index(str(state))] = str(roms / 'nested-state')
        result = subprocess.run(command, capture_output=True, text=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('must not overlap', result.stderr)

    def test_one_game_skips_started_and_existing_then_stops(self):
        roms = self.base / 'queue'
        roms.mkdir()
        paths = {}
        for name in ['a-own', 'b-other', 'c-busy', 'd-existing', 'e-target', 'f-next']:
            paths[name] = roms / f'{name}.gb'
            paths[name].write_bytes(name.encode())
        state, other = self.base / 'one-state', self.base / 'other-state'
        own = state / batch.digest(paths['a-own'])
        own.mkdir(parents=True)
        (own / 'research.json').write_text('{}')
        (other / batch.digest(paths['b-other']) / 'workspace').mkdir(parents=True)
        # A record without research or a workspace (failed login) stays eligible.
        target = state / batch.digest(paths['e-target'])
        target.mkdir()
        (target / 'job.json').write_text('{}')
        command = ['batch', str(roms), '--state', str(state), '--archives', str(self.base / 'one-archives'),
                   '--one-game', '--avoid-state', str(other)]
        for failure in [None, RuntimeError('failed')]:
            seen = []

            def process(args, rom, jobs):
                seen.append(rom.stem)
                if rom.stem == 'c-busy':
                    raise batch.ClaimBusy('busy')
                if rom.stem == 'e-target' and failure:
                    raise failure
                return 'skipped_existing' if rom.stem == 'd-existing' else 'archived'

            with self.subTest(failure=failure), patch.object(sys, 'argv', command), patch.object(batch, 'process', process):
                if failure:
                    with self.assertRaises(SystemExit):
                        batch.main()
                else:
                    batch.main()
                self.assertEqual(seen, ['c-busy', 'd-existing', 'e-target'])

    def test_source_evidence_required(self):
        path = self.directory / 'research.json'
        batch.save(path, {'status': 'found', 'summary': 'Trust me', 'sources': []})
        with self.assertRaisesRegex(ValueError, 'source evidence'):
            batch.validate_research(path)

    def test_false_archive_result_never_cleans_up(self):
        with patch.object(batch.disassemble, 'initialize', side_effect=self.initialize), patch.object(batch, 'run_goal'), patch.object(batch.archive, 'archive', return_value={'ok': True, 'byte_identical': False, 'exact_source': True}):
            with self.assertRaises(ValueError):
                batch.process(self.args, self.rom, self.jobs)
            self.assertTrue((self.directory / 'workspace/retained.txt').exists())


if __name__ == '__main__':
    unittest.main()
