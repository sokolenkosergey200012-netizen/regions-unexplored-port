import math
def state(o):
    p=o.get('Properties'); n=o['Name']
    return {'id':n,'properties':p} if p else n
def noise(a):
    am=a['amplitudes'];n=len(am);nz=[i for i,x in enumerate(am) if x]
    if not nz: return a
    old=(1/6)/(0.1*(1+1/(nz[-1]-nz[0]+1)))
    pa=[abs(x)*0.5**i for i,x in enumerate(am) if x]
    N=(sum(pa)/3)/(math.sqrt(sum((0.2702247831245211*v)**2 for v in pa))*math.sqrt(2))
    r={'base_amplitude':old/N,'base_octave':a['firstOctave']}
    if n>1:r['octave_count']=n
    if any(x!=1 for x in am):r['amplitude_modifiers']=am
    return r
def count(s):
    lo,hi=s['minCount'],s['maxCount']
    return lo if lo==hi else {'type':'minecraft:uniform','max_inclusive':hi,'min_inclusive':lo}
def biome(b):
    sp=b.pop('spawners',None);costs=b.pop('spawn_costs',{})
    prob=b.pop('creature_spawn_probability',None)
    at=b.setdefault('attributes',{})
    if sp is not None:
        cats={k:[{'type':s['type'],'count':count(s),'weight':s['weight']} for s in v] for k,v in sp.items() if v}
        if cats or costs:
            at['minecraft:gameplay/natural_mob_spawns']={'argument':{'spawn_costs':costs,'spawns_by_category':cats},'modifier':'overlay'}
    if prob is not None: at['minecraft:gameplay/creature_world_gen_spawn_probability']=prob
    return b
def walk(o):
    if isinstance(o,list): return [walk(v) for v in o]
    if not isinstance(o,dict): return o
    if 'Name' in o and set(o)<= {'Name','Properties'}: return state(o)
    o={k:walk(v) for k,v in o.items()}
    t=o.get('type')
    if isinstance(t,str) and set(o)=={'type','config'} and isinstance(o['config'],dict):
        o={'type':t,**o['config']}
    if t=='minecraft:simple_state_provider': return o['state']
    if t in RENAME: o['type']=RENAME[t]
    for k in ('noise','slow_noise'):
        if isinstance(o.get(k),dict) and 'amplitudes' in o[k]: o[k]=noise(o[k])
    if t=='minecraft:random_offset':
        xz,y=o.pop('xz_spread',0),o.pop('y_spread',0)
        return {'type':'minecraft:offset','x':xz,'y':y,'z':xz}
    return o
RENAME={'minecraft:weighted_state_provider':'minecraft:weighted',
 'minecraft:rule_based_state_provider':'minecraft:rule_based',
 'minecraft:noise_provider':'minecraft:noise','minecraft:dual_noise_provider':'minecraft:dual_noise',
 'minecraft:noise_threshold_provider':'minecraft:noise_threshold',
 'minecraft:randomized_int_state_provider':'minecraft:randomized_int',
 'minecraft:flat_cache':'minecraft:cache','minecraft:cache_2d':'minecraft:cache',
 'lithostitched:weighted_selector':'minecraft:weighted_random_selector',
 'lithostitched:random_block':'minecraft:random_block'}
def cond(c):
    if isinstance(c,list):
        c=[cond(x) for x in c]
        return c[0] if len(c)==1 else {'type':'minecraft:all_of','terms':c}
    c=dict(c)
    if 'condition' in c and isinstance(c['condition'],str): c={'type':c.pop('condition'),**c}
    for k in ('term',):
        if k in c: c[k]=cond(c[k])
    if 'terms' in c: c['terms']=[cond(x) for x in c['terms']]
    if c.get('type')=='minecraft:block_state_property':
        c={'type':'minecraft:match_block','blocks':c['block'],'state':c.get('properties',{})}
    return c
def loot(o):
    if isinstance(o,list): return [loot(v) for v in o]
    if not isinstance(o,dict): return o
    r={}
    for k,v in o.items():
        if k=='conditions' and isinstance(v,list):
            if v: r['condition']=cond(v)
        elif k=='functions' and isinstance(v,list):
            if v: r['modifier']=loot(v) if len(v)>1 else loot(v[0])
        elif k=='bonus_rolls' and v==0: pass
        elif k=='function' and isinstance(v,str): r['type']=v
        else: r[k]=loot(v)
    return r
def advancement(o):
    rw=o.get('rewards',{})
    for c in o.get('criteria',{}).values():
        cd=c.get('conditions',{})
        if c.get('trigger')=='minecraft:recipe_unlocked' and 'recipe' in cd: cd['recipes']=cd.pop('recipe')
    return o
def convert(kind,o):
    if kind=='loot_table': return loot(o)
    if kind=='advancement': return advancement(o)
    if kind=='noise': return noise(o)
    o=walk(o)
    if kind=='biome': o=biome(o)
    return o
