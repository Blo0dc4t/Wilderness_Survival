# Sound asset sources

The game currently hotlinks these MP3 files from SFXMint. SFXMint marks its files CC0 1.0, allows hotlinking, and requires no attribution. Its sounds are AI-generated/procedurally synthesised and checked by the library publisher; they are not field recordings.

## Integrated sounds

| Game event | Asset | Notes |
|---|---|---|
| Walking on grass | [Moving Bush Leaves Rustling 01](https://sfxmint.com/dl/leaves-rustling-01.mp3) | **Substitution:** a foliage-rustle clip is used as a quiet loop so there is no repeated footfall thud. |
| Walking on dirt | [Walking Dirt Footsteps 09](https://sfxmint.com/dl/dirt-footsteps-09.mp3) | Looped while moving. |
| Walking on wood | [Sneakers Soft Footsteps On Wooden Floor 36](https://sfxmint.com/dl/footsteps-wood-36.mp3) | Looped while moving. |
| Walking on stone | [Single Heel Footsteps on Stone 10](https://sfxmint.com/dl/footsteps-stone-10.mp3) | Played as a quiet individual step. |
| Pickaxe swing / mining | [Dirt Digging Pickaxe 01](https://sfxmint.com/dl/pickaxe-01.mp3) | Used for pickaxe swings. |
| Axe swing | [Hatchet Swish Axe Swing 03](https://sfxmint.com/dl/axe-swing-03.mp3) | Short airy swing. |
| Chopping a tree | [Log Axe Chopping Wood 01](https://sfxmint.com/dl/axe-chopping-wood-01.mp3) | Used when a tree trunk is finally removed. |
| Breaking wood | [Short Crack Wood Snap 09](https://sfxmint.com/dl/wood-snap-09.mp3) | Short wooden crack. |
| Breaking stone | [Breaking Stone Block 01](https://sfxmint.com/dl/stone-block-01.mp3) | Stone break. |
| Placing stone | [Placed Stone Block 03](https://sfxmint.com/dl/stone-block-03.mp3) | Stone placement. |
| Breaking foliage | [Bush Leaves Rustling 04](https://sfxmint.com/dl/leaves-rustling-04.mp3) | Foliage rustle. |
| Sword attack | [Sharp Sword Slash with Metal Ring](https://sfxmint.com/dl/owner-2026-09-22-short-sword-swing.mp3) | Used when a sword is selected. |
| Animal death | [Small Creature Death 08](https://sfxmint.com/dl/creature-death-08.mp3) | **Substitution:** generic small-creature vocal for deer/rabbit. |
| Wolf death | [Wolf Yelp Creature Death 16](https://sfxmint.com/dl/creature-death-16.mp3) | Species-specific wolf yelp. |

## Substitutions / missing exact matches

- **Grass movement:** uses a moving-leaves rustle rather than a dedicated grass-blade-only recording. This is intentional to avoid the footfall thuds the game previously had.
- **Wood placement:** uses a short twig snap as the closest available wooden placement cue; no dedicated wooden-block placement sound was selected.
- **Dirt breaking and placement:** uses a crumbling sand-pile sound as the closest granular-material substitute; no exact dirt-block break/place cue was selected.
- **Deer and rabbit death:** use a generic small-creature death cue. The library has a wolf-specific yelp, which is used for wolves.
- **Hand/no-tool attack:** uses the short hatchet swish as a generic swing substitute.

## Hosting

The MP3s are hotlinked from SFXMint rather than copied into this repository. This keeps the game repository small, but requires an internet connection and the source host to remain available. If the game should be fully self-contained/offline, the files should be downloaded and committed under a local audio assets directory.

Library licence information: https://sfxmint.com/
