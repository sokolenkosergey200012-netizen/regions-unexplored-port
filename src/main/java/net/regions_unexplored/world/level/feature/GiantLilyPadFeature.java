package net.regions_unexplored.world.level.feature;

import com.mojang.serialization.Codec;
import net.regions_unexplored.compat.LegacyFeature;
import net.regions_unexplored.compat.FeaturePlaceContext;
import net.regions_unexplored.compat.NoneFeatureConfiguration;
import net.regions_unexplored.block.type.aquatic.GiantLilyPadBlock;

public class GiantLilyPadFeature extends LegacyFeature<NoneFeatureConfiguration> {
    public GiantLilyPadFeature(Codec<NoneFeatureConfiguration> codec) {
        super(codec);
    }

    public boolean place(FeaturePlaceContext<NoneFeatureConfiguration> context) {
        return GiantLilyPadBlock.tryPlace(context.level(), context.origin(), context.random());
    }
}