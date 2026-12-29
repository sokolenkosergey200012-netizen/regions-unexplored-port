import glob,re
J='src/main/java/net/regions_unexplored'
TF='net.minecraft.world.level.levelgen.feature.TreeFeature'
def edit(path,pairs):
    p=f'{J}/{path}.java';s=open(p).read()
    for a,b in pairs:
        assert a in s,(path,a)
        s=s.replace(a,b)
    open(p,'w').write(s)
def add_import(s,imp):
    if f'import {imp};' in s: return s
    return s.replace('\nimport ',f'\nimport {imp};\nimport ',1)
for f in glob.glob(J+'/**/*.java',recursive=True):
    if '/datagen/' in f: continue
    s=open(f).read();o=s
    # placers: TreeConfiguration became TreeFeature
    if '/worldgen/' in f or '/mixin/' in f:
        s=s.replace('import net.minecraft.world.level.levelgen.feature.configurations.TreeConfiguration;',f'import {TF};')
        s=re.sub(r'\bTreeConfiguration\b',"TreeFeature",s)
        s=re.sub(r'\bconfig\.(trunkProvider|foliageProvider)\b(?!\()',r'config.\1().value()',s)
    # block codecs no longer exist
    s=re.sub(r'\n[ \t]*public static (?:final )?(?:final )?MapCodec<[^;=]*>\s+CODEC\s*=\s*(?:[\w.]+\.)?simpleCodec\([^;]*;[ \t]*',"",s)
    if '/block/' in f:
        s=re.sub(r'\n[ \t]*public static (?:final )?MapCodec<[^;=]*>\s+CODEC\s*=[^;]*propertiesCodec\(\)[^;]*;',"",s,flags=re.S)
        s=re.sub(r'\n(?:[ \t]*@Override\s*\n)?[ \t]*(?:public|protected)\s+MapCodec<[^>]*(?:<[^>]*>)?[^>]*>\s+codec\(\)\s*\{[^{}]*\}',"",s)
        s=re.sub(r'\.(isValidBonemealTarget|performBonemeal)\(((?:level|serverLevel), (?:random, )?\w+, \w+)\)',r'.\1(\2, net.minecraft.world.level.block.BonemealSource.INTERACTION)',s)
    # entity and block entity types moved to holder classes
    for cls,new,names in [('EntityType','EntityTypes','OCELOT|PARROT|FROG'),('BlockEntityType','BlockEntityTypes','SIGN|HANGING_SIGN|BEEHIVE')]:
        if re.search(r'\b%s\.(%s)\b'%(cls,names),s):
            s=re.sub(r'\b%s\.(%s)\b'%(cls,names),new+r'.\1',s)
            pkg='net.minecraft.world.entity' if cls=='EntityType' else 'net.minecraft.world.level.block.entity'
            s=add_import(s,f'{pkg}.{new}')
    s=s.replace('BlockStateProvider.simple(','BlockStateProvider.of(').replace('import static net.minecraft.world.level.levelgen.feature.stateproviders.BlockStateProvider.simple;','import static net.minecraft.world.level.levelgen.feature.stateproviders.BlockStateProvider.of;')
    s=s.replace('RegistryCodecs.homogeneousList(','RegistryCodecs.holderSet(')
    if s!=o: open(f,'w').write(s)

# state providers are now interface implementations registered by codec
for n in ['KeyHackStateProvider','RandomizedGroundCoverStateProvider']:
    p=f'{J}/worldgen/stateprovider/{n}.java';s=open(p).read()
    s=s.replace('extends BlockStateProvider','implements BlockStateProvider')
    s=re.sub(r'\n\s*public static final BlockStateProviderType<\w+> TYPE = [^;]*;','',s)
    s=re.sub(r'protected BlockStateProviderType<\?> type\(\) \{\s*return TYPE;',f'public MapCodec<{n}> codec() {{\n\t\treturn CODEC;',s)
    s=s.replace('getState(WorldGenLevel level','getState(net.minecraft.world.level.LevelAccessor level')
    s=re.sub(r'import [\w.]*BlockStateProviderType;\n','',s)
    s=s.replace('SimpleBlockConfiguration','SimpleBlockFeature')
    s=re.sub(r'import [\w.]*configurations\.SimpleBlockFeature;','import net.minecraft.world.level.levelgen.feature.SimpleBlockFeature;',s)
    open(p,'w').write(s)
p=f'{J}/registry/RUBlockStateProviderTypes.java';s=open(p).read()
a=s.index('public interface');head=s[:a]
head=re.sub(r'import [\w.]*BlockStateProviderType;\n','',head)
head=add_import(head,'com.mojang.serialization.MapCodec')
open(p,'w').write(head+'''public interface RUBlockStateProviderTypes {
    Supplier<MapCodec<RandomizedGroundCoverStateProvider>> RANDOMIZED_GROUND_COVER = register("randomized_ground_cover", RandomizedGroundCoverStateProvider.CODEC);
    Supplier<MapCodec<KeyHackStateProvider>> KEY_HACK = register("key_hack", KeyHackStateProvider.CODEC);

    static <T extends BlockStateProvider> Supplier<MapCodec<T>> register(String name, MapCodec<T> codec) {
        Registrar.register(BuiltInRegistries.BLOCK_STATE_PROVIDER_TYPE, name, () -> codec);
        return () -> codec;
    }

    static void init() {
    }
}
''')
# root placers take a holder
edit('worldgen/rootplacer/WillowRootPlacer',[('BlockStateProvider rootProvider,','net.minecraft.core.Holder<BlockStateProvider> rootProvider,'),
  ('BlockStateProvider.of(block)','BlockStateProvider.holderOf(block)')])
p=f'{J}/worldgen/rootplacer/MagnoliaRootPlacer.java';s=open(p).read()
s=re.sub(r'\bBlockStateProvider (rootProvider)\b',r'net.minecraft.core.Holder<BlockStateProvider> \1',s)
s=s.replace('BlockStateProvider.of(','BlockStateProvider.holderOf(');open(p,'w').write(s)

# tree growers: build the weighted lists that the new constructor takes
p=f'{J}/block/sapling/RUTreeGrowers.java';s=open(p).read()
s=s.replace('new TreeGrower(','grower(')
s=s.rstrip()[:-1]+'''
    static TreeGrower grower(String name, float chance,
            Optional<ResourceKey<Feature>> mega, Optional<ResourceKey<Feature>> rareMega,
            Optional<ResourceKey<Feature>> tree, Optional<ResourceKey<Feature>> rareTree,
            Optional<ResourceKey<Feature>> flowers, Optional<ResourceKey<Feature>> rareFlowers) {
        return new TreeGrower(name, weighted(tree, rareTree, chance), weighted(mega, rareMega, chance),
            weighted(flowers, rareFlowers, chance), tree.or(() -> mega).orElseThrow());
    }

    static net.minecraft.util.random.WeightedList<ResourceKey<Feature>> weighted(
            Optional<ResourceKey<Feature>> common, Optional<ResourceKey<Feature>> rare, float chance) {
        var builder = net.minecraft.util.random.WeightedList.<ResourceKey<Feature>>builder();
        int rareWeight = rare.isPresent() ? Math.round(chance * 100) : 0;
        common.ifPresent(key -> builder.add(key, 100 - rareWeight));
        if (rareWeight > 0) builder.add(rare.get(), rareWeight);
        return builder.build();
    }
}
'''
open(p,'w').write(s)
