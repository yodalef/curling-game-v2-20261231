# Aurora House — Midnight Curling League

[![make.fun](https://make.fun/badge/best-curling-game-20261228-2125.svg)](https://make.fun/bounty/best-curling-game-20261228-2125)
[![rank](https://make.fun/badge/best-curling-game-20261228-2125/yodalef/curling-game-v2-20261231/rank.svg)](https://make.fun/bounty/best-curling-game-20261228-2125)
[![reward](https://make.fun/badge/best-curling-game-20261228-2125/yodalef/curling-game-v2-20261231/reward.svg)](https://make.fun/bounty/best-curling-game-20261228-2125)

Some curling clubs have fluorescent lights and a vending machine. Aurora House has a frozen sheet under a winter sky, a pine treeline, and ribbons of green and violet light moving overhead while the stones are still deciding where to stop. You skip the teal Aurora rink. Across the sheet, the coral Ember rink is patient, tidy, and quietly ruthless about removing anything you leave sitting pretty in the house.

A match is a four-end bonspiel, six stones per side in every end. That is long enough for a plan to form, fall apart, and be rebuilt with the hammer in the last end — and short enough that every guard and freeze matters. Ember throws with last-stone advantage first, so the opening end already asks a question: do you draw around trouble and try to steal, or play safe and wait for your own hammer?

## How a shot works

Curling is a game of three decisions made before the release and one made while the stone is travelling.

1. **Line.** Move the mouse to place the broom. The dotted preview shows the path the stone intends to take, including its late break, so you can judge whether it will curl around a guard or clip it on the way through.
2. **Weight.** Roll the mouse wheel, or tap the up and down arrows, to set how hard the stone is thrown. The weight gauge changes colour as you move from a soft draw, through firm hit weight, up to a peel that will clear the house and probably leave it too.
3. **Handle.** Press **A** or **D** (Q and E work as well) to choose the turn. An in-turn stone breaks one way, an out-turn the other, and the break grows as the stone slows — exactly when you least want a surprise, and exactly when a well-judged draw sneaks behind a guard.
4. **Sweeping.** Once the stone is away, hold the mouse button, **S**, or Space to sweep. The brush polishes a bright trail into the ice ahead of the stone, friction drops, and the stone carries farther and holds its line longer. Sweeping is the difference between a draw that dies on the hog line side of the rings and one that settles on the button. It is also how a takeout keeps its pace all the way to the target instead of arriving as a polite tap.

Click, or press Space, to deliver. Arrow keys nudge line and weight for players who prefer the keyboard. **M** mutes the soft WebAudio thocks and chimes; **R** restarts the match at any moment.

## Reading the sheet

The whole sheet is visible from above: hack at the left, hog line, tee line, back line, and the house with its blue, white and red rings at the right. The heads-up display never leaves you guessing. The top bar names the end, the running score, and who holds the hammer — the 🔨 is not decoration, because last stone changes what a good shot even is. The right-hand panel calls the shot stone and its distance from the button after every delivery, the shot log remembers what each skip attempted, and the house-zoom inset in the corner magnifies the rings so a freeze that looks like a miss at full-sheet scale can be appreciated properly. Stone pips along the bottom count what each rink has left, and the weight-and-curl gauge keeps your delivery settings in view while you aim.

Stones are granite-grey with a coloured band and a rotating handle, a soft shadow, and a highlight that catches the aurora. The ice is pebbled, the centre lane is polished, and a swept stone leaves a bright brush trail behind it. Collisions kick up a small spray of ice crystals and knock the screen by a breath — enough to feel the hit without losing the line of the next stone.

## The Ember skip

Ember is not a random-number generator wearing a coral jacket. Its skip reads the house before every shot. If your stone is counting and the end is developed, Ember calls a takeout and throws hit weight at it. If Ember already holds shot stone, it puts a guard in front and makes you come around. If your stones are in the rings but not yet shot, it freezes beside them and dares you to move the pile. Otherwise it draws toward the button, a little to one side or the other, choosing the handle that curls the stone in. There is a small human error in every delivery, slightly larger when the match is on the line, so Ember can be beaten by patience: force it to attempt the hard shot often enough and one will slide by.

That behaviour shapes real strategy. A centre guard early is an invitation to be frozen behind. A stone on the button with hammer against you is a target, not a point, until the last rock is thrown. Blanking an end keeps the hammer where it is, which is sometimes worth more than a single point — the scoring follows the club rule that the team that scores gives up last stone, while a blank end changes nothing.

## Scoring

When both rinks have thrown all six stones, the end is measured the honest way. Only the team with the stone closest to the button can score, and it scores one point for every one of its stones that sits closer than the opponent's best. A stone must be in the house to count; stones that roll out the back or off the side are gone. The end-by-end line is kept and shown on the final screen, so a 7–5 win still tells the story of the 0–3 end that nearly sank you.

## Architecture

The game is a single static page, `game/index.html`, with no build step, no network requests, and no dependencies. Everything — sheet, stones, aurora, HUD — is drawn on one 1280×720 canvas that scales to the window. The simulation is a small fixed-step physics loop: each stone carries position, velocity and spin; friction bleeds speed every tick; curl applies a lateral acceleration that strengthens as the stone slows; collisions are equal-mass elastic exchanges with a whisper of energy loss, so a hit stone travels and the shooter stays roughly where the contact happened. Sweeping simply lowers the friction coefficient for the travelling stone while the brush is down, which is why its effect feels like carrying rather than steering.

State is an explicit little machine — title, aim, slide, end scoring, match over — and the AI, scoring and hammer rules are plain functions over the stone list, which keeps the rules auditable: `closest()` finds shot stone, `scoreEnd()` counts only stones inside the opponent's best distance, and `aiPlan()` picks takeout, guard, freeze or draw from the actual position. Sound is generated with WebAudio oscillators, so there are no audio files to load.

`main.ts` at the repository root is the hand-off entry: under Node 22 it copies `game/` and `screenshots/` to the output directory (`/output`, or `MAKEFUN_OUTPUT_DIR` outside the grader) and writes `dossier.json` using the vendored `vendor/makefun-game.ts`, with the scorer's caps declared up front so an oversize entry fails locally with a readable message. The screenshots in `screenshots/` are rendered by `tools/make_screenshots.py`, a PIL script that redraws the game's scenes from the same palette and geometry constants, so the cover images can be regenerated whenever the art direction changes.

## A word on tactics

Draw first, hit second. New players peel everything and end up with an empty house and the hammer against them. Put a stone in the rings, guard it once, and make Ember spend its stones removing yours — every takeout it throws is a stone that cannot count. When you hold hammer in the last end, keep the house clean and save the final draw for the button. And sweep late, not early: the brush matters most when the stone is deciding whether it still believes in your line.

Good curling, and mind the aurora — it is beautiful, and it is absolutely not watching your weight for you.
