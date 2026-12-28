# Hero scene (variant C)

The animated picture under the homepage headline. Built with
[Stageshow](https://github.com/benjitaylor/skills) by Benji Taylor (MIT, see `STAGESHOW-LICENSE`),
a React kit for faux product UI with a scripted story. The kit is copied in `kit/`.

What it shows: the app's live leaderboard as it looks today (light, robots, a podium for the top
three, rows under it) at its real address, play.leadish.app/board/<code>. Each call card is the next
rep calling an AI customer. A call's score (out of 100) flies to that rep's place; ranks change only
when a total passes someone, and the crown moves only when #1 changes. A hang-up gives nothing here.
When time's up the board shows the final standings, then a fresh challenge starts. The footer's green
ribbon draws in, holds, and draws out behind it, on a loop.

- `Hero.tsx`: the scene, its data (`CALLS`, `TALLIES`) and the script (`play`, `next`, `script`).
- `leadish.css`: its styles, on the app's own colours (`leadish/css/leadish-tokens.css` in the app).
- `tools/robots.mjs`: exports the players' robots to `/assets/robots` from the app's own drawing code
  (DiceBear Bottts, free for commercial use): `node src/hero-stage/tools/robots.mjs /path/to/the/app`.
- `mount.tsx`: mounts the scene into every `[data-ld-stage]` on the page.
- `blobs.ts`, `tools/blob-faces.mjs`: the old faces. Not used any more.

Build and copy into the site:

```sh
cd src/hero-stage
npm install
npm run build
cp dist/ld-stage.js ../../js/ld-stage.js
cp dist/ld-stage.css ../../css/ld-stage.css
```

`src/` is not deployed (`.vercelignore`); only the built files are.
