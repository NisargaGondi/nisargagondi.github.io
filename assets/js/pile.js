/* The pile of job postings on the OpenRole page: it starts shuffled and sorts itself when you reach it.
   _art/charts.py says where each pixel belongs. The sorted drawing is already in the page, so nothing is lost if this never runs. */
(function () {
  var fig = document.querySelector(".pile"), calm = matchMedia("(prefers-reduced-motion: reduce)");
  if (!fig || !window.IntersectionObserver) return;
  var button = fig.querySelector(".again"), c = document.createElement("canvas"), g = c.getContext("2d"), frame = 0, last = 0, mixed = false, svg, n, cols, rows, toX, toY, atX, atY, wait, kind;
  c.setAttribute("aria-hidden", "true");

  function colours() {
    var css = getComputedStyle(document.documentElement);
    function read(name) { var h = css.getPropertyValue(name).trim(); if (h.length === 4) h = h.replace(/\w/g, "$&$&"); return [1, 3, 5].map(function (i) { return parseInt(h.substr(i, 2), 16); }); }
    var bg = read("--bg"), out = [];
    ["--c0", "--c1", "--c2"].forEach(function (name) {
      var v = read(name);
      [0, 0.2].forEach(function (f) { var m = v.map(function (a, i) { return Math.round(a + (bg[i] - a) * f); }); out.push((255 << 24 | m[2] << 16 | m[1] << 8 | m[0]) >>> 0); });
    });
    return out;
  }
  function measure() {                                        /* the wide drawing or the phone one, whichever is on screen */
    svg = [].find.call(fig.querySelectorAll(".chart"), function (s) { return s.getBoundingClientRect().width; });
    var d = JSON.parse(svg.dataset.pile), i = 0; cols = c.width = d[0]; rows = c.height = d[1];
    n = d[2].reduce(function (a, p) { return a + p[1]; }, 0);
    toX = new Uint16Array(n); toY = new Uint16Array(n); kind = new Uint8Array(n); wait = new Float32Array(n);
    d[2].slice().sort(function (a, b) { return a[0] - b[0]; }).forEach(function (p, o) {        /* the ones worth saving are drawn last, on top */
      for (var j = 0; j < p[1]; j++, i++) {
        if (p[3]) { var k = j + p[4]; toX[i] = k / p[3] | 0; toY[i] = p[2] + k % p[3]; } else { toX[i] = j % cols; toY[i] = p[2] + (j / cols | 0); }
        kind[i] = p[0] * 2 + (1 - ((toX[i] + toY[i]) & 1)); wait[i] = o * 110 + Math.random() * 420;
      }
    });
    shuffle(); svg.after(c); c.style.width = d[3] + "%";
  }
  function shuffle() {
    var all = new Uint32Array(cols * rows), i, j, t; for (i = 0; i < all.length; i++) all[i] = i;
    atX = new Uint16Array(n); atY = new Uint16Array(n);
    for (i = 0; i < n; i++) { j = i + Math.random() * (all.length - i) | 0; t = all[i]; all[i] = all[j]; all[j] = t; atX[i] = all[i] % cols; atY[i] = all[i] / cols | 0; }
  }
  function draw(ms) {                                         /* 0 is shuffled; every pixel is home a little after 2 seconds */
    var im = g.createImageData(cols, rows), px = new Uint32Array(im.data.buffer), k = colours();
    for (var i = 0; i < n; i++) {
      var e = Math.max(0, Math.min(1, (ms - wait[i]) / 850)); e = e * e * (3 - 2 * e);
      px[(atY[i] + (toY[i] - atY[i]) * e + 0.5 | 0) * cols + (atX[i] + (toX[i] - atX[i]) * e + 0.5 | 0)] = k[kind[i]];
    }
    g.putImageData(im, 0, 0);
  }
  var END = 2000;
  function set(m) { mixed = m; button.textContent = m ? "Sort it" : "Shuffle it"; }
  function go(m) {
    cancelAnimationFrame(frame); set(m); fig.classList.add("mixed"); fig.classList.remove("nearly");
    if (calm.matches) { draw(0); if (!m) fig.classList.remove("mixed"); return; }
    var from = performance.now();
    (function step(now) {
      last = Math.max(0, Math.min(END, now - from)); draw(m ? END - last : last); if (!m && last > 1300) fig.classList.add("nearly");
      if (last < END) frame = requestAnimationFrame(step); else if (!m) fig.classList.remove("mixed");
    })(from);
  }

  measure(); button.hidden = false;
  button.addEventListener("click", function () { if (!mixed) shuffle(); go(!mixed); });
  new MutationObserver(function () { if (mixed) draw(0); }).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
  matchMedia("(max-width: 760px)").addEventListener("change", function () { cancelAnimationFrame(frame); measure(); if (mixed) draw(0); else fig.classList.remove("mixed"); });
  if (calm.matches) { set(false); return; }
  set(true); fig.classList.add("mixed"); draw(0);
  new IntersectionObserver(function (seen, me) { if (!seen[0].isIntersecting) return; me.disconnect(); setTimeout(function () { if (mixed) go(false); }, 700); }, { threshold: 0.6 }).observe(svg);
})();
