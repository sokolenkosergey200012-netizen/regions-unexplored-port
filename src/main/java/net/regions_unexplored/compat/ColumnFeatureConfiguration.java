package net.regions_unexplored.compat;

import com.mojang.serialization.Codec;
import com.mojang.serialization.codecs.RecordCodecBuilder;
import net.minecraft.util.valueproviders.IntProvider;
import net.minecraft.util.valueproviders.IntProviders;

public class ColumnFeatureConfiguration implements FeatureConfiguration {
    public static final Codec<ColumnFeatureConfiguration> CODEC = RecordCodecBuilder.create(i -> i.group(
        IntProviders.codec(0, 3).fieldOf("reach").forGetter(ColumnFeatureConfiguration::reach),
        IntProviders.codec(1, 10).fieldOf("height").forGetter(ColumnFeatureConfiguration::height)
    ).apply(i, ColumnFeatureConfiguration::new));
    private final IntProvider reach;
    private final IntProvider height;

    public ColumnFeatureConfiguration(IntProvider reach, IntProvider height) {
        this.reach = reach;
        this.height = height;
    }

    public IntProvider reach() {
        return reach;
    }

    public IntProvider height() {
        return height;
    }
}
