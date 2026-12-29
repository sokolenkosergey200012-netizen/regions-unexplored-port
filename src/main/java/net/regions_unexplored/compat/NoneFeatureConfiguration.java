package net.regions_unexplored.compat;

import com.mojang.serialization.Codec;
import com.mojang.serialization.MapCodec;

public final class NoneFeatureConfiguration implements FeatureConfiguration {
    public static final NoneFeatureConfiguration INSTANCE = new NoneFeatureConfiguration();
    public static final NoneFeatureConfiguration NONE = INSTANCE;
    public static final Codec<NoneFeatureConfiguration> CODEC = MapCodec.unitCodec(INSTANCE);
}
