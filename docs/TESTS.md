# Test report

22 December 2026, on the build in this repository.

All tests ran in headless Chromium on a Linux machine **without a graphics card**, using software rendering. A script (`tools/play.mjs`) played the real game with keyboard, mouse and multi-touch events, advanced it in fixed steps and saved screenshots, which were then looked at. In some runs it placed the hero, dealt damage or moved a timer directly to reach a situation faster; the table says where.

**Nobody has played this build on a real phone or on a computer with a graphics card yet, so the frame rate is unknown.**

## What was run

| Area | Checked | Result |
| --- | --- | --- |
| All stages | Load, play and skip each of the 12 New Year save points and the Original edition | 13 of 13 with no script errors or missing files |
| Opening NY01-NY03 | Watched to the end and skipped | Pass |
| Highway | 45 km to Pernik, crashes, grip on ice and slush, five camera views | Pass (distance shortened by placing the car) |
| Convoy | Pull over, flee and escape, flee and get caught | Pass |
| Road rage | Win, loss with the 8 s wait, ambulance | Pass (final blows dealt by the script) |
| Pernik NY04-NY06 | Arrival, dinner, argument, Audi door | Pass |
| Kitchen hazard | Warning, 15 s to full exposure, recovery outside, Margarita's immunity | Pass, 15.0 s measured |
| Family war | Powers, hero swap, Dida's entrance watched and skipped at 12 s and 24 s, second call, crew, 20-minute end | Pass (clock moved forward by the script) |
| Moskvich music | Supplied clip starts with the first driving shot, drops about 8 dB under speech, fades as the car stops; also skip, pause, missing file, instrumental option, own file kept after a reload | Pass (signal measured, not judged by ear) |
| Car doors | Every hinged door of every vehicle, plus the scenes where people get in and out | Pass, all open outwards |
| Eating | Spoon grip and path from bowl to mouth for the dinner scene, residents, the terrace and the player's own hero | Pass |
| Family battle | 45 s unattended runs with position logging: overlaps, sudden jumps, reach of blows; separate runs for fighters stuck or standing on fences | Pass: no overlaps, no jumps, nobody stuck; 30 blows ended 0-0.23 m from the target. Feet still slip slightly in fast steps |
| Road fight | Getting out, talk, fight with free and locked camera, win and loss, ambulance, drive on; desktop and phone layout | Pass |
| Late shader builds | Shader programs first built at the moment something is drawn, 30 s of play per stage on Balanced | Highway 0, family war 1, siege 2; the rest are prepared before they are needed |
| Milena's house | Radio, pot, cars, bed, conversations, hero swap | Pass |
| Outhouse siege | Levels 1-3, boss, win, loss, replay from home, quitting | Pass (score raised by the script to finish levels) |
| Capture and cleanup | Escape, then all 8 stains cleaned with the E key, return home | Pass |
| Original edition | Five chores, bottles to the bin, TV, Audi, party, 2 v 2, 1 v 3 lost, retried and won, starting over | Pass (final blows dealt by the script) |
| Saves | Reload at every save point; damaged, partial and newer-version saves; the two editions kept apart | Pass |
| Touch | Multi-touch in every mode; right- and left-handed layouts at 844x390, 390x844, 667x375 and 1180x820 with notch margins | Pass, no overlapping controls |
| Graphics loss | Browser drops the WebGL context | Message shown, reload returns to the title |

## Cost per scene

Measured at 1280x720 after skipping the opening scene of each stage. Triangles include the shadow pass. "Download" is everything fetched when starting directly at that stage.

| Preset | Scene | Draw calls | Triangles (million) | Download (MB) |
| --- | --- | --- | --- | --- |
| Performance | Title / highway | 248 / 238 | 1.19 / 0.85 | 42 / 34 |
| Performance | Family war / siege | 545 / 342 | 1.71 / 1.55 | 64 / 65 |
| Balanced | Title / highway | 282 / 274 | 1.26 / 0.88 | 42 / 34 |
| Balanced | Family war / siege | 601 / 397 | 1.86 / 1.67 | 64 / 65 |
| High | Title / highway | 347 / 339 | 2.15 / 1.47 | 52 / 41 |
| High | Family war / siege | 734 / 506 | 3.73 / 3.19 | 83 / 85 |
| Ultra | Title / highway | 360 / 338 | 2.21 / 1.47 | 81 / 70 |
| Ultra | Family war / siege | 761 / 540 | 3.97 / 3.34 | 113 / 114 |
| Cinematic | Title / highway | 370 / 338 | 2.23 / 1.47 | 81 / 70 |
| Cinematic | Family war / siege | 775 / 545 | 4.01 / 3.37 | 113 / 114 |

The two Family war rows for Performance and Balanced were measured again after the latest fixes; the other rows are from the first release. Game logic without drawing takes 0.5-1.7 ms per frame on average on the test machine.

Phones start on Performance or Balanced. If the frame rate drops, the game lowers its internal resolution by itself.

## Not tested

- Real phones and tablets, real graphics cards, heat and battery use
- Firefox and Safari
- Tilt steering, vibration and a physical gamepad
- How natural the Bulgarian speech sounds to a native listener
- One uninterrupted playthrough by a person from the title to the end

## Known limitations

- The Original button opens a new, smaller summer game on the same street. The earlier game's campaign is not included, because its source was not part of this project.
- The look is detailed and physically lit, but it is still a real-time game: faces and hair read as game characters, not photographs.
- Faces are fictional. Clothes, hair, colours, props, cars and houses follow the reference photos.
- Open interior doors do not stop the follow camera, so in narrow rooms it can look through a door leaf.
- Siege points are damage multiplied by 100, 250 or 500 depending on the level, so that the required totals can be reached in ten minutes.
