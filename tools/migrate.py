import glob,re
ROOT='src/main/java/net/regions_unexplored'
P='net.regions_unexplored.compat.'
IMPORTS={
 'net.minecraft.world.level.levelgen.feature.configurations.'+n: P+n for n in
 ['FeatureConfiguration','NoneFeatureConfiguration','ProbabilityFeatureConfiguration','ColumnFeatureConfiguration']}
IMPORTS['net.minecraft.world.level.levelgen.feature.FeaturePlaceContext']=P+'FeaturePlaceContext'
classes={}
for l in open('tools/classes.txt'):
    c=l.split()[1].replace('/','.'); classes.setdefault(c.rsplit('.',1)[1],[]).append(c)
RENAMED={'DripstoneThickness':'SpeleothemThickness','ConfiguredFeature':'Feature','SurfaceRules':None}
for f in glob.glob(ROOT+'/**/*.java',recursive=True):
    if '/datagen/' in f or '/compat/' in f and f.startswith(ROOT+'/compat'): continue
    s=open(f).read();o=s
    for a,b in IMPORTS.items(): s=s.replace(f'import {a};',f'import {b};')
    if 'levelgen.feature.configurations.*;' in s:
        s=s.replace('import net.minecraft.world.level.levelgen.feature.configurations.*;',
          ''.join(f'import {P}{n};\n' for n in ['FeatureConfiguration','NoneFeatureConfiguration','ProbabilityFeatureConfiguration','ColumnFeatureConfiguration']))
    # features
    if re.search(r'extends Feature<',s) and 'TreeConfiguration>' not in s.split('class')[0]:
        s=re.sub(r'(class\s+\w+(?:<[^{]*?>)?\s+extends\s+)Feature<',r'\1LegacyFeature<',s)
        if 'LegacyFeature<' in s: s=s.replace('import net.minecraft.world.level.levelgen.feature.Feature;',f'import {P}LegacyFeature;')
        if 'LegacyFeature<' in s and f'import {P}LegacyFeature;' not in s: s=s.replace('\nimport ',f'\nimport {P}LegacyFeature;\nimport ',1)
    s=re.sub(r'ConfiguredFeature<\s*\?\s*,\s*\?\s*>','Feature',s)
    s=s.replace('Registries.CONFIGURED_FEATURE','Registries.FEATURE')
    for a,b in [('DripstoneThickness','SpeleothemThickness'),('DRIPSTONE_THICKNESS','SPELEOTHEM_THICKNESS'),('PushReaction.DESTROY','PushReaction.POPPED'),('PushReaction.BLOCK','PushReaction.IMMOVEABLE'),('PushReaction.NORMAL','PushReaction.PUSH_PULL')]:
        s=re.sub(r'\b%s\b'%re.escape(a),b,s)
    # moved classes: same simple name, different package
    def fix(m):
        full=m[1]; simple=full.rsplit('.',1)[1]
        simple={'ConfiguredFeature':'Feature','DripstoneThickness':'SpeleothemThickness'}.get(simple,simple)
        if full.replace('.','.') in classes.get(simple,[]): return m[0]
        c=classes.get(simple,[])
        parts=full.split('.')
        if parts[-2][0].isupper(): return m[0]   # nested class
        return f'import {c[0]};' if len(c)==1 else m[0]
    s=re.sub(r'^import (net\.minecraft\.[\w.]+);',fix,s,flags=re.M)
    s=re.sub(r'(^import [\w.]+;\n)(?:\1)+',r'\1',s,flags=re.M)
    lines=s.split('\n');seen=set();out=[]
    for l in lines:
        if l.startswith('import '):
            if l in seen: continue
            seen.add(l)
        out.append(l)
    s='\n'.join(out)
    # BonemealableBlock gained a BonemealSource argument
    if 'performBonemeal' in s or 'isValidBonemealTarget' in s or 'isBonemealSuccess' in s:
        def sig(m):
            if 'BonemealSource' in m[0]: return m[0]
            return m[1]+m[2]+', net.minecraft.world.level.block.BonemealSource source)'
        s=re.sub(r'((?:public|protected)\s+(?:boolean|void)\s+(?:performBonemeal|isValidBonemealTarget|isBonemealSuccess)\s*\()([^)]*)\)',sig,s)
    if s!=o: open(f,'w').write(s)
p=ROOT+'/registry/RUFeatureTypes.java';s=open(p).read()
s=re.sub(r'Supplier<Feature<(\w+)>>',r'Supplier<LegacyFeature<\1>>',s)
s=re.sub(r'private static <FC extends FeatureConfiguration>.*?\n    }\n',
'''private static <FC> Supplier<LegacyFeature<FC>> register(String name, LegacyFeature<FC> feature) {
        Registrar.register(BuiltInRegistries.FEATURE_TYPE, name, () -> feature.mapCodec());
        return () -> feature;
    }
''',s,flags=re.S)
if f'import {P}LegacyFeature;' not in s: s=s.replace('\nimport ',f'\nimport {P}LegacyFeature;\nimport ',1)
s=s.replace('import net.minecraft.world.level.levelgen.feature.Feature;\n','')
open(p,'w').write(s)
