#!/usr/bin/env python3
"""Headless dedicated-server smoke test: boots the mod, locates every biome, places every feature."""
import glob, os, re, socket, struct, subprocess, sys, time

os.makedirs('run', exist_ok=True)
open('run/eula.txt', 'w').write('eula=true\n')
open('run/server.properties', 'w').write(
    'online-mode=false\nenable-rcon=true\nrcon.password=smoke\nrcon.port=25575\n'
    'level-seed=12345\nmax-tick-time=-1\nview-distance=6\nsimulation-distance=5\nspawn-protection=0\n')

log = open('server.log', 'w')
server = subprocess.Popen(['./gradlew', 'runServer', '--no-configuration-cache', '-q'], stdout=log, stderr=subprocess.STDOUT)

def text():
    return open('server.log', errors='replace').read()

def report(code):
    print('==== server problems ====')
    lines = text().split('\n')
    shown = 0
    for i, l in enumerate(lines):
        if re.search(r'/ERROR\]|/FATAL\]|Exception|Caused by|Failed to|Couldn\'t|\/WARN\].*regions_unexplored', l):
            print(l[:400]); shown += 1
            if shown >= 250:
                break
    if code:
        print('==== last 150 lines ====')
        print('\n'.join(l[:400] for l in lines[-150:]))
    sys.exit(code)

start = time.time()
while 'Done (' not in text() or 'RCON running' not in text():
    if server.poll() is not None or time.time() - start > 900:
        print('SERVER DID NOT START')
        server.kill()
        report(1)
    time.sleep(3)
print('SERVER STARTED')

def recv(s):
    def exact(n):
        b = b''
        while len(b) < n:
            c = s.recv(n - len(b))
            if not c:
                raise ConnectionError('rcon closed')
            b += c
        return b
    size = struct.unpack('<i', exact(4))[0]
    return exact(size)[8:-2].decode(errors='replace')

def send(s, kind, body):
    p = struct.pack('<ii', 1, kind) + body.encode() + b'\0\0'
    s.sendall(struct.pack('<i', len(p)) + p)
    return recv(s)

rcon = socket.create_connection(('127.0.0.1', 25575), timeout=300)
send(rcon, 3, 'smoke')

def cmd(c):
    return send(rcon, 2, c)

def ids(kind):
    out = []
    for root in ('src/main/generated', 'src/main/resources'):
        base = f'{root}/data/regions_unexplored/worldgen/{kind}/'
        out += [f[len(base):-5] for f in glob.glob(base + '**/*.json', recursive=True)]
    return sorted(set(out))

failed = 0
try:
    found = 0
    biomes = ids('biome')
    for b in biomes:
        for dim in ('overworld', 'the_nether'):
            r = cmd(f'execute in minecraft:{dim} run locate biome regions_unexplored:{b}')
            m = re.search(r'at \[(-?\d+), (-?\d+|~), (-?\d+)\]', r)
            if m:
                found += 1
                x, z = int(m[1]), int(m[3])
                r2 = cmd(f'execute in minecraft:{dim} run forceload add {x-16} {z-16} {x+16} {z+16}')
                time.sleep(1.5)
                cmd(f'execute in minecraft:{dim} run forceload remove all')
                print('BIOME OK', dim, b, x, z)
                break
        else:
            print('BIOME NOT FOUND', b, r[:150])
    print(f'BIOMES located {found}/{len(biomes)}')

    print(cmd('forceload add -48 -48 48 48'))
    time.sleep(5)
    for mob in ('sheep', 'villager', 'zombie'):
        print(cmd(f'summon minecraft:{mob} 0 200 0'))
    print(cmd('gamerule max_block_modifications 200000'))
    def reset():
        cmd('fill -20 199 -20 20 199 20 minecraft:grass_block')
        for y in range(200, 250, 10):
            cmd(f'fill -20 {y} -20 20 {y+9} 20 minecraft:air')
    reset()
    print('FILL', cmd('fill -20 200 -20 20 209 20 minecraft:stone'), cmd('fill -20 200 -20 20 209 20 minecraft:air'))
    features = ids('feature')
    def place(f, ground, extra=(), y=200):
        reset()
        cmd(f'fill -20 199 -20 20 199 20 {ground}')
        for e in extra:
            cmd(e)
        return 'Placed' in cmd(f'place feature regions_unexplored:{f} 0 {y} 0')
    water = ('fill -20 200 -20 20 200 20 minecraft:water',)
    deep = ('fill -20 200 -20 20 206 20 minecraft:water',)
    roof = ('fill -20 206 -20 20 206 20 minecraft:netherrack',)
    cave = ('fill -20 206 -20 20 206 20 minecraft:stone',)
    setups = [('minecraft:grass_block', ()), ('minecraft:netherrack', ()), ('minecraft:netherrack', roof),
              ('minecraft:sand', ()), ('minecraft:sand', water), ('minecraft:dirt', water), ('minecraft:sand', deep),
              ('minecraft:stone', cave), ('minecraft:soul_sand', ()), ('minecraft:red_sand', ()), ('minecraft:mud', ())]
    for n in ('brimsprout', 'cobalt', 'glistering', 'mycotoxic', 'blackstone'):
        for block in (f'regions_unexplored:{n}_nylium', f'regions_unexplored:{n}_nyliium'):
            if 'Unknown' not in (r := cmd(f'setblock 0 250 0 {block}')) and 'Incorrect' not in r:
                setups += [(block, ()), (block, roof)]
    cmd('setblock 0 250 0 minecraft:air')
    placed = 0
    for f in features:
        for ground, extra in setups:
            if place(f, ground, extra):
                placed += 1
                break
        else:
            print('FEATURE FAILED', f)
    print(f'FEATURES placed {placed}/{len(features)}')
    print(cmd('stop'))
    server.wait(timeout=300)
except Exception as e:
    print('SERVER DIED DURING TEST:', repr(e))
    failed = 1
    server.kill()
report(failed)
