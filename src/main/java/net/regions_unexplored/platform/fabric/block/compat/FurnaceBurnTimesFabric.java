//? if fabric {
package net.regions_unexplored.platform.fabric.block.compat;

import net.fabricmc.fabric.api.item.v1.DefaultItemComponentEvents;
import net.minecraft.core.component.DataComponents;
import net.minecraft.core.registries.Registries;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.Items;
import net.minecraft.world.item.component.CookingFuel;
import net.minecraft.world.level.storage.loot.providers.number.floats.ContextFloatProviders;
import net.regions_unexplored.RegionsUnexplored;

import java.util.List;

import static net.regions_unexplored.block.compat.FurnaceBurnTimes.*;

public class FurnaceBurnTimesFabric {
    public static void setup() {
        DefaultItemComponentEvents.MODIFY.register(context -> {
            add(context, BURN_TIME_100, 100);
            add(context, BURN_TIME_150, 150);
            add(context, BURN_TIME_200, 200);
            add(context, BURN_TIME_300, 300);
        });
    }

    private static void add(DefaultItemComponentEvents.ModifyContext context, List<Item> items, int time) {
        var provider = RegionsUnexplored.key(Registries.CONTEXT_INT_PROVIDER, "cooking/time_" + time);
        for (Item item : items) {
            if (item == Items.AIR) continue;
            context.modify(item, builder -> builder.set(DataComponents.COOKING_FUEL,
                new CookingFuel(provider, ContextFloatProviders.COOKING_DEFAULT_SPEED_MULTIPLIER)));
        }
    }
}
//? }
