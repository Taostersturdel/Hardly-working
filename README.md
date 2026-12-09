# Hardly Working

A static site of small browser games. Each game gets its own URL: `/<game-name>/`.

## Layout

```
index.html          game grid (reads games.js)
games.js            generated list of games (do not edit)
<slug>/index.html   generated wrapper page with the back bar (do not edit)
build.py            regenerates games.js and the wrappers
build_single.py     bundles everything into dist/hardly-working.html (one file, hash routes like #jelly-pool)
assets/site.css     shared site styling
games/<slug>/
  index.html        the game itself (self-contained)
  game.json         title, tagline, emoji, tags, added
```

## Add a game

1. Create `games/<slug>/` (lowercase, hyphens) with the game's `index.html`.
   The slug becomes the URL. Avoid the names `assets` and `games`.
2. Add `games/<slug>/game.json`:
   ```json
   { "title": "My Game", "tagline": "One line pitch.", "emoji": "🎮",
     "tags": ["puzzle"], "added": "2026-12-01" }
   ```
3. Run `python3 build.py`. Newest `added` date shows first.

Remove a game by deleting its `games/<slug>/` folder and running `build.py` again.

## Running it

Serve the folder from any static host, or locally with `python3 -m http.server`
and open http://localhost:8000. The `/<slug>/` URLs need a server, so opening
`index.html` straight from disk won't follow the game links.

## Jelly Pool LAN play

Open Jelly Pool on both devices over HTTPS (or localhost), with both on the
same local network. Choose **LAN game**, then **Host game** on one device and
**Join game** on the other. Exchange the displayed invite and answer codes;
the host pastes the answer code to complete the direct connection. No game
server is needed, but the codes must be shared between players out of band.
