package net.regions_unexplored.registry;

import net.regions_unexplored.compat.LegacyFeature;
import java.util.function.Supplier;

import net.regions_unexplored.world.level.feature.*;
import net.regions_unexplored.world.level.feature.bioshroom.GiantBlueBioshroomFeature;
import net.regions_unexplored.world.level.feature.bioshroom.GiantGreenBioshroomFeature;
import net.regions_unexplored.world.level.feature.bioshroom.GiantPinkBioshroomFeature;
import net.regions_unexplored.world.level.feature.bioshroom.GiantYellowBioshroomFeature;
import net.regions_unexplored.world.level.feature.configuration.*;
import net.regions_unexplored.world.level.feature.tree.*;
import net.regions_unexplored.world.level.feature.tree.nether.BrimWillowFeature;
import net.regions_unexplored.world.level.feature.tree.nether.TallBrimWillowFeature;
import net.minecraft.core.registries.BuiltInRegistries;
import net.regions_unexplored.compat.FeatureConfiguration;
import net.regions_unexplored.compat.NoneFeatureConfiguration;
import net.regions_unexplored.compat.ProbabilityFeatureConfiguration;
import net.regions_unexplored.compat.ColumnFeatureConfiguration;

import net.regions_unexplored.module.platform.Registrar;
import net.regions_unexplored.world.level.feature.bioshroom.*;
import net.regions_unexplored.world.level.feature.tree.nether.*;
import net.regions_unexplored.worldgen.feature.CarvedLimitedPoolFeature;
import net.regions_unexplored.worldgen.feature.RUFallenTreeFeature;
import net.regions_unexplored.worldgen.feature.RURockFeature;
import net.regions_unexplored.worldgen.feature.config.CarvedLimitedPoolFeatureConfig;
import net.regions_unexplored.worldgen.feature.config.FallenTreeConfig;
import net.regions_unexplored.worldgen.feature.config.RockFeatureConfig;

public interface RUFeatureTypes {
    // Trees
    Supplier<LegacyFeature<GiantBioshroomConfiguration>> GIANT_BLUE_BIOSHROOM = register("giant_blue_bioshroom", new GiantBlueBioshroomFeature(GiantBioshroomConfiguration.CODEC));
    Supplier<LegacyFeature<GiantBioshroomConfiguration>> GIANT_GREEN_BIOSHROOM = register("giant_green_bioshroom", new GiantGreenBioshroomFeature(GiantBioshroomConfiguration.CODEC));
    Supplier<LegacyFeature<GiantBioshroomConfiguration>> GIANT_PINK_BIOSHROOM = register("giant_pink_bioshroom", new GiantPinkBioshroomFeature(GiantBioshroomConfiguration.CODEC));
    Supplier<LegacyFeature<GiantBioshroomConfiguration>> GIANT_YELLOW_BIOSHROOM = register("giant_yellow_bioshroom", new GiantYellowBioshroomFeature(GiantBioshroomConfiguration.CODEC));
    Supplier<LegacyFeature<NoneFeatureConfiguration>> SMALL_YELLOW_BIOSHROOM = register("small_yellow_bioshroom", new YellowBioshroomShrubFeature(NoneFeatureConfiguration.CODEC));
    Supplier<LegacyFeature<RUTreeConfiguration>> ASHEN_TREE = register("ashen_tree", new AshenTreeFeature(RUTreeConfiguration.CODEC));
    Supplier<LegacyFeature<RUTreeConfiguration>> ASPEN_TREE = register("aspen_tree", new AspenTreeFeature(RUTreeConfiguration.CODEC));
    Supplier<LegacyFeature<RUTreeConfiguration>> BAMBOO_TREE = register("bamboo_tree", new BambooTreeFeature(RUTreeConfiguration.CODEC));
    Supplier<LegacyFeature<RUTreeConfiguration>> MEGA_BAOBAB_TREE = register("mega_baobab_tree", new MegaBaobabTreeFeature(RUTreeConfiguration.CODEC));
    Supplier<LegacyFeature<RUTreeConfiguration>> ULTRA_BAOBAB_TREE = register("ultra_baobab_tree", new UltraBaobabTreeFeature(RUTreeConfiguration.CODEC));
    Supplier<LegacyFeature<RUTreeConfiguration>> BLACKWOOD_TREE = register("blackwood_tree", new BlackwoodTreeFeature(RUTreeConfiguration.CODEC));
    Supplier<LegacyFeature<NoneFeatureConfiguration>> COBALT_TREE = register("cobalt_tree", new CobaltShrubFeature(NoneFeatureConfiguration.CODEC));
    Supplier<LegacyFeature<RUTreeConfiguration>> CYPRESS_TREE = register("cypress_tree", new CypressTreeFeature(RUTreeConfiguration.CODEC));
    Supplier<LegacyFeature<RUTreeConfiguration>> DEAD_TREE = register("dead_tree", new DeadTreeFeature(RUTreeConfiguration.CODEC));
    Supplier<LegacyFeature<RUTreeConfiguration>> SMALL_EUCALYPTUS_TREE = register("small_eucalyptus_tree", new SmallEucalyptusTreeFeature(RUTreeConfiguration.CODEC));
    Supplier<LegacyFeature<RUTreeConfiguration>> EUCALYPTUS_TREE = register("eucalyptus_tree", new EucalyptusTreeFeature(RUTreeConfiguration.CODEC));
    Supplier<LegacyFeature<RUTreeConfiguration>> GIANT_CYPRESS_TREE = register("giant_cypress_tree", new GiantCypressTreeFeature(RUTreeConfiguration.CODEC));
    Supplier<LegacyFeature<RUTreeConfiguration>> LARCH_TREE = register("larch_tree", new LarchTreeFeature(RUTreeConfiguration.CODEC));
    Supplier<LegacyFeature<NoneFeatureConfiguration>> LARGE_JOSHUA_TREE = register("large_joshua_tree", new LargeJoshuaTreeFeature(NoneFeatureConfiguration.CODEC));
    Supplier<LegacyFeature<RUTreeConfiguration>> KAPOK_TREE = register("kapok_tree", new KapokTreeFeature(RUTreeConfiguration.CODEC));
    Supplier<LegacyFeature<NoneFeatureConfiguration>> MEDIUM_JOSHUA_TREE = register("medium_joshua_tree", new MediumJoshuaTreeFeature(NoneFeatureConfiguration.CODEC));
    Supplier<LegacyFeature<RUTreeConfiguration>> PALM_TREE = register("palm_tree", new PalmTreeFeature(RUTreeConfiguration.CODEC));
    Supplier<LegacyFeature<RUTreeConfiguration>> LUSH_PINE_TREE = register("lush_pine_tree", new LushPineTreeFeature(RUTreeConfiguration.CODEC));
    Supplier<LegacyFeature<RUTreeConfiguration>> SMALL_JOSHUA_TREE = register("small_joshua_tree", new SmallJoshuaTreeFeature(RUTreeConfiguration.CODEC));
    Supplier<LegacyFeature<RUTreeConfiguration>> SMALL_OAK_TREE = register("small_oak_tree", new SmallOakTreeFeature(RUTreeConfiguration.CODEC));
    Supplier<LegacyFeature<RUTreeConfiguration>> STRIPPED_PINE_TREE = register("stripped_pine_tree", new StrippedPineTreeFeature(RUTreeConfiguration.CODEC));
    Supplier<LegacyFeature<RUTreeConfiguration>> SAGUARO_CACTUS = register("saguaro_cactus", new SaguaroCactusFeature(RUTreeConfiguration.CODEC));
    Supplier<LegacyFeature<RUTreeConfiguration>> SAKURA_TREE = register("sakura_tree", new SakuraTreeFeature(RUTreeConfiguration.CODEC));
    Supplier<LegacyFeature<RUTreeConfiguration>> LARGE_SOCOTRA_TREE = register("large_socotra_tree", new LargeSocotraTreeFeature(RUTreeConfiguration.CODEC));
    Supplier<LegacyFeature<NoneFeatureConfiguration>> SMALL_SOCOTRA_TREE = register("small_socotra_tree", new SmallSocotraTreeFeature(NoneFeatureConfiguration.CODEC));
    Supplier<LegacyFeature<NoneFeatureConfiguration>> BRIM_WILLOW = register("brim_willow", new BrimWillowFeature(NoneFeatureConfiguration.CODEC));
    Supplier<LegacyFeature<NoneFeatureConfiguration>> TALL_BRIM_WILLOW = register("tall_brim_willow", new TallBrimWillowFeature(NoneFeatureConfiguration.CODEC));
    Supplier<LegacyFeature<RUTreeConfiguration>> TREE_SHRUB = register("tree_shrub", new TreeShrubFeature(RUTreeConfiguration.CODEC));
    // Not trees
    Supplier<LegacyFeature<PointedRedstoneConfiguration>> POINTED_REDSTONE = register("pointed_redstone", new PointedRedstoneFeature(PointedRedstoneConfiguration.CODEC));
    Supplier<LegacyFeature<PointedRedstoneClusterConfiguration>> POINTED_REDSTONE_CLUSTER = register("pointed_redstone_cluster", new PointedRedstoneClusterFeature(PointedRedstoneClusterConfiguration.CODEC));
    Supplier<LegacyFeature<NoneFeatureConfiguration>> HANGING_PRISMARITE = register("hanging_prismarite", new HangingPrismariteFeature(NoneFeatureConfiguration.CODEC));
    Supplier<LegacyFeature<ColumnFeatureConfiguration>> BASALT_BLOB = register("basalt_blob", new BasaltBlobFeature(ColumnFeatureConfiguration.CODEC));
    Supplier<LegacyFeature<NoneFeatureConfiguration>> GIANT_LILY = register("giant_lily", new GiantLilyPadFeature(NoneFeatureConfiguration.CODEC));
    Supplier<LegacyFeature<NoneFeatureConfiguration>> ICICLE_UP = register("icicle_up", new FloorIcicleFeature(NoneFeatureConfiguration.CODEC));
    Supplier<LegacyFeature<RUTreeConfiguration>> SPIRE = register("spire", new IceSpireFeature(RUTreeConfiguration.CODEC));
    Supplier<LegacyFeature<NoneFeatureConfiguration>> MARSH = register("marsh", new MarshFeature(NoneFeatureConfiguration.CODEC));
    Supplier<LegacyFeature<NoneFeatureConfiguration>> WATER_EDGE = register("water_edge", new WaterEdgeFeature(NoneFeatureConfiguration.CODEC));
    Supplier<LegacyFeature<NoneFeatureConfiguration>> ROCK_PILLAR = register("rock_pillar", new RockPillarFeature(NoneFeatureConfiguration.CODEC));
    Supplier<LegacyFeature<HyacinthStockConfiguration>> TALL_HYACINTH_STOCK = register("tall_hyacinth_stock", new HyacinthStockFeature(HyacinthStockConfiguration.CODEC));
    Supplier<LegacyFeature<ProbabilityFeatureConfiguration>> HYACINTH_PLANTS = register("hyacinth_plants", new HyacinthPlantsFeature(ProbabilityFeatureConfiguration.CODEC));
    Supplier<LegacyFeature<SeaRockConfiguration>> OCEAN_ROCK = register("ocean_rock", new SeaRockFeature(SeaRockConfiguration.CODEC));
    Supplier<LegacyFeature<NoneFeatureConfiguration>> NETHER_ROCK = register("nether_rock", new NetherRockFeature(NoneFeatureConfiguration.CODEC));
    Supplier<LegacyFeature<NoneFeatureConfiguration>> GLISTERING_IVY = register("glistering_ivy", new GlisteringIvyFeature(NoneFeatureConfiguration.CODEC));
    Supplier<LegacyFeature<NoneFeatureConfiguration>> HANGING_EARLIGHT = register("hanging_earlight", new HangingEarlightFeature(NoneFeatureConfiguration.CODEC));
    Supplier<LegacyFeature<NoneFeatureConfiguration>> OBSIDIAN_SPIRE = register("obsidian_spire", new ObsidianSpireFeature(NoneFeatureConfiguration.CODEC));
    // 0.6+ features
    Supplier<LegacyFeature<RockFeatureConfig>> ROCK = register("rock", new RURockFeature());
    Supplier<LegacyFeature<FallenTreeConfig>> FALLEN_TREE = register("fallen_tree", new RUFallenTreeFeature());
    Supplier<LegacyFeature<CarvedLimitedPoolFeatureConfig>> CARVED_LIMITED_POOL = register("carved_limited_pool", new CarvedLimitedPoolFeature(CarvedLimitedPoolFeatureConfig.CODEC));

    private static <FC> Supplier<LegacyFeature<FC>> register(String name, LegacyFeature<FC> feature) {
        Registrar.register(BuiltInRegistries.FEATURE_TYPE, name, () -> feature.mapCodec());
        return () -> feature;
    }

    static void init() {
    }
}
