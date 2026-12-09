#!/usr/bin/env python3
"""Bundles the whole site into ONE self-contained file: dist/hardly-working.html
Games are embedded and routed by hash (#jelly-pool) instead of /jelly-pool/.
Run build.py first (it makes games.js), or just run this: it reads games/ itself."""
import json, pathlib

root = pathlib.Path(__file__).parent
css = (root / "assets" / "site.css").read_text()
# theme tokens that also respond to a data-theme override
dark = css[css.index("@media (prefers-color-scheme:dark){") :].split("\n", 1)[0]
tokens = dark[dark.index("{:root{") + 7 : dark.rindex("}}")]
css += "\n:root[data-theme=\"dark\"]{%s}\n" % tokens
css = css.replace("@media (prefers-color-scheme:dark){:root{", "@media (prefers-color-scheme:dark){:root:not([data-theme=\"light\"]){")

games = []
for meta in sorted((root / "games").glob("*/game.json")):
    d = meta.parent
    if not (d / "index.html").exists():
        continue
    g = json.loads(meta.read_text())
    g["slug"] = d.name
    g["html"] = (d / "index.html").read_text()
    games.append(g)
games.sort(key=lambda g: g.get("added", ""), reverse=True)
data = json.dumps(games).replace("</", "<\\/")

PAGE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Hardly Working</title>
<style>
__CSS__
body.play{display:flex}
body:not(.play) .bar,body:not(.play) iframe#game{display:none}
body.play header.site,body.play main,body.play footer{display:none}
</style>
</head>
<body>
<header class="site">
  <h1>Hardly <span>Working</span></h1>
  <p>A small pile of browser games.</p>
</header>
<main>
  <input class="search" id="q" type="search" placeholder="Search games or tags" aria-label="Search games">
  <div class="grid" id="grid"></div>
  <p class="empty" id="empty" hidden>No games match that.</p>
</main>
<div class="bar">
  <a class="back" href="#">&larr; All games</a>
  <h1 id="title"></h1>
  <button id="fs" type="button">Fullscreen</button>
</div>
<iframe id="game" title="Game" allow="fullscreen; autoplay" sandbox="allow-scripts allow-same-origin allow-modals allow-pointer-lock"></iframe>
<script>
var GAMES = __DATA__;
(function () {
  var grid = document.getElementById('grid'), empty = document.getElementById('empty');
  var q = document.getElementById('q'), frame = document.getElementById('game');
  var title = document.getElementById('title');

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }

  function renderGrid() {
    var term = q.value.trim().toLowerCase();
    grid.textContent = '';
    var shown = GAMES.filter(function (g) {
      return !term || [g.title, g.tagline].concat(g.tags || []).join(' ').toLowerCase().indexOf(term) !== -1;
    });
    shown.forEach(function (g) {
      var a = el('a', 'card');
      a.href = '#' + g.slug;
      a.appendChild(el('div', 'emoji', g.emoji || '\uD83C\uDFAE'));
      a.appendChild(el('h2', null, g.title));
      a.appendChild(el('p', null, g.tagline || ''));
      var tags = el('div', 'tags');
      (g.tags || []).forEach(function (t) { tags.appendChild(el('span', null, t)); });
      a.appendChild(tags);
      grid.appendChild(a);
    });
    empty.hidden = shown.length > 0;
  }

  function route() {
    var slug = decodeURIComponent(location.hash.replace(/^#/, ''));
    var g = GAMES.filter(function (x) { return x.slug === slug; })[0];
    if (!g) {
      document.body.classList.remove('play');
      frame.removeAttribute('srcdoc');
      document.title = 'Hardly Working';
      return;
    }
    document.body.classList.add('play');
    document.title = g.title + ' \u00B7 Hardly Working';
    title.textContent = (g.emoji ? g.emoji + ' ' : '') + g.title;
    frame.srcdoc = g.html;
  }

  q.addEventListener('input', renderGrid);
  document.getElementById('fs').addEventListener('click', function () {
    if (frame.requestFullscreen) frame.requestFullscreen();
  });
  window.addEventListener('hashchange', route);
  renderGrid();
  route();
})();
</script>
</body>
</html>
"""

out = root / "dist"
out.mkdir(exist_ok=True)
(out / "hardly-working.html").write_text(PAGE.replace("__CSS__", css).replace("__DATA__", data))
print(f"dist/hardly-working.html: {len(games)} game(s), {(out / 'hardly-working.html').stat().st_size // 1024} KB")
