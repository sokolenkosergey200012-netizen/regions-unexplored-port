# Port of Regions Unexplored 0.7.0-beta4 to Minecraft 26.3 (Fabric)

## Requirements
Fabric Loader 0.19.5+, Fabric API for 26.3, Lithostitched 2.0.6+ for 26.3 (apollib is bundled).

## Verified in GitHub Actions
- The mod compiles.
- A dedicated server boots with it and logs no errors.
- `locate biome` finds 62 of 78 biomes. 14 of the others are in the mod's own `removed` tag;
  `fungal_fen` and `tropical_river` have very narrow climate windows.
- `place feature` succeeds for 365 of 384 features on simple test platforms. The rest mostly need
  special surroundings (logs, ash, water depth, cave ceilings) or are disabled in the config.

## Not verified
- The client: a test client loads all resources, but the virtual display hangs before a world can be
  shown. Models, textures, particles, tints, GUI screens and renderers have not been seen.
- Long play, existing worlds, multiplayer, other mods.

## Behaviour differences from the 26.1 version
- Axe stripping and shovel paths for the mod's blocks use a Fabric use-block event.
- Composting chances and fuel times are set as item components.
- Carvers no longer restore peat/silt grass under carved areas (the vanilla hook is gone).
- Frogs now bounce on giant lily pads like other entities.
- Datagen and NeoForge are not ported.
