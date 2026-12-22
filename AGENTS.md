# Working on this site

This is Nisarga Gondi's personal site, used for research, writing and job applications. `README.md` explains how to add posts, papers, projects, glossary words and pictures. Read it first.

Pushing to `master` publishes the site. Commit or push only when Nisarga asks.

## Where things are

- `index.html`, `_pages/`, `_layouts/`, `_includes/`: the pages. `_includes/city.css` and `_includes/charts/` are written by `_art`, so change the scripts instead.
- `_plugins/margin.rb`: margin notes, glossary definitions, captions, reading times, and the parts of a page for the index beside it.
- `assets/css/site.css`: all styles. It goes through Liquid.
- `_includes/light.js` runs in the head. It picks the light from the real sun over Pittsburgh, and the season from the date there.
- `assets/js/site.js`: day and night, seasons, chart tooltips, definitions on phones, the index beside a page. `robot.js`: the game on the home page, and sorting the tricks visitors type. `replay.js`: the attack on the SED page. `film.js`: the moving screenshot on the OpenRole page. `pile.js`: the chart there that sorts itself.
- `_pages/locked.html` and `assets/js/door.js`: the post with a door in front of it. The password and the page behind the door are on a server, and neither is in this repository. Don't write down how to get in, here or in a commit message.
- `_includes/count.html`: visit counts. It is only added to the published site, and only when `goatcounter` in `_config.yml` has a code.
- `_drafts/` is ignored by Git because this repository is public. Never commit it.

## Check a change

```bash
bundle exec jekyll build
```

Then look at the page at 1440 and 390 pixels wide, in day and night, and once with reduced motion. Everything should still make sense without JavaScript and on paper.

## Design decisions to keep

- White page, serif text, notes in the right margin. No cards, shadows, gradients, badges or big blue areas.
- Pixel art is original and is only ever scaled by whole numbers. The files are saved exactly the way they should be, so don't optimize or resave them. Photos of real things stay photos.
- The only picture of Nisarga is the pixel one from behind on the home page, `assets/art/me-day.png` and `me-night.png`. He doesn't want real photos of himself or his face on a public site, so never add either, and never commit the photo it was made from.
- Screenshots with people in them use made-up names. The OpenRole ones are the real app, running on invented data.
- Highlighter blue marks words that have a margin note. Don't use it for decoration.
- No other site's scripts, fonts or pictures, apart from the visit counter. It is loaded with an integrity hash, so change the version and the hash together.
- What a visitor types to the robot on the home page stays in their browser. Guesses at the locked post go to its server, which doesn't keep them, and the page says so.

## Words

- Nisarga's voice: plain, specific, a joke where it fits. Keep his opinions as he wrote them.
- Every number needs a source: a paper, a repository or a résumé. Label anything simulated.
- Credit teammates by name.
