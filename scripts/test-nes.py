#!/usr/bin/env python3
"""Original synthetic NES CLI/RPC, bank identity, replay and rebuilding regression.
No commercial ROMs or game assets. Generated files live under ignored target/.
"""
import json, pathlib, subprocess, tempfile, shutil, hashlib, sys
ROOT=pathlib.Path(__file__).resolve().parents[1]
BIN=ROOT/'target/release/romatlas'
def call(*args,ok=True):
 p=subprocess.run([str(BIN),*map(str,args)],capture_output=True,text=True)
 if ok: assert p.returncode==0,(args,p.stderr)
 else: assert p.returncode==1,(args,p.stdout);return json.loads(p.stderr)
 return json.loads(p.stdout)
def fixture(mapper=0,banks=1,chr_banks=1):
 header=bytearray(b'NES\x1a'+bytes([banks,chr_banks,mapper<<4,0])+bytes(8))
 prg=bytearray([0xea])*(banks*16384)
 # Set pulse/noise, palette, rendering, controller and RAM loop.
 code=bytes.fromhex('78 d8 a2 ff 9a a9 0f 8d 15 40 a9 bf 8d 00 40 a9 08 8d 01 40 a9 fd 8d 02 40 a9 08 8d 03 40 a9 3f 8d 06 20 a9 00 8d 06 20 a9 21 8d 07 20 a9 08 8d 01 20 a9 01 8d 16 40 a9 00 8d 16 40 ad 16 40 85 01 e6 00 4c 32 80')
 prg[:len(code)]=code
 for v in (0x3ffa,0x3ffc,0x3ffe): prg[-16384+v:-16384+v+2 if -16384+v+2 else None]=bytes([0,0x80])
 # For banks>1 always put vectors at end of physical PRG.
 prg[-6:]=bytes([0,0x80])*3
 return bytes(header+prg+bytearray(chr_banks*8192)),len(code)
class Rpc:
 def __init__(self,rom):self.directory=rom.parent;self.serial=0;self.p=subprocess.Popen([str(BIN),'serve','--rom',str(rom)],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True);self.i=0
 def call(self,m,p=None,ok=True):
  p=p or {}
  snapshot_file=None
  if m=='emulator.snapshot.export' and 'path' not in p:
   self.serial+=1;snapshot_file=self.directory/f'snapshot-{self.p.pid}-{self.serial}.json';p=dict(path=str(snapshot_file))
  if m=='emulator.snapshot.import' and 'snapshot' in p:
   self.serial+=1;target=self.directory/f'import-{self.p.pid}-{self.serial}.json';target.write_text(json.dumps(p['snapshot']));p=dict(path=str(target))
  self.i+=1;self.p.stdin.write(json.dumps(dict(jsonrpc='2.0',id=self.i,method=m,params=p or {}))+'\n');self.p.stdin.flush();v=json.loads(self.p.stdout.readline())
  if ok:assert 'error' not in v,(m,p,v);return json.loads(snapshot_file.read_text()) if snapshot_file else v['result']
  assert 'error'in v,(m,v);return v['error']
 def close(self):self.p.stdin.close();assert self.p.wait()==0

def nes2_fixture(mapper, submapper, writes, prg_banks=4, chr_banks=0, prg_ram=0):
    """Run identical register writes from $8000 in every switchable bank."""
    header = bytearray(b'NES\x1a' + bytes(12))
    header[4:12] = bytes([prg_banks, chr_banks, (mapper & 15) << 4,
                          (mapper & 0xf0) | 8, submapper << 4, 0,
                          prg_ram, 0 if chr_banks else 7])
    program = bytearray()
    for address, value in writes:
        program.extend([0xa9, value, 0x8d, address & 255, address >> 8])
    program.extend([0x4c, len(program) & 255, 0x80 + (len(program) >> 8)])
    prg = bytearray(16384 * prg_banks)
    for offset in range(0, len(prg), 8192):
        prg[offset:offset + len(program)] = program
        prg[offset + 0x1ffa:offset + 0x2000] = bytes([0, 0x80]) * 3
    # At $9000 the original PRG bank drives zero, suppressing conflicting writes.
    chr_rom = b''.join(bytes([i]) * 4096 for i in range(2 * chr_banks))
    return header + prg + chr_rom


def test_submappers(out):
    def exercise(mapper, sub, writes, expected, *, ppu=None, ram=None, **sizes):
        path = out / f'board-{mapper}-{sub}.nes'
        data = nes2_fixture(mapper, sub, writes, **sizes)
        path.write_bytes(data)
        info = call('inspect', path)
        assert (info['mapper'], info['submapper']) == (mapper, sub)
        assert info['sha256'] == hashlib.sha256(data).hexdigest()
        rpc = Rpc(path)
        try:
            rpc.call('emulator.start')
            rpc.call('trace.configure', dict(enabled=True, capacity=256))
            saved = rpc.call('emulator.snapshot.export')
            for replay in (False, True):
                if replay:
                    rpc.call('emulator.snapshot.import', dict(snapshot=saved))
                state = rpc.call('emulator.step', dict(count=2 * len(writes)))
                banks = state['context']['prg_banks']
                assert banks == expected, (mapper, sub, banks, expected)
                for space, checks in [('ppu', ppu), ('cpu', ram)]:
                    for address, value in (checks or {}).items():
                        got = rpc.call('emulator.memory', dict(space=space, address=address, length=1))
                        assert got['bytes'] == [value], (mapper, sub, address, got)
        finally:
            rpc.close()

    # Explicit conflict/no-conflict pairs select different PRG or CHR banks.
    for sub in (1, 2):
        bank = 1 if sub == 1 else 0
        exercise(2, sub, [(0x9000, 1)], [2*bank, 2*bank+1, 6, 7])
        exercise(3, sub, [(0x9000, 1)], [0, 1, 2, 3],
                 prg_banks=2, chr_banks=2, ppu={0: 2*bank})
        exercise(7, sub, [(0x9000, 1)], list(range(4*bank, 4*bank+4)))

    # A serial MMC1 bank-select sequence cannot move SEROM's fixed 32 KiB.
    select = [(0xe000, value) for value in (1, 0, 0, 0, 0)]
    exercise(1, 5, select, [0, 1, 2, 3], prg_banks=2, chr_banks=2)
    exercise(1, 0, select, [2, 3, 2, 3], prg_banks=2, chr_banks=2)

    # MMC6 RAM has two independently protected halves and a 1 KiB mirror.
    exercise(4, 1, [(0x8000, 0x20), (0xa001, 0x70), (0x7000, 0x53),
                    (0x6000, 0x11), (0x7200, 0x22)], [0, 1, 6, 7],
             prg_ram=4, ram={0x7000: 0x53, 0x7400: 0x53, 0x7200: 0})
    exercise(4, 3, [(0x8000, 0x46), (0x8001, 5)], [6, 1, 5, 7])
    # Namco 108 ignores MMC3's PRG inversion bit.
    exercise(206, 0, [(0x8000, 0x46), (0x8001, 5)], [5, 1, 6, 7], chr_banks=8)

    # NINA writes hit both RAM and registers. BNROM uses conflicting ROM writes.
    exercise(34, 1, [(0x7ffe, 2), (0x7ffd, 1), (0x9000, 0)], [4, 5, 6, 7],
             prg_ram=7, chr_banks=8, ppu={0: 2}, ram={0x7ffd: 1, 0x7ffe: 2})
    exercise(34, 2, [(0x7ffd, 1), (0x9000, 1)], [0, 1, 2, 3])
    exercise(34, 2, [(0x8000, 1)], [4, 5, 6, 7])

    for mapper, sub in [(0, 1), (1, 5), (2, 3), (3, 15), (4, 2), (7, 3), (34, 3), (206, 1), (9,1), (11,1), (13,1), (66,1), (69,1), (47,1), (118,1), (119,1), (5,1), (105,1)]:
        path = out / 'invalid-board.nes'
        path.write_bytes(nes2_fixture(mapper, sub, []))
        error = call('run', path, '--operations', 1, ok=False)
        assert 'fixed MMC1' in error['error'] or 'unsupported debugger mapper' in error['error'], error


def ppu_access(address, value=None):
    return [(0x2006, address >> 8), (0x2006, address & 255), (0x2007, value)]


def replay_board(out, mapper, actions, check, *, ines=False, after_reset=None, **sizes):
    """Repeat real CPU bus accesses from identical code in every 8 KiB bank."""
    image = nes2_fixture(mapper, 0, [], **sizes)
    if mapper == 5 and image[10] >> 4:
        image[6] |= 2
    if mapper == 119:
        image[11] = 7
    if mapper == 13:
        image[11] = 8
    if ines:
        image[7] &= 0xf0
        image[8:12] = bytes(4)
    code = bytearray()
    count = 0
    for action in actions:
        if isinstance(action, bytes):
            code.extend(action)
            count += 1
            continue
        address, value = action
        if value is not None:
            code.extend([0xa9, value])
            count += 1
        code.extend([0xad if value is None else 0x8d, address & 255, address >> 8])
        count += 1
    for i in range(16, 16 + image[4]*16384, 8192):
        image[i:i+len(code)] = code
        image[i+0x1001] = 0xff
        if mapper == 5:
            image[i+0x1ffd] = 0xe0
    path = out / f'replay-{mapper}.nes'
    path.write_bytes(image)
    rpc = Rpc(path)
    try:
        initial = rpc.call('emulator.start')
        rpc.call('trace.configure', dict(enabled=True, capacity=512))
        def save(name):
            target = out / name
            rpc.call('emulator.snapshot.export', dict(path=str(target)))
            digest = hashlib.sha256(target.read_bytes()).digest()
            if name not in ('start.json', 'changed.json'):
                target.unlink()
            return digest
        save('start.json')
        for repeat in range(2):
            if repeat:
                rpc.call('emulator.snapshot.import', dict(path=str(out/'start.json')))
            rpc.call('trace.clear')
            state = rpc.call('emulator.step', dict(count=count))
            events = rpc.call('trace.query', dict(limit=512))['events']
            snapshot = save('before.json')
            def peek(address, space='ppu'):
                return rpc.call('emulator.memory', dict(space=space, address=address, length=1))['bytes'][0]
            check(state['context'], peek, events)
            assert snapshot == save('after.json')
            if repeat:
                assert first == (state, events, snapshot)
            else:
                first = state, events, snapshot
        (out/'start.json').unlink()
        save('changed.json')
        assert rpc.call('emulator.reset')['context'] == initial['context']
        if after_reset:
            after_reset(peek)
        rpc.call('emulator.snapshot.import', dict(path=str(out/'changed.json')))
        (out/'changed.json').unlink()
        assert save('restored.json') == snapshot
    finally:
        rpc.close()


def test_discrete(out):
    for mapper, prg, chr_page in [(11, 8, 2), (66, 4, 4)]:
        def check(ctx, peek, events):
            assert ctx['prg_banks'] == list(range(prg, prg+4))
            assert peek(0) == chr_page
        replay_board(out, mapper, [(0x9001, 0x12)], check, prg_banks=8, chr_banks=4)
        def conflict(ctx, peek, events):
            assert peek(0) == (2 if mapper == 11 else 0)
        replay_board(out, mapper, [(0x9000, 0x12)], conflict, ines=True, prg_banks=8, chr_banks=4)

    writes = []
    for page in range(4):
        writes += [(0x9001, page)] + ppu_access(0x1000, 40+page)
    for page in range(4):
        def cprom(ctx, peek, events):
            assert ctx['prg_banks'] == [0,1,2,3]
            assert peek(0) == 40 and peek(0x1000) == 40+page
        replay_board(out, 13, writes + [(0x9000 if not page else 0x9001, page or 3)],
                     cprom, prg_banks=2, ines=page == 3)

    banks = [(0xa000, 2), (0xb000, 1), (0xc000, 2), (0xd000, 3), (0xe000, 4)]
    for trigger, expected in [(0xfe8, (2,4)), (0xfd8, (1,3))]:
        banks += ppu_access(trigger) + ppu_access(trigger+0x1000)
        def mmc2(ctx, peek, events):
            assert ctx['prg_banks'] == [2,5,6,7]
            peek(trigger ^ 0x30)
            peek((trigger ^ 0x30)+0x1000)
            assert (peek(0), peek(0x1000)) == expected
        replay_board(out, 9, banks, mmc2, chr_banks=4)

    def command(reg, value):
        return [(0x8000,reg),(0xa000,value)]
    actions = command(9,3)+command(10,4)+command(11,5)+command(0,8)
    actions += command(12,1)+ppu_access(0x2000,77)
    actions += command(8,2)+[(0x6000,None)]
    actions += command(8,0xc0)+[(0x6000,99),(0x6000,None)]
    actions += command(8,0x40)+[(0x6000,None)]
    def sunsoft(ctx, peek, events):
        assert ctx['prg_banks'] == [3,4,5,7] and ctx['prg_6000'] == 'disabled'
        assert peek(0) == 2 and peek(0x2400) == 77
        reads = [e for e in events if e['context'].get('cpu_address') == 0x6000]
        assert [(e['address']['space'],e['address']['offset']) for e in reads] == [
            ('rom',16+2*8192), ('prg_ram',0), ('prg_ram',0), ('cpu',0x6000)]
        assert reads[2]['value'] == 99
    replay_board(out,69,actions,sunsoft,chr_banks=2,prg_ram=7)
    # Execute the same NOP opcode from RAM, without attributing it to ROM.
    def ram_fetch(ctx, peek, events):
        assert ctx['prg_6000'] == {'ram':0}
        assert events[-2]['address']['space'] == 'prg_ram', events[-3:]
    replay_board(out,69,command(8,0xc0)+[(0x6000,0xea),bytes.fromhex('4c 00 60'),bytes([0xea])],
                 ram_fetch,chr_banks=2,prg_ram=7)
    for delay in [4,8]:
        def irq(ctx, peek, events):
            # STA commits at cycle 37. Underflow after delay+1 ticks, then CPU polling.
            assert next(e['cycle'] for e in events if e['kind']=='Interrupt') == 40+delay
        replay_board(out,69,[bytes([0x58])]+command(14,delay)+command(15,0)+command(13,0x81)
                     +[bytes([0xea])]*7,irq,chr_banks=2)


def test_mmc3_boards(out):
    def bank(index, value):
        return [(0x8000,index),(0x8001,value)]

    # Distinct CIRAM patterns in each CHR mode, independent of $A000.
    for mode, expected in [(0,[11,11,22,22]), (0x80,[22,11,22,11])]:
        setup = bank(0,0)+bank(1,128)+ppu_access(0x2000,11)+ppu_access(0x2800,22)
        setup += bank(2,128)+bank(3,0)+bank(4,128)+bank(5,0)
        setup += [(0xa000,0),(0x8000,mode)]
        def txsrom(ctx, peek, events):
            assert [peek(0x2000+i*1024) for i in range(4)] == expected
        replay_board(out,118,setup,txsrom,chr_banks=16,ines=not mode)

    setup = bank(0,0x42)+ppu_access(0,77)+bank(0,8)+ppu_access(0,99)
    setup += ppu_access(0)+bank(1,0x42)+ppu_access(0x800)
    def tqrom(ctx, peek, events):
        assert peek(0) == 2 and peek(0x800) == 77
        reads = [e['address'] for e in events if e['kind']=='Read' and e['context']['origin']=='ppu']
        assert [(a['space'],a['offset']) for a in reads] == [('rom',16+65536+8192),('chr_ram',2048)]
    for ines in (False,True):
        replay_board(out,119,setup,tqrom,chr_banks=8,ines=ines)

    for enable, half in [(0,0),(0xc0,0),(0x80,1)]:
        setup = bank(6,0x13)+bank(0,0x88)+[(0xa001,enable),(0x7fff,3)]
        def multicart(ctx, peek, events):
            assert ctx['prg_banks'] == [half*16+x for x in [3,1,14,15]]
            assert peek(0)==half*32+2
        replay_board(out,47,setup,multicart,prg_banks=16,chr_banks=32,ines=not enable)


def test_mmc5(out):
    for mode, expected in enumerate([[4,5,6,7], [2,3,6,7], [2,3,4,7], [1,3,4,7]]):
        def prg(ctx, peek, events):
            assert ctx['prg_banks'] == expected, ctx
            assert ctx['prg_ram_banks'] == [None]*4
        replay_board(out,5,[(0x5114,129),(0x5115,131),(0x5116,132),(0x5117,7),(0x5100,mode)],
                     prg,chr_banks=4,ines=mode==0)

    unlock = [(0x5102,2),(0x5103,1)]
    actions = [(0x5114,0),(0x5115,4),(0x8000,11),(0x8000,None)] + unlock
    actions += [(0x8000,33),(0xa000,44),(0x5113,4),(0x6000,None),(0x5102,0),(0xa000,55)]
    def mixed(ctx, peek, events):
        assert ctx['prg_banks'] == [None,None,7,7]
        assert ctx['prg_ram_banks'] == [0,1,None,None]
        assert ctx['prg_6000'] == {'ram':1}
        assert [peek(a,'cpu') for a in [0x6000,0x8000,0xa000]] == [44,33,44]
        accesses = [(e['address']['offset'],e['value']) for e in events if e['address']['space']=='prg_ram']
        assert accesses == [(0,255),(0,33),(8192,44),(8192,44)], accesses
    def reset(peek):
        assert [peek(i,'prg_ram') for i in [0,8192]] == [33,255]
    replay_board(out,5,actions,mixed,chr_banks=4,prg_ram=0x77,after_reset=reset)

    def pair(ctx, peek, events):
        assert ctx['prg_ram_banks'] == [1,1,None,None]
        assert peek(0x8000,'cpu') == peek(0xa000,'cpu') == 88
    replay_board(out,5,unlock+[(0x5100,1),(0x5115,4),(0x8000,88)],pair,
                 chr_banks=4,prg_ram=0x77)
    def absent(ctx, peek, events):
        assert ctx['prg_6000'] == 'disabled'
        assert ctx['prg_banks'][0] is None and ctx['prg_ram_banks'][0] is None
        assert all(e['address']['space']!='prg_ram' for e in events)
    replay_board(out,5,unlock+[(0x5113,4),(0x5114,4),(0x8000,44),(0x6000,None)],
                 absent,chr_banks=4,prg_ram=0x90)

    def ram_code(ctx, peek, events):
        assert any(e['kind']=='Instruction' and e['address']['space']=='prg_ram'
                   and e['address']['offset']==0 for e in events)
    replay_board(out,5,unlock+[(0x5114,0),(0x8000,0xea),bytes.fromhex('4c 00 80'),bytes([0xea])],
                 ram_code,prg_ram=7,chr_banks=4)

    def nametables(ctx, peek, events):
        assert [peek(i) for i in (0x2000,0x2400,0x2800,0x2c00,0x2fc0)] == [11,22,33,44,0xaa]
        assert peek(0,'exram') == 33
        assert any(e['address']['space']=='exram' for e in events)
    setup = [(0x5104,2),(0x5c00,33),(0x5104,3),(0x5c00,77),(0x5104,0),
             (0x5105,0xe4),(0x5106,44),(0x5107,2)]
    replay_board(out,5,setup+ppu_access(0x2000,11)+ppu_access(0x2400,22),nametables,chr_banks=4)

    def registers(ctx, peek, events):
        for _ in range(3):
            for address in (0x5015,0xfffa,0xfffb,0x5204,0x9000):
                peek(address,'cpu')
            assert peek(0x5010,'cpu') == 0x81
            assert peek(0x5205,'cpu') == 63
            assert peek(0x5206,'cpu') == 0
    setup = [(0x5205,7),(0x5206,9),(0x5010,0x81),(0x9000,None)]
    replay_board(out,5,setup,registers,chr_banks=4)
    def cleared(ctx, peek, events):
        assert peek(0x5010,'cpu') == 1
    replay_board(out,5,setup+[(0x5010,None)],cleared,chr_banks=4)


def test_mmc5_render(out):
    for extended in [0,1]:
        setup = [(0x5104,2)] + [(0x5c00+i,0x85) for i in range(256)]
        setup += [(0x5104,extended),(0x5127,1),
                 (0x512b,2),(0x5203,1),(0x5204,128),(0x2000,32),(0x2001,0x18)]
        image = nes2_fixture(5,0,setup,chr_banks=4)
        # Test real status and NMI vector reads out of the rendering loop.
        image[16+7*8192+2048:16+7*8192+2054] = bytes.fromhex('ad 04 52 ad fa ff')
        image[16+7*8192+2054:16+7*8192+2057] = bytes.fromhex('58 ea ea')
        path = out/'render.nes'
        path.write_bytes(image)
        rpc = Rpc(path)
        try:
            call = rpc.call
            call('emulator.start')
            call('emulator.step',dict(count=1700))
            def status():
                return call('emulator.memory',dict(address=0x5204,length=1))['bytes'][0]
            call('emulator.memory',dict(address=0x5117,length=1),ok=False)
            before = call('emulator.snapshot.export')
            for _ in range(2):
                assert status() == 0xc0, status()
                call('emulator.memory',dict(address=0xfffa,length=2))
                call('emulator.memory',dict(space='ppu',address=0x2000,length=4))
            assert before == call('emulator.snapshot.export')
            call('trace.configure',dict(enabled=True,kinds=['Read'],capacity=512))
            call('emulator.step',dict(count=100))
            events = call('trace.query',dict(limit=512))['events']
            pages = {(e['address']['offset']-16-65536)//4096 for e in events
                     if e['address']['space']=='rom' and e['context']['origin']=='ppu'}
            assert 3 in pages and (5 if extended else 4) in pages, pages
            if extended:
                assert any(e['context']['origin']=='ppu' and e['value']==0xaa
                           and e['context']['cpu_address'] & 1023 >= 960 for e in events)
            call('emulator.registers.set',dict(registers=dict(pc=0x8800)))
            call('emulator.step',dict(count=1))
            assert status() == 0x40
            call('emulator.step',dict(count=1))
            assert not status()
            call('emulator.snapshot.import',dict(snapshot=before))
            call('trace.configure',dict(enabled=True,kinds=['Interrupt']))
            call('trace.clear')
            call('emulator.registers.set',dict(registers=dict(pc=0x8806)))
            call('emulator.step',dict(count=3))
            assert len(call('trace.query')['events']) == 1
        finally:
            rpc.close()


def test_event(out):
    def serial(address, value):
        return [(address,(value >> i)&1) for i in range(5)]

    low = serial(0xa000,6)
    unlock = low + serial(0xa000,0x16)
    def expect(banks):
        def check(ctx, peek, events):
            assert ctx['prg_banks'] == banks, ctx
            for slot, bank in enumerate(banks):
                assert peek(0x8000+slot*8192,'cpu') == 0xa9
            if banks != [0,1,2,3]:
                assert any(e['kind']=='BankSwitch' and e['context']['after']==ctx for e in events)
        return check
    for locked in [serial(0xa000,0x16), low]:
        replay_board(out,105,locked,expect([0,1,2,3]),prg_banks=16,prg_ram=7)
    replay_board(out,105,unlock,expect([12,13,14,15]),prg_banks=16,ines=True)
    second = unlock + serial(0xa000,0x18) + serial(0xe000,11)
    for mode,banks in [(0,[20,21,22,23]),(8,[16,17,22,23]),(12,[22,23,30,31])]:
        replay_board(out,105,second+serial(0x8000,mode),expect(banks),prg_banks=16,prg_ram=7)
    setup = unlock + serial(0x8000,0x1e) + ppu_access(0x2000,12) + ppu_access(0x2400,34)
    setup += ppu_access(0,56) + serial(0xa000,0x13) + serial(0xc000,1)
    def vertical(ctx, peek, events):
        assert [peek(0x2000+i*1024) for i in range(4)] == [12,34,12,34]
        assert peek(0) == 56
    replay_board(out,105,setup,vertical,prg_banks=16,prg_ram=7)


def main():
 parent=ROOT/'target/nes-tests';parent.mkdir(parents=True,exist_ok=True)
 with tempfile.TemporaryDirectory(dir=parent) as tmp:
  out=pathlib.Path(tmp);rom=out/'synthetic.nes';data,length=fixture();rom.write_bytes(data)
  info=call('inspect',rom);assert info['platform']=='nes' and info['mapper']==0 and info['sha256']==hashlib.sha256(data).hexdigest()
  call('run',rom,'--operations',20,'--timeout-ms',1000)
  mapping=out/'mapping.json';call('map','init',rom,'--output',mapping);call('map','validate',mapping,'--rom',rom)
  s=Rpc(rom)
  s.call('emulator.start');initial=s.call('emulator.snapshot.export');state=s.call('emulator.state')
  for space,address,n in [('rom',0,16),('ram',0,16),('oam',0,16),('palette',0,16),('cpu',0x8000,16),('ppu',0,16)]:s.call('emulator.memory',dict(space=space,address=address,length=n))
  s.call('emulator.memory',dict(address=0x2002),ok=False)
  assert s.call('emulator.snapshot.export')==initial,'inspection changed state'
  s.call('trace.configure',dict(enabled=True,capacity=1000));s.call('emulator.input',dict(buttons=['a']))
  saved=s.call('emulator.snapshot.export')
  def segment():
   s.call('trace.clear');s.call('emulator.audio.clear');v=s.call('emulator.step',dict(unit='frame',count=2,max_operations=100000,timeout_ms=10000));return v,s.call('emulator.snapshot.export'),s.call('emulator.framebuffer'),s.call('trace.query',dict(limit=1000))
  first=segment();assert s.call('emulator.physical_memory',dict(space='ram',address=1,length=1))['bytes'][0]&1==1
  assert first[0]['frames']>=2 and first[2]['width']==256 and first[2]['height']==240
  s.call('emulator.snapshot.import',dict(snapshot=saved));s.call('emulator.input',dict(buttons=['a']));second=segment();assert first==second,'snapshot replay mismatch'
  wav=out/'audio.wav';s.call('emulator.audio.export',dict(path=str(wav)));assert wav.read_bytes()[:4]==b'RIFF' and wav.stat().st_size>44 and any(wav.read_bytes()[44:])
  assert s.call('analysis.coverage')['total']>0 and s.call('analysis.edges')['total']>0
  s.call('trace.configure',dict(enabled=True,capacity=0));s.call('emulator.step',dict(count=20));assert s.call('trace.summary')['retained']==0 and s.call('analysis.contexts')['total']>0
  before=s.call('emulator.snapshot.export');bad=dict(before,rom_sha256='00'*32);s.call('emulator.snapshot.import',dict(snapshot=bad),ok=False);assert s.call('emulator.snapshot.export')==before
  region=dict(id=0,offset=16,length=length,kind='Code',provenance='Manual',label='Reset',comment='Original synthetic register and input loop',views=[dict(cpu='main',cpu_address=0x8000)])
  s.call('map.annotate',dict(region=region));s.call('map.save',dict(path=str(mapping)));before_map=s.call('map.get');s.call('map.annotate',dict(region=dict(region,offset=17)),ok=False);assert before_map==s.call('map.get')
  s.call('emulator.step',dict(count=1));s.call('emulator.registers.set',dict(registers=dict(pc=0x8000,a=7)))
  before_edit=s.call('emulator.state');s.call('emulator.registers.set',dict(registers=dict(pc=65536)),ok=False);assert s.call('emulator.state')==before_edit
  s.call('emulator.memory.write',dict(space='ram',address=2,bytes=[42]));assert s.call('emulator.memory',dict(address=2,length=1))['bytes']==[42]
  s.call('trace.clear');s.call('emulator.step',dict(count=1));assert s.call('emulator.state')['artificial'];assert s.call('analysis.coverage')['items'][0]['address']['context']['artificial']=='true'
  s.close()
  generated=out/'source';call('generate',rom,'--map',mapping,'--out',generated);assert 'lda #$0f' in (generated/'game.asm').read_text();assert call('verify',rom,'--generated',generated)['byte_identical']
  (generated/'game.o').write_bytes(b'stale');call('verify',rom,'--generated',generated)
  (generated/'game.asm').write_text((generated/'game.asm').read_text().replace('lda #$0f','lda #$0e',1));call('verify',rom,'--generated',generated,ok=False)
  # All 256 opcode encodings, deliberate absolute low operands and wrap branches.
  decoded=[];stream=bytearray()
  for op in range(256):
   sample=out/'opcode.nes';image=bytearray(data);image[16:19]=bytes([op,0x01,0x00]);sample.write_bytes(image)
   i=call('decode',sample,'--offset',16,'--count',1)['instructions'][0]['instruction'];stream+=bytes([op,1,0])[:i['length']];decoded.append(i)
  allrom=out/'all.nes';image=bytearray(data);image[16:16+len(stream)]=stream;allrom.write_bytes(image)
  allmap=out/'all.json';call('map','init',allrom,'--output',allmap);m=json.loads(allmap.read_text());m['regions']=[dict(region,length=len(stream),id=1)];m['next_id']=2;allmap.write_text(json.dumps(m))
  call('generate',allrom,'--map',allmap,'--out',out/'all-source');call('verify',allrom,'--generated',out/'all-source')
  # Mapper 2: genuine bank write from fixed window; repeated byte values cannot identify banks.
  banked=out/'banked.nes';b,_=fixture(2,4,0);b=bytearray(b);b[-6:]=bytes([0,0xc0])*3;b[16+3*16384:16+3*16384+8]=bytes.fromhex('a9 02 8d 00 80 4c 05 c0');banked.write_bytes(b)
  s=Rpc(banked);v=s.call('emulator.start');assert v['context']['prg_banks']==[0,1,6,7]
  s.call('trace.configure',dict(enabled=True));s.call('emulator.step',dict(count=2));v=s.call('emulator.state');assert v['context']['prg_banks']==[4,5,6,7]
  assert s.call('trace.summary')['counts']['BankSwitch']>0
  peek=s.call('emulator.memory',dict(address=0x8000,length=1));assert peek['bytes']==[b[16+2*16384]]
  s.call('map.annotate',dict(region=dict(region,offset=16+3*16384,length=8,views=[dict(cpu='main',cpu_address=0xc000,context=dict(prg_banks=[4,5,6,7]))])))
  legacy = out/'old-map.json'
  s.call('map.save', dict(path=str(legacy)))
  old = json.loads(legacy.read_text())
  assert old['regions'][0]['views'][0]['context'] == dict(prg_banks=[4,5,6,7])
  call('map','validate',legacy,'--rom',banked)
  discovered=s.call('analysis.discover',dict(entrypoints=[dict(offset=16+3*16384,cpu_address=0xc000,context=dict(prg_banks=[4,5,6,7]))],max_instructions=10));assert discovered['total']>=1
  s.close()
  test_submappers(out)
  test_discrete(out)
  test_mmc3_boards(out)
  test_mmc5(out)
  test_mmc5_render(out)
  test_event(out)
  # Baseline mapper construction and real MMC1/MMC3 register banking.
  for mapper,banks in [(1,4),(3,1),(4,4),(7,2)]:
   path=out/f'mapper-{mapper}.nes';image,_=fixture(mapper,banks,1);path.write_bytes(image);rpc=Rpc(path);rpc.call('emulator.start');rpc.close()
  for mapper,program,count,bank in [(1,bytes.fromhex('a9 00 8d 00 e0 a9 01 8d 00 e0 a9 00 8d 00 e0 a9 00 8d 00 e0 a9 00 8d 00 e0'),10,4),(4,bytes.fromhex('a9 06 8d 00 80 a9 05 8d 01 80'),4,5)]:
   image,_=fixture(mapper,4,0);image=bytearray(image);image[-6:]=bytes([0,0xc0])*3 if mapper==1 else bytes([0,0xe0])*3
   location=16+3*16384+(0 if mapper==1 else 8192);image[location:location+len(program)]=program
   path=out/f'bank-write-{mapper}.nes';path.write_bytes(image);rpc=Rpc(path);rpc.call('emulator.start');rpc.call('trace.configure',dict(enabled=True,capacity=0));v=rpc.call('emulator.step',dict(count=count));assert v['context']['prg_banks'][0]==bank,(mapper,v);rpc.close()
  # Large physical layout, unsupported mapper reconstruction, trainer/trailer retention.
  for name,image in [('large',fixture(2,64,0)[0]),('trainer',data[:6]+bytes([data[6]|4])+data[7:16]+bytes(512)+data[16:]+b'local-trailer')]:
   path=out/f'{name}.nes';path.write_bytes(image);mapping=out/f'{name}.json';call('map','init',path,'--output',mapping);call('generate',path,'--map',mapping,'--out',out/f'{name}-source');call('verify',path,'--generated',out/f'{name}-source')
 # Exercise the same generated workspace and native-port lifecycle as GB/SNES.
 with tempfile.TemporaryDirectory(prefix='romatlas-nes-workflow-') as temporary:
  work=pathlib.Path(temporary);rom=work/'synthetic.nes';rom.write_bytes(fixture()[0])
  def script(name,*args,ok=True):
   result=subprocess.run(['python3',str(ROOT/'scripts'/name),*map(str,args)],capture_output=True,text=True,timeout=900 if name=="port.py" and args and args[0] in {"check","audit"} else 300)
   if ok:assert result.returncode==0,(name,result.stdout,result.stderr);return json.loads(result.stdout)
   assert result.returncode!=0;return None
  workspace=work/'workspace';script('disassemble.py',rom,'--workspace',workspace,'--json')
  meta=json.loads((workspace/'workspace.json').read_text());assert meta['platform']=='nes' and meta['rom']=='input/game.nes'
  prompt=(workspace/'prompts/disassembly.txt').read_text();assert 'prg_banks' in prompt and 'whole-ROM' in prompt and '65816' not in prompt
  result=subprocess.run(['python3',str(workspace/'run.py'),'baseline'],capture_output=True,text=True);assert result.returncode==0,result.stderr
  script('commentary.py','prepare',workspace,'--json');script('commentary.py','audit',workspace,ok=False)
  source=workspace/'commentary/source';game=(source/'game.asm').read_text();(source/'game.asm').write_text('.include "constants.inc"\n'+game);(source/'constants.inc').write_text('native_constant = $1234 ; original synthetic annotation\n')
  script('commentary.py','verify',workspace);script('commentary.py','read',workspace);assert 'native_constant' in (workspace/'commentary/reading-after.asm').read_text()
  archive=work/'archive';script('archive.py','archive',workspace,'--output',archive,'--name','synthetic-nes')
  manifest=json.loads((archive/'archive.json').read_text());assert manifest['platform']=='nes' and not manifest['editorial_complete'];assert not list(archive.rglob('*.nes'))
  restored=work/'restored';script('archive.py','restore',archive,'--rom',rom,'--out',restored)
  assert (restored/'source/game.asm').read_bytes()==(source/'game.asm').read_bytes()
  port=work/'port';assert script('port.py','prepare',archive,'--rom',rom,'--out',port,'--json')['byte_identical_reference']
  script('port.py','check',port);script('port.py','headless',port,'--frames',2);script('port.py','audit',port,ok=False)
 print('PASS NES: synthetic inspect/RPC/replay/trace/bank identity/all-opcode exact reconstruction')
if __name__=='__main__':main()
