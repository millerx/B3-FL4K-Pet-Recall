# FL4K Pet Recall

Press **P** in Borderlands 3 to bring your equipped pet back to your side. A living pet keeps its health. A downed pet gets back up with full health. If your pet has died, the mod asks the game to spawn it immediately.

Built for solo play on Windows with Steam. Use on foot. The first version was tested in game by a player. Co-op and individual pet variants have not been systematically tested.

## Install

[Download FL4K Pet Recall v0.1.0](downloads/FL4K-Pet-Recall.zip) using the **Download raw file** button on GitHub.

1. Close the game and extract the ZIP.
2. Run **Install.cmd**. For a custom Steam library, drag your Borderlands 3 folder onto the installer. If needed, the installer downloads [Oak SDK v1.11](https://github.com/bl-sdk/oak-mod-manager/releases/tag/v1.11) and checks its SHA-256 before extracting it.
3. Launch the game, open **MODS** and enable **FL4K Pet Recall**. Change **P** under **Keybinds**.

Already using the [BL3 Python SDK](https://bl-sdk.github.io/oak-mod-db/)? Copy [PetRecall.sdkmod](downloads/PetRecall.sdkmod) into the game’s sdk_mods folder and restart. No separate Python installation is required.

## Troubleshooting

Stand on open ground. The mod tries both sides of the player and ignores repeated presses for 0.7 seconds. Your pet can resume attacking immediately. If the game declines a summon, try again on open ground. Check sdk_mods/PetRecall.log for details.

To uninstall, disable the mod, close the game and remove sdk_mods/PetRecall.sdkmod. The SDK stays available for other mods.

## Source

[PetRecall/__init__.py](PetRecall/__init__.py) contains the mod. To rebuild, ZIP the PetRecall folder with its name intact and rename the archive PetRecall.sdkmod. The archive should contain PetRecall/__init__.py.
