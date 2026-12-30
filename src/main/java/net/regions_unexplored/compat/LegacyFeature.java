package net.regions_unexplored.compat;

import com.mojang.serialization.Codec;
import com.mojang.serialization.MapCodec;
import net.minecraft.core.BlockPos;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.LevelWriter;
import net.minecraft.world.level.WorldGenLevel;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.chunk.ChunkGenerator;
import net.minecraft.world.level.levelgen.feature.Feature;

/** Bridges the pre-26.3 "feature type + config" shape onto the 26.3 Feature interface. */
public abstract class LegacyFeature<C> {
    private final MapCodec<Configured<C>> mapCodec;

    protected LegacyFeature(Codec<C> configCodec) {
        this.mapCodec = MapCodec.assumeMapUnsafe(configCodec)
            .xmap(config -> new Configured<>(this, config), Configured::config);
    }

    public MapCodec<Configured<C>> mapCodec() {
        return mapCodec;
    }

    public abstract boolean place(FeaturePlaceContext<C> context);

    public void setBlock(LevelWriter level, BlockPos pos, BlockState state) {
        level.setBlock(pos, state, 3);
    }

    protected void markAboveForPostProcessing(WorldGenLevel level, BlockPos pos) {
        BlockPos.MutableBlockPos cursor = pos.mutable();
        for (int i = 0; i < 2; i++) {
            cursor.move(0, 1, 0);
            if (level.getBlockState(cursor).isAir()) return;
            level.getChunk(cursor).markPosForPostProcessing(cursor);
        }
    }

    public record Configured<C>(LegacyFeature<C> type, C config) implements Feature {
        @Override
        public MapCodec<Configured<C>> codec() {
            return type.mapCodec();
        }

        @Override
        public boolean place(WorldGenLevel level, ChunkGenerator generator, RandomSource random, BlockPos origin) {
            return type.place(new FeaturePlaceContext<>(level, generator, random, origin, config));
        }
    }
}
