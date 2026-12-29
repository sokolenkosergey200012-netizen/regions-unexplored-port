import json,glob,os,shutil,convert,collections
J='/home/claude/jar4'; P='/home/claude/ru-26.3/src/main'
# beta4 data is the source of truth: find where each file lives in the project
def target(rel):
    for r in ('resources','generated'):
        if os.path.exists(f'{P}/{r}/{rel}'): return f'{P}/{r}/{rel}'
    return f'{P}/resources/{rel}'
files=[]
for root in ['data','assets']+[d for d in os.listdir(J) if d.startswith('overlay.')]:
    for f in glob.glob(f'{J}/{root}/**/*',recursive=True):
        if os.path.isfile(f):
            rel=os.path.relpath(f,J);t=target(rel);os.makedirs(os.path.dirname(t),exist_ok=True);shutil.copyfile(f,t);files.append((rel,t))
# nether_forest_vegetation: spread moves from the feature into the placement
spread={}
for rel,t in files:
    if '/worldgen/configured_feature/' in rel:
        o=json.load(open(t))
        if o.get('type')=='minecraft:nether_forest_vegetation':
            c=o['config'];ns=rel.split('/')[1];name=rel.split('configured_feature/')[1][:-5]
            spread[f'{ns}:{name}']=(c['spread_width'],c['spread_height'])
            json.dump({'type':'minecraft:simple_block','config':{'to_place':c['state_provider']}},open(t,'w'),indent=2)
def trap(n): return {'type':'minecraft:trapezoid','max':n-1,'min':1-n,'plateau':0}
def add_spread(o):
    if isinstance(o,dict):
        ref=o.get('feature')
        if isinstance(ref,str) and ref in spread and 'placement' in o:
            w,h=spread[ref]
            o['placement']+=[{'type':'minecraft:count','count':w*w},
              {'type':'minecraft:offset','x':trap(w),'y':trap(h),'z':trap(w)},
              {'type':'minecraft:block_predicate_filter','predicate':{'type':'minecraft:matching_block_tag','tag':'minecraft:air'}}]
        for v in o.values(): add_spread(v)
    elif isinstance(o,list):
        for v in o: add_spread(v)
n=collections.Counter()
for rel,t in files:
    if not rel.endswith('.json') or rel.startswith('assets'): continue
    p=rel.split('/')
    if rel.startswith('overlay'): p=p[1:]
    if len(p)<3: continue
    old=json.load(open(t));kind=None
    if p[2]=='worldgen': kind=p[3]
    elif p[2] in ('loot_table','advancement'): kind=p[2]
    elif p[2]=='lithostitched': kind='modifier'
    elif p[2]=='wolf_variant' or p[2]=='tags': kind=None
    new=json.loads(json.dumps(old))
    if kind: new=convert.convert(kind,new)
    if kind=='modifier' and new.get('type')=='lithostitched:add_surface_rule':
        lv=new.pop('levels');sr=new.pop('surface_rule')
        new={'type':'lithostitched:set_material_rule','injection_type':new.get('injection_type','prepend'),
             'target_rules':[x for x in lv] if len(lv)>1 else lv[0],
             'material_rule':sr.get('rules',sr) if sr.get('type')=='lithostitched:reference' else sr}
    add_spread(new)
    nt=t.replace('/worldgen/configured_feature/','/worldgen/feature/')
    if new!=old or nt!=t:
        os.remove(t);os.makedirs(os.path.dirname(nt),exist_ok=True);json.dump(new,open(nt,'w'),indent=2);n[kind]+=1
print(dict(n),spread)
