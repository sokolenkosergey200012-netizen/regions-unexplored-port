package net.regions_unexplored.worldgen.stateprovider;

import com.mojang.serialization.MapCodec;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Holder;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.LevelAccessor;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.levelgen.feature.stateproviders.BlockStateProvider;
import net.regions_unexplored.registry.RUBlocks;
import net.regions_unexplored.registry.tag.RUBlockTags;

/**
 * Keeps peat and silt soil under tree trunks. The wrapped provider is resolved lazily, because it may be a
 * registry reference that is not bound yet while the tree feature is being decoded.
 */
public record SubstrateStateProvider(Holder<BlockStateProvider> fallback) implements BlockStateProvider {
	public static final MapCodec<SubstrateStateProvider> CODEC = BlockStateProvider.CODEC.fieldOf("fallback")
		.xmap(SubstrateStateProvider::new, SubstrateStateProvider::fallback);

	@Override
	public MapCodec<SubstrateStateProvider> codec() {
		return CODEC;
	}

	@Override
	public BlockState getState(LevelAccessor level, RandomSource random, BlockPos pos) {
		BlockState soil = soil(level, pos);
		return soil != null ? soil : this.fallback.value().getState(level, random, pos);
	}

	@Override
	public BlockState getOptionalState(LevelAccessor level, RandomSource random, BlockPos pos) {
		BlockState soil = soil(level, pos);
		return soil != null ? soil : this.fallback.value().getOptionalState(level, random, pos);
	}

	private static BlockState soil(LevelAccessor level, BlockPos pos) {
		BlockState current = level.getBlockState(pos);
		if (current.is(RUBlockTags.PEAT_SUBSTRATE)) return RUBlocks.PEAT_DIRT.get().defaultBlockState();
		if (current.is(RUBlockTags.SILT_SUBSTRATE)) return RUBlocks.SILT_DIRT.get().defaultBlockState();
		return null;
	}
}
