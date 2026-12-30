//? if fabric {
package net.regions_unexplored.platform.fabric.block.compat;

import net.fabricmc.fabric.api.item.v1.DefaultItemComponentEvents;
import net.minecraft.core.component.DataComponents;
import net.minecraft.core.registries.Registries;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.component.Compostable;
import net.regions_unexplored.RegionsUnexplored;
import net.regions_unexplored.block.compat.CompostableBlocks;

public class CompostableBlocksFabric {
    public static void setup() {
        DefaultItemComponentEvents.MODIFY.register(context -> CompostableBlocks.COMPOSTABLES.forEach((like, chance) -> {
            if (like.asItem() == Items.AIR) return;
            var provider = RegionsUnexplored.key(Registries.CONTEXT_INT_PROVIDER, "compostable/chance_" + Math.round(chance * 100));
            context.modify(like.asItem(), builder -> builder.set(DataComponents.COMPOSTABLE, new Compostable(provider)));
        }));
    }
}
//? }
