# Lab 101 starter: Collect the Stars (GDevelop)

Starter folder for [Lab 101: Build-a-Game](../../../labs/lab-101/README.md). It holds the placeholder art and the plan for the game families build in the lab: a top-down "collect the stars, dodge the hazards" game.

> **Project file: coming soon.** The GDevelop project file is not in this folder yet. It will be built and play-tested in the GDevelop 5 editor before it is added. Until then, follow the lesson and build the game from a new empty project, using the art below.

## What is here

```
assets/
  player.png       64 x 64, blue circle with an eye (faces right)
  star.png         64 x 64, yellow star
  hazard.png       64 x 64, red block with an X
  background.png   800 x 600, light green with a faint 64 px grid
tools/
  make_placeholder_art.py   the script that drew the art (Python with Pillow)
README.md          this file
```

All art is plain shapes made for this project. Use it, change it, or swap in your own drawings. To redraw it: `python3 tools/make_placeholder_art.py assets`.

## How to open it in GDevelop

Until the project file arrives:

1. Open GDevelop 5 (desktop app or the web editor).
2. Create a new empty project and save it somewhere on your own computer.
3. Add the images from `assets/` when you create each object (step 3 and 4 of the lesson). In the desktop app you can also copy the `assets/` folder next to your saved project first.

Once the project file is added, you will open it with **Open a project** in GDevelop and pick the project file in this folder.

## The planned scene

One scene, 800 x 600:

| Object | Type | Image | Behavior |
|---|---|---|---|
| `Player` | Sprite | `player.png` | Top-down movement |
| `Star` | Sprite | `star.png` | none (several copies placed around the scene) |
| `Hazard` | Sprite | `hazard.png` | none (a few copies placed around the scene) |
| `Background` | Sprite or tiled sprite | `background.png` | none (bottom layer) |
| `ScoreText` | Text | none | none |
| `MessageText` | Text | none | none (empty until you win or lose) |

Scene variable: `Score`, a number that starts at 0.

## What each event will do

Events are rules: a **condition** (the "when" part) and an **action** (the "do" part). Read each one out loud.

| # | When (condition) | Do (action) | Lesson step |
|---|---|---|---|
| 1 | (no event needed) the player has the top-down movement behavior | Arrow keys move the player | Step 3: Make the player move |
| 2 | `Player` is in collision with `Star` | Delete the `Star` it touched, add 1 to `Score` | Step 4 (delete), Step 5 (score) |
| 3 | `Player` is in collision with `Hazard` | Step 4: put the player back at the start. Step 5: show "Try again" in `MessageText` and restart the scene | Step 4, then Step 5 |
| 4 | Always (every frame) | Set the text of `ScoreText` to "Score: " followed by `Score` | Step 5: Score and win or lose |
| 5 | The number of `Star` objects in the scene is 0 | Show "You win" in `MessageText` | Step 5: Score and win or lose |

A note on event 3: if the scene restarts at the same moment the message appears, nobody sees the message. Two simple fixes to try in the lab: wait a second before restarting, or restart when a key is pressed. Talk about which feels better.

## Ideas to change it afterwards

See "After the lab" in the [lesson](../../../labs/lab-101/README.md#after-the-lab): moving hazards, a timer, a second level, a start screen.

## Contributing

Questions, fixes and ideas are welcome. See [`docs/CONTRIBUTING.md`](../../../docs/CONTRIBUTING.md). Contributions are tracked as Hearth points.

## License

- Art and this README: [CC-BY 4.0](../../../CONTENT-LICENSE.md)
- `tools/make_placeholder_art.py`: [MIT](../../../LICENSE)
