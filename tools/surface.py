import json,glob,os,shutil
D='src/main/generated/data/regions_unexplored'
SRC=D+'/lithostitched/surface_rule'; DST=D+'/worldgen/material_rule'
def walk(o):
    if isinstance(o,list): return [walk(v) for v in o]
    if not isinstance(o,dict): return o
    o={k:walk(v) for k,v in o.items()}
    t=o.get('type')
    if t=='lithostitched:reference' and 'rules' in o: return o['rules']
    if t=='lithostitched:biome': return {'type':'minecraft:biome','biome_is':o['biomes']}
    return o
for f in glob.glob(SRC+'/**/*.json',recursive=True):
    t=f.replace(SRC,DST); os.makedirs(os.path.dirname(t),exist_ok=True)
    json.dump(walk(json.load(open(f))),open(t,'w'),indent=2)
shutil.rmtree(SRC)

# Nether rules used to be built in Java (RUSurfaceRuleBuilder.nether)
MAX=1.7976931348623157e+308
def block(n): return {'type':'minecraft:block','result_state':n}
def when(c,r): return {'type':'minecraft:condition','if_true':c,'then_run':r}
def seq(*r): return {'type':'minecraft:sequence','sequence':list(r)}
def no(c): return {'type':'minecraft:not','invert':c}
def yb(a): return {'type':'minecraft:y_above','anchor':a,'surface_depth_multiplier':0,'add_stone_depth':False}
def ys(a): return {'type':'minecraft:y_above','anchor':a,'surface_depth_multiplier':0,'add_stone_depth':True}
def noise(n,mn): return {'type':'minecraft:noise_threshold','noise':'minecraft:'+n,'min_threshold':mn,'max_threshold':MAX}
def grad(n,lo,hi): return {'type':'minecraft:vertical_gradient','random_name':n,'true_at_and_below':lo,'false_at_and_above':hi}
def biome(n): return {'type':'minecraft:biome','biome_is':'regions_unexplored:'+n}
ON,UNDER,CEIL,UFLOOR=['minecraft:on_floor','minecraft:under_floor','minecraft:on_ceiling','minecraft:under_floor']
def stone(surface,depth): return {'type':'minecraft:stone_depth','offset':0,'add_surface_depth':depth,'secondary_depth_range':0,'surface_type':surface}
UNDER_CEILING=stone('ceiling',True); UNDER_FLOOR=stone('floor',True); ON_FLOOR=stone('floor',False)
above31=yb({'absolute':31}); above32=yb({'absolute':32}); start30=ys({'absolute':30}); end35=no(ys({'absolute':35}))
hole={'type':'minecraft:hole'}
soul=noise('soul_sand_layer',-0.012); gravel=noise('gravel_layer',-0.012); nrack=noise('netherrack',0.54)
wart=noise('nether_wart',1.17); selector=noise('nether_state_selector',0.0)
B=lambda n:block('minecraft:'+n); R=lambda n:block('regions_unexplored:'+n)
rule=seq(
 when(grad('minecraft:bedrock_floor',{'above_bottom':0},{'above_bottom':5}),B('bedrock')),
 when(no(grad('minecraft:bedrock_roof',{'below_top':5},{'below_top':0})),B('bedrock')),
 when(yb({'below_top':5}),B('netherrack')),
 when(biome('infernal_holt'),seq(
   when(UNDER_CEILING,when(selector,when(no(UNDER_FLOOR),B('blackstone')))),
   when(UNDER_FLOOR,when(nrack,B('blackstone'))))),
 when(ON_FLOOR,seq(
   when(no(above32),when(hole,B('lava'))),
   when(biome('blackstone_basin'),seq(when(nrack,B('blackstone')),when(above31,R('cobalt_nylium')))),
   when(biome('glistering_meadow'),when(no(noise('netherrack',0.45)),when(above31,seq(when(wart,R('glistering_wart')),R('glistering_nylium'))))),
   when(biome('mycotoxic_undergrowth'),when(no(nrack),when(above31,seq(when(wart,B('netherrack')),R('mycotoxic_nylium'))))),
   when(biome('infernal_holt'),seq(when(nrack,B('blackstone')),when(above31,R('brimsprout_nylium')))))),
 when(biome('blackstone_basin'),seq(when(UNDER_CEILING,when(selector,B('blackstone'))),when(UNDER_FLOOR,B('blackstone')))),
 when(biome('redstone_abyss'),seq(
   when(UNDER_FLOOR,when(soul,seq(when(no(hole),when(start30,when(end35,B('soul_sand')))),B('netherrack')))),
   when(ON_FLOOR,when(above31,when(end35,when(gravel,seq(when(above32,B('gravel')),when(no(hole),B('gravel')))))))))
)
json.dump(rule,open(DST+'/nether.json','w'),indent=2)
json.dump({'type':'lithostitched:set_material_rule','injection_type':'prepend','target_rules':'minecraft:nether',
  'material_rule':'regions_unexplored:nether'},open(D+'/lithostitched/worldgen_modifier/surface_rule/nether.json','w'),indent=2)
