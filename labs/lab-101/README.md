# Lab 101: Build-a-Game

A guided build-a-game lab, run live over Zoom. Parent and kid build together and finish with a small playable game: a top-down "collect the stars, dodge the hazards" game.

**Engine:** GDevelop (Godot version to follow)
**Length:** about 90 minutes (proposed, to be confirmed after the first session)
**Who:** a parent and a kid, working as a team
**Format:** the host shares their screen and builds each step first; each family then builds the same step on their own machine before moving on.

> This is a lesson outline. Timings are estimates and will be adjusted after the first live run.

## What families leave with

- A small game they built themselves, that runs in GDevelop's preview.
- A first look at how games work under the hood: objects, behaviors, and events (conditions and actions).
- A list of ideas for changing the game on their own afterwards.

We do not promise a finished or polished game. The goal is a working first version that the team understands well enough to change.

## Roles

Work as a team and swap roles at each step:

- **Driver:** holds the mouse and keyboard.
- **Navigator:** reads the step, spots mistakes, and asks "what happens if...?"

Kids are encouraged to drive first.

## Before the lab (setup, about 15 minutes, done at home)

- [ ] Install the GDevelop desktop app, or check that the web editor opens in your browser. A GDevelop account is not needed for this lab.
- [ ] Open GDevelop and create a new empty project to confirm it works.
- [ ] Test Zoom screen sharing, and if possible use a second screen or device so you can watch the host and build at the same time.
- [ ] Get the starter assets: a player, a star, a hazard, and a background. The [Lab 101 starter folder](../../games/gdevelop/lab-101-collect-stars/) has simple placeholder art made for this lab, plus the plan for the scene and its events. Any free sprites work too, including the free packs in GDevelop's built-in asset store.
- [ ] Optional: a notepad for game ideas.

## Lesson outline (build steps)

### 1. Welcome and goal (5 minutes)

- Quick introductions using handles or nicknames only.
- Show the finished game in action so everyone knows the target.
- Agree on roles (driver and navigator) and how to ask for help (raise hand in Zoom or type in chat).

### 2. Tour of the engine (10 minutes)

- Create a new empty project and a scene.
- Find the main areas: the scene editor, the objects panel, the properties panel, and the events sheet.
- Key idea: **objects** are the things in your game, **behaviors** give objects ready-made skills, and **events** are the rules ("when this happens, do that").
- Press the preview button to run the (empty) game. Preview early, preview often.

### 3. Make the player move (15 minutes)

- Add a sprite object for the player and place it in the scene.
- Add the top-down movement behavior to the player.
- Preview and move with the arrow keys.
- Try it: change the player's speed in the behavior settings and preview again. Faster is not always more fun.

### 4. Add something to collect or avoid (20 minutes)

- Add a star object and place several copies around the scene.
- Write the first event: **condition** "player is in collision with star", **action** "delete the star".
- Add a hazard object and place a few copies.
- Write a second event: when the player touches a hazard, something happens (for now, the player goes back to the start position).
- Preview and test both events.
- Talk about it: an event is a sentence with a "when" part and a "do" part. Read your events out loud.

### 5. Score and win or lose (20 minutes)

- Create a scene variable called `Score` that starts at 0.
- Add 1 to `Score` in the star collision event.
- Add a text object that shows the score, and an event that updates the text every frame.
- Add a win rule: when no stars are left (or `Score` reaches the number of stars), show a "You win" message.
- Add a lose rule: change the hazard event so touching a hazard shows "Try again" and restarts the scene.
- Preview, play to the end, and check both rules work.

### 6. Playtest and share (15 minutes)

- Each team plays its own game, then swaps roles and plays again.
- Make one change of your own: more stars, a faster hazard, a new background, or a sound when you collect a star.
- Optional: a few families share their screen to show their change. Sharing is always optional.
- Save the project to your own computer. Your game and your files are yours.

## Wrap-up (5 minutes, at the end of the session)

- Recap the three big ideas: objects, behaviors, events.
- Ask each team: what was the hardest part, and what would you add next?
- Point to the "After the lab" list below.

## After the lab

Ideas for families who want to keep going:

- Make the hazards move (try the same movement behavior, or events that change their position over time).
- Add a timer: collect all stars before the time runs out.
- Add a second level with a new scene.
- Add a start screen with a "Play" button.
- When you are ready for code, look out for the Godot version of this lab.

Questions, fixes and ideas for this lesson are welcome. See [`docs/CONTRIBUTING.md`](../../docs/CONTRIBUTING.md). Contributions are tracked as Hearth points.

## Safety note for hosts

- Use handles or nicknames on screen and in chat. Do not ask for or record kids' names, ages, schools or locations.
- Do not record or share screenshots that show a kid's face or personal details.

## License

This lesson is licensed under [CC-BY 4.0](../../CONTENT-LICENSE.md).
