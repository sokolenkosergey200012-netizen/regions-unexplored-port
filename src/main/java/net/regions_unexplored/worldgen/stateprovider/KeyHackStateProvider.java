package net.regions_unexplored.worldgen.stateprovider;

import com.mojang.serialization.MapCodec;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.references.BlockIds;
import net.minecraft.references.BlockItemIds;
import net.minecraft.resources.ResourceKey;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.WorldGenLevel;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.levelgen.feature.stateproviders.BlockStateProvider;

public class KeyHackStateProvider implements BlockStateProvider {
	public static final MapCodec<KeyHackStateProvider> CODEC = MapCodec.unit(new KeyHackStateProvider(BlockItemIds.DIRT.block()));
	private final ResourceKey<Block> block;
	
	public KeyHackStateProvider(ResourceKey<Block> block) {
		this.block = block;
	}
	
	@Override
	public MapCodec<KeyHackStateProvider> codec() {
		return CODEC;
	}
	
	@Override
	public BlockState getState(net.minecraft.world.level.LevelAccessor level, RandomSource random, BlockPos pos) {
		return BuiltInRegistries.BLOCK.getValue(this.block).defaultBlockState();
	}
}
