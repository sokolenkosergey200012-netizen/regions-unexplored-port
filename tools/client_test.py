#!/usr/bin/env python3
"""Boots a server and a real client (virtual display), joins, visits several RU biomes and takes screenshots."""
import glob, os, re, socket, struct, subprocess, sys, time

os.makedirs('run', exist_ok=True)
os.makedirs('shots', exist_ok=True)
open('run/eula.txt', 'w').write('eula=true\n')
open('run/server.properties', 'w').write(
    'online-mode=false\nenable-rcon=true\nrcon.password=smoke\nrcon.port=25575\nlevel-seed=12345\n'
    'max-tick-time=-1\nview-distance=8\nsimulation-distance=5\nspawn-protection=0\ndifficulty=peaceful\n')
open('run/options.txt', 'w').write(
    'onboardAccessibility:false\nskipMultiplayerWarning:true\njoinedFirstServer:true\npauseOnLostFocus:false\n'
    'enableVsync:false\nmaxFps:30\nrenderDistance:8\nnarrator:0\ntutorialStep:none\nfov:0.5\nguiScale:2\n')

# software window-system integration: without it Vulkan presentation hangs on a virtual X display
os.environ['MESA_VK_WSI_DEBUG'] = 'sw'
os.environ['MESA_VK_WSI_PRESENT_MODE'] = 'immediate'

def start(task, logname, extra=()):
    return subprocess.Popen(['./gradlew', task, '--no-configuration-cache', '-q', *extra],
                            stdout=open(logname, 'w'), stderr=subprocess.STDOUT)

def text(name):
    return open(name, errors='replace').read() if os.path.exists(name) else ''

def wait(name, needle, proc, seconds):
    t = time.time()
    while needle not in text(name):
        if proc.poll() is not None or time.time() - t > seconds:
            return False
        time.sleep(3)
    return True

def shot(name):
    subprocess.run(['import', '-window', 'root', '-resize', '960x', f'shots/{name}.jpg'])

def problems(name, tail):
    lines = text(name).split('\n')
    seen = set()
    for l in lines:
        if re.search(r'/ERROR\]|/FATAL\]|Exception|Caused by|Missing|missing|Unable to|Failed to|/WARN\].*regions', l):
            key = re.sub(r'^\[[^\]]*\] ', '', l)[:200]
            if key not in seen:
                seen.add(key)
                print(l[:300])
            if len(seen) > 150:
                break
    if tail:
        print('\n'.join(l[:300] for l in lines[-120:]))

def finish(code):
    print('==== client problems ====')
    problems('client.log', code != 0)
    print('==== server problems ====')
    problems('server.log', False)
    subprocess.run("pkill -f '[K]notClient'; pkill -f '[K]notServer'", shell=True)
    sys.exit(code)

server = start('runServer', 'server.log')
if not (wait('server.log', 'RCON running', server, 900) and wait('server.log', 'Done (', server, 300)):
    print('SERVER DID NOT START')
    finish(1)
print('SERVER STARTED')
client = start('runClient', 'client.log', ('--args=--quickPlayMultiplayer 127.0.0.1:25565',))
if not wait('server.log', 'joined the game', client, 420):
    print('CLIENT DID NOT JOIN, client exit code', client.poll())
    for pid in subprocess.run("pgrep -f '[K]notClient|[K]notServer'", shell=True, capture_output=True, text=True).stdout.split():
        dump = subprocess.run(['jstack', pid], capture_output=True, text=True).stdout
        print('==== threads of', pid)
        for block in dump.split('\n\n'):
            if re.match(r'"(Render thread|Server thread|Netty|main|Worker)', block) and 'regions' in block or block.startswith(('"Render thread"', '"Server thread"')) or ('Netty' in block[:40] and 'net.minecraft' in block):
                print(block[:2500])
    print('==== client log after Connecting')
    print(text('client.log').split('Connecting to', 1)[-1][-6000:])
    shot('failed')
    finish(1)
player = re.search(r'(\S+) joined the game', text('server.log'))[1]
print('CLIENT JOINED as', player)
time.sleep(20)

def recv(s):
    def exact(n):
        b = b''
        while len(b) < n:
            c = s.recv(n - len(b))
            if not c:
                raise ConnectionError('rcon closed')
            b += c
        return b
    return exact(struct.unpack('<i', exact(4))[0])[8:-2].decode(errors='replace')

def send(s, kind, body):
    p = struct.pack('<ii', 1, kind) + body.encode() + b'\0\0'
    s.sendall(struct.pack('<i', len(p)) + p)
    return recv(s)

rcon = socket.create_connection(('127.0.0.1', 25575), timeout=300)
send(rcon, 3, 'smoke')

def cmd(c):
    r = send(rcon, 2, c)
    print('>', c, '->', r[:120])
    return r

for c in (f'gamemode creative {player}', 'time set day', 'weather clear', 'gamerule advance_time false',
          'gamerule spawn_mobs false'):
    cmd(c)

# blocks side by side on a platform: shows models, textures and tints
cmd(f'tp {player} 0 250 0')
time.sleep(3)
cmd('fill -12 219 -2 12 219 14 minecraft:smooth_stone')
blocks = ('pine_log pine_planks pine_leaves apple_oak_leaves silver_birch_leaves magnolia_leaves blue_magnolia_leaves '
          'redwood_log willow_door larch_sapling hyssop daisy barley prismoss prismaglass redstone_bud duskmelon '
          'peat_grass_block silt_grass_block chalk_grass_block ash_vent blue_bioshroom glister_bulb brimwood_planks '
          'maple_leaves joshua_leaves palm_leaves cobalt_nylium steppe_grass cattail frozen_grass tsubaki').split()
for i, b in enumerate(blocks):
    x, z = -10 + (i % 8) * 3, 3 + (i // 8) * 3
    cmd(f'setblock {x} 220 {z} regions_unexplored:{b}')
cmd('summon minecraft:zombie 0 220 0 {NoAI:1b}')
cmd(f'tp {player} 0 227 -7 0 35')
time.sleep(15)
shot('blocks')

def visit(biome, dim='overworld', height=30):
    r = cmd(f'execute in minecraft:{dim} run locate biome regions_unexplored:{biome}')
    m = re.search(r'at \[(-?\d+), (-?\d+|~), (-?\d+)\]', r)
    if not m:
        return
    x, z = int(m[1]), int(m[3])
    cmd(f'gamemode spectator {player}')
    cmd(f'execute in minecraft:{dim} run tp {player} {x} 200 {z}')
    time.sleep(25)
    y = 45
    if dim == 'overworld':
        r = cmd(f'execute in minecraft:overworld positioned {x} 0 {z} positioned over motion_blocking run '
                f'summon minecraft:marker ~ ~ ~ {{Tags:["h"]}}')
        r = cmd('data get entity @e[tag=h,limit=1] Pos[1]')
        cmd('kill @e[tag=h]')
        m = re.search(r'(-?\d+)\.', r)
        y = (int(m[1]) if m else 90) + height
    cmd(f'execute in minecraft:{dim} run tp {player} {x} {y} {z} 0 30')
    time.sleep(30)
    shot(biome)
    if client.poll() is not None:
        raise RuntimeError('client exited while viewing ' + biome)

code = 0
try:
    for b in ('maple_forest', 'redwoods', 'joshua_desert', 'magnolia_woodland', 'bioshroom_caves', 'bayou'):
        visit(b, height=18)
    for b in ('glistering_meadow', 'infernal_holt'):
        visit(b, 'the_nether')
    cmd('stop')
    time.sleep(10)
except Exception as e:
    print('TEST FAILED:', repr(e))
    shot('failed')
    code = 1
finish(code)
