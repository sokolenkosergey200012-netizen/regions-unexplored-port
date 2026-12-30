package net.regions_unexplored.util;

import net.fabricmc.fabric.api.event.player.UseBlockCallback;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.sounds.SoundEvent;
import net.minecraft.sounds.SoundEvents;
import net.minecraft.sounds.SoundSource;
import net.minecraft.tags.ItemTags;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.item.Items;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.Blocks;
import net.minecraft.world.level.block.FireBlock;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.gameevent.GameEvent;

import java.util.HashMap;
import java.util.Map;

public class BlockCompatUtil {
    private static final Map<Block, Block> STRIPPABLES = new HashMap<>();
    private static final Map<Block, BlockState> FLATTENABLES = new HashMap<>();

    public static void registerStrippableBlock(Block log, Block strippedLog) {
        STRIPPABLES.put(log, strippedLog);
    }

    public static void registerShovelled(Block block, BlockState shovelledBlock) {
        FLATTENABLES.put(block, shovelledBlock);
    }

    /** Axe stripping and shovel flattening for Regions Unexplored blocks. */
    public static void registerToolUse() {
        UseBlockCallback.EVENT.register((player, level, hand, hit) -> {
            if (player.isSpectator()) return InteractionResult.PASS;
            if (hand == InteractionHand.MAIN_HAND && player.getOffhandItem().is(holder -> holder.value() == Items.SHIELD) && !player.isSecondaryUseActive()) {
                return InteractionResult.PASS;
            }
            ItemStack stack = player.getItemInHand(hand);
            BlockPos pos = hit.getBlockPos();
            BlockState state = level.getBlockState(pos);
            if (stack.is(ItemTags.AXES)) {
                Block stripped = STRIPPABLES.get(state.getBlock());
                if (stripped != null) {
                    return use(level, pos, player, hand, stack, stripped.withPropertiesOf(state), SoundEvents.AXE_STRIP.value());
                }
            } else if (stack.is(ItemTags.SHOVELS) && hit.getDirection() != Direction.DOWN && level.getBlockState(pos.above()).isAir()) {
                BlockState path = FLATTENABLES.get(state.getBlock());
                if (path != null) {
                    return use(level, pos, player, hand, stack, path, SoundEvents.SHOVEL_FLATTEN.value());
                }
            }
            return InteractionResult.PASS;
        });
    }

    private static InteractionResult use(Level level, BlockPos pos, Player player, InteractionHand hand, ItemStack stack, BlockState result, SoundEvent sound) {
        level.playSound(player, pos, sound, SoundSource.BLOCKS, 1.0F, 1.0F);
        if (!level.isClientSide()) {
            level.setBlock(pos, result, 11);
            level.gameEvent(GameEvent.BLOCK_CHANGE, pos, GameEvent.Context.of(player, result));
            stack.hurtAndBreak(1, player, hand);
        }
        return InteractionResult.SUCCESS;
    }

    public static void registerFlammableBlock(Block block, int spreadSpeed, int flammability) {
        if (block == null) return;
        FireBlock fireblock = (FireBlock) Blocks.FIRE;
        fireblock.setFlammable(block, spreadSpeed, flammability);
    }
}
