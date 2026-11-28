# Game assets and hosted creation services

[Back to the field guide](README.md) · [Free game assets](#free-game-assets) · [Hosted art and animation](#hosted-creation-services) · [Music for games](#music-for-games)

## Hosted creation services

Choose by the artifact you need to import. The checks below are small trials you can run on your own input. The links document the advertised capabilities.

| Service | What you can make | A useful first check | Official documentation |
|---|---|---|---|
| **PixelLab** | Pixel-character animation frames. Start with a sprite, adjust the estimated joints and drive the pose sequence with a template or per-frame keypoints. | Use a side-view sprite with a wide hat. Play a short attack at native scale. Step through hand contact, the hat brim and the planted foot. | [Skeleton animation](https://www.pixellab.ai/docs/tools/animate-with-skeleton) · [API v2](https://api.pixellab.ai/v2/docs) |
| **Scenario** | Reference-guided still images for a set of related game assets. Image controls depend on the chosen model. | Make three inventory-item variants against the same reference. Compare silhouette and palette when all three occupy adjacent slots at 32 px. | [Capabilities](https://docs.scenario.com/get-started/documentation/key-capabilities-at-a-glance) · [API](https://docs.scenario.com/) |
| **Meshy** | Textured 3D models from a reference image. A separate rigging service accepts compatible humanoid meshes. | Import a textured prop into the engine, turn it around and inspect its hidden side. For a humanoid, import the rigged output and pose the elbows. | [Image to 3D API](https://docs.meshy.ai/en/api/image-to-3d) · [Rigging API](https://docs.meshy.ai/en/api/rigging) |

The PixelLab v2 specification describes a beta skeleton endpoint that accepts one reference pose plus one target skeleton per output frame. Its result omits the input frame. If the game action starts with the original standing pose, put that frame at the start of the sequence when importing it. [PixelLab's API specification](https://api.pixellab.ai/v2/openapi.json)

## Free game assets

| Source | A good first download | What to record for release |
|---|---|---|
| **Kenney** | Tiny Dungeon supplies a consistent set of small tiles and objects for a top-down prototype. | The pack lists CC0. Keep the pack name and source with the imported tiles. [Tiny Dungeon and license](https://kenney.nl/assets/tiny-dungeon) |
| **itch.io · 0x72** | DungeonTileset II gives you a 16×16 pixel set with characters and scenery to test in the same room. | The creator marks this pack CC0. Check individual pages for separate community extensions. [Creator's download and license](https://0x72.itch.io/dungeontileset-ii) |
| **OpenGameArt** | Start with a dungeon tileset, then use the asset page to find its author, downloadable files and credit instructions. | Each submission specifies its licenses. When several are offered as alternatives, record the one you chose and follow its terms. [Example tileset](https://opengameart.org/content/roguelike-caves-dungeons-pack) · [Licensing FAQ](https://opengameart.org/content/faq) |
| **Game-icons.net** | Export an inventory icon as SVG or PNG. Lorc's Broadsword has a clear silhouette at menu size. | This icon uses CC BY 3.0. Credit Lorc, link the license and identify edits if you make any. The individual page identifies the artist. [Broadsword and license](https://game-icons.net/1x1/lorc/broadsword.html) |
| **Poly Haven** | Use an HDRI to light a 3D-to-2D sprite turntable consistently, or pick a texture or model for an environment. | The downloadable assets use CC0. The site describes terms for its other content and for access through its API separately. [Asset library](https://polyhaven.com/all) · [License](https://polyhaven.com/license) · [API terms](https://polyhaven.com/our-api) |
| **Freesound** | Search for a footstep or cloth movement and audition it against the actual animation. | Check the individual sound. CC0 and CC BY offer commercial-use paths with different credit requirements. A CC BY-NC recording needs separate permission for a commercial release. [Sound search](https://freesound.org/search/) · [License and credit guide](https://freesound.org/help/faq/#licenses) |

For a shipped game, keep the asset title, creator, download page, license and version, modifications and credit text next to the imported file. A useful first entry is “Broadsword, Lorc, CC BY 3.0” with links to the icon and license and a note if you recolored it.

## Music for games

### Downloadable tracks and loops

| Source | What to audition | Release notes |
|---|---|---|
| **OpenGameArt · Juhani Junkala** | *5 Chiptunes (Action)* is a pack of five tracks the composer designed to loop. Try one under a combat room. | The author lists CC0 on the asset page and in the pack. We checked the header of the Ending WAV, which specifies 44.1 kHz, stereo, 16-bit PCM and about 44.65 seconds of audio. [Pack, download and license](https://opengameart.org/content/5-chiptunes-action) |
| **Soundimage · Eric Matyas** | The Fantasy 1 page pairs tracks with loop variants. *Game Menu* and *Misty Bog* make good menu and exploration trials. | Follow the composer's credit instructions inside the game. When mixing composers, identify which tracks are his. [Listen and download](https://soundimage.org/fantasywonder/) · [Credits](https://soundimage.org/attribution-info/) · [License](https://soundimage.org/sample-page/) |
| **Incompetech · Kevin MacLeod** | Listen to *Monkeys Spinning Monkeys* as a reference for a playful character theme. | For the free Creative Commons option, select the track in the composer’s license tool and keep the credit it generates. [Listen to the track](https://incompetech.com/music/royalty-free/mp3-royaltyfree/Monkeys%20Spinning%20Monkeys.mp3) · [License and credit builder](https://incompetech.com/music/royalty-free/licenses/) |

### AI music generation

| Tool | Where it fits | What to check | Primary sources |
|---|---|---|---|
| **Suno** | Use the hosted song generator to audition a title theme or an instrumental cue. | Record the plan and date of creation for the take you keep. Suno lists video games among paid-plan uses. Tracks created on the free plan generally retain their noncommercial terms after an upgrade. | [Paid-plan uses](https://help.suno.com/en/articles/9601665) · [Free-plan tracks](https://help.suno.com/en/articles/2425729) · [Terms](https://suno.com/terms) |
| **Eleven Music** | Generate music over an API from a prompt or a section-by-section composition plan. Try an instrumental battle cue with a separate intro and repeatable main section. | Check the music rights table for the game and plan. Offering generated tracks as a downloadable music library requires express written authorization under the music terms. | [Compose API](https://elevenlabs.io/docs/api-reference/music/compose) · [Game and music-library rights](https://elevenlabs.io/music-terms) |
| **MusicGen · AudioCraft** | Run a local text-to-music baseline with the audio project already in this guide. | The official MusicGen small checkpoint is CC BY-NC 4.0. Use that checkpoint for a noncommercial evaluation or obtain suitable permission for commercial use. | [AudioCraft](https://github.com/facebookresearch/audiocraft) · [Official checkpoint and license](https://huggingface.co/facebook/musicgen-small) |

**Engine check.** At 120 BPM in 4/4, an eight-bar section lasts 16 seconds. Set the loop points in the engine, play three repeats, and listen at both joins for a click, a late beat or a cut reverb tail. Then switch from exploration to combat on a bar boundary. Save the cue, loop points, transition setting and the rights record for that exact track.
