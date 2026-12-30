"""Second data pass: fixes the 26.3 formats that the first converter missed (found by booting a server)."""
import glob, json, os

vanilla = {'minecraft:' + os.path.basename(f)[:-5]
           for f in glob.glob('/home/claude/v263/data/minecraft/worldgen/block_state_provider/*.json')}
PROVIDERS = {'to_place', 'trunk_provider', 'foliage_provider', 'below_trunk_provider', 'cap_provider', 'stem_provider',
             'glow_block_provider', 'state_provider', 'block_state_provider', 'provider', 'block_provider',
             'secondary_provider', 'branch_provider', 'root_provider', 'stock_provider', 'slope', 'slopeTop',
             'fallback', 'then', 'ground_state'}

def fix(o, providers):
    if isinstance(o, list):
        return [fix(v, providers) for v in o]
    if not isinstance(o, dict):
        return o
    o = {k: fix(v, providers) for k, v in o.items()}
    t = o.get('type')
    if t == 'minecraft:tree' and 'dirt_provider' in o:
        o['below_trunk_provider'] = o.pop('dirt_provider')
        o.pop('force_dirt', None)
    for k in list(o):
        v = o[k]
        if providers and k in PROVIDERS and isinstance(v, str) and ':' in v and not v.startswith('#') and v not in vanilla:
            o[k] = {'id': v}
    if t == 'minecraft:weighted_random_selector':
        o['features'] = [e if 'data' in e else {'data': e, 'weight': 1} for e in o['features']]
    if t == 'lithostitched:weighted' and 'entries' in o:
        o['providers'] = o.pop('entries')
    if t == 'lithostitched:weighted':
        o['providers'] = [e if 'data' in e else {'data': e, 'weight': 1} for e in o['providers']]
    seq = lambda v: {'type': 'minecraft:sequence', 'sequence': v} if isinstance(v, list) else v
    for k in ('then_run', 'material_rule'):
        if k in o:
            o[k] = seq(o[k])
    if t == 'minecraft:sequence':
        o['sequence'] = [seq(v) for v in o['sequence']]
    if t == 'lithostitched:offset' and 'x_offset' in o:
        o = {'type': 'minecraft:offset', 'x': o['x_offset'], 'y': o['y_offset'], 'z': o['z_offset']}
    if t == 'lithostitched:placed' and 'placement' in o:
        o['feature'] = {'feature': o['feature'], 'placement': o.pop('placement')}
    if t in ('minecraft:cache', 'minecraft:interpolated', 'minecraft:blend_density') and 'argument' in o:
        o['input'] = o.pop('argument')
    if t in ('minecraft:add', 'minecraft:mul', 'minecraft:min', 'minecraft:max') and 'argument1' in o:
        o['left'], o['right'] = o.pop('argument1'), o.pop('argument2')
    return o

import sys
sys.path.insert(0, 'tools')
from convert import cond

changed = 0
for f in glob.glob('src/main/**/advancement/**/*.json', recursive=True):
    o = json.load(open(f))
    new = json.loads(json.dumps(o))
    for c in new.get('criteria', {}).values():
        conditions = c.get('conditions', {})
        for k, v in list(conditions.items()):
            if isinstance(v, list) and v and all(isinstance(e, dict) and 'condition' in e for e in v):
                conditions[k] = cond(v)
    if new != o:
        json.dump(new, open(f, 'w'), indent=2)
        changed += 1
for f in glob.glob('src/main/**/*.json', recursive=True):
    if '/worldgen/' not in f and '/lithostitched/' not in f:
        continue
    old = json.load(open(f))
    new = fix(old, '/worldgen/feature/' in f)
    if '/worldgen/material_rule/' in f and isinstance(new, list):
        new = {'type': 'minecraft:sequence', 'sequence': new}
    if new != old:
        json.dump(new, open(f, 'w'), indent=2)
        changed += 1
print('changed', changed)
