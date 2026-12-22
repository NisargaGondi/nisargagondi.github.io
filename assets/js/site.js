/* Day and night, Pittsburgh's clock and seasons, glossary terms on phones, the index beside a long page, charts, and whatever is floating in the river. */
(function () {
  var root = document.documentElement;

  document.querySelector(".lamp").addEventListener("click", function () {
    var to = root.dataset.theme === "dark" ? "light" : "dark", system = matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light";
    try { if (to === system) localStorage.removeItem("theme"); else localStorage.theme = to; } catch (e) {}
    clock();
  });

  var now = document.querySelector(".now");
  function clock() {
    var up = setLight().up, night = root.dataset.theme === "dark";
    if (now) now.textContent = "Pittsburgh at " + new Intl.DateTimeFormat("en-US", { timeZone: "America/New_York", hour: "numeric", minute: "2-digit" }).format(new Date()).toLowerCase().replace(/\u202f/g, " ") +
      (night && up > -1 ? ", with the sun switched off. The" : !night && up < -9 ? ", with the sun up past its bedtime. The" : ". The light follows the real sun and the") + " trees follow the calendar.";
  }
  clock(); setInterval(clock, 30000); matchMedia("(prefers-color-scheme: dark)").addEventListener("change", clock);

  /* the city is in the season Pittsburgh is in, unless somebody can't wait */
  var city = document.querySelector(".city"), skip = document.querySelector(".season"), year = ["winter", "spring", "summer", "fall"];
  if (skip) {
    var label = city.getAttribute("aria-label"), coming = function () { return year[(year.indexOf(root.dataset.season) + 1) % 4]; };
    var turn = function () { skip.textContent = "Skip to " + coming(); city.setAttribute("aria-label", label.replace("Pittsburgh", "Pittsburgh in " + root.dataset.season)); };
    turn(); skip.parentNode.hidden = false;
    skip.addEventListener("click", function () {
      var to = coming(), sheet = new Image();
      sheet.onload = sheet.onerror = function () { root.dataset.season = to; turn(); };
      sheet.src = "/assets/art/city/" + to + "-" + root.dataset.light + ".png";
    });
  }

  /* a phone has no margin: the first tap opens the definition under the paragraph, the second goes to the glossary */
  document.querySelectorAll(".term").forEach(function (t) {
    var note = t.nextElementSibling;
    if (!note || !note.classList.contains("def")) return;
    t.addEventListener("click", function (e) {
      if (getComputedStyle(note).display !== "none") return;
      e.preventDefault(); t.closest("p,li").append(note); note.classList.add("open"); note.scrollIntoView({ block: "nearest" });
    });
  });

  /* the index beside a long page: the blue piece is what is on your screen, and in a post the first row counts the minutes down */
  var rail = document.querySelector(".rail");
  if (rail) {
    var rows = [].slice.call(rail.querySelectorAll("li")), page = document.querySelector(".railed>.prose") || rail.parentNode, here = rail.querySelector("i"), told = rail.querySelector("small"), asked = 0,
      read = told && told.textContent, starts = rows.map(function (r, i) { return i ? document.getElementById(r.firstElementChild.hash.slice(1)) : page; });
    var look = function () {
      asked = 0;
      var y = starts.map(function (h) { return h.getBoundingClientRect().top; }), r = rows.map(function (l) { return l.offsetTop; }), n = rows.length, seen = 0;
      y.push(page.getBoundingClientRect().bottom); r.push(here.parentNode.clientHeight);
      function at(v) { for (var i = 0; i < n - 1 && v >= y[i + 1];) i++; return r[i] + (r[i + 1] - r[i]) * Math.max(0, Math.min(1, (v - y[i]) / (y[i + 1] - y[i]))); }
      here.style.transform = "translateY(" + at(0) + "px)"; here.style.height = at(innerHeight) - at(0) + "px";
      for (var i = 0; i < n && y[i] < innerHeight * 0.4; i++) { seen = i; if (y[i] > -2) break; }      // the first heading you can see, or the last one that went by
      if (scrollY + innerHeight > document.documentElement.scrollHeight - 3) {      // the end: short parts down here never reach the top, so go by what was clicked
        seen = n - 1; starts.forEach(function (h, i) { if (i && "#" + h.id === location.hash && y[i] > -2) seen = i; });
      }
      rows.forEach(function (l, i) { l.classList.toggle("on", i === seen); });
      if (!told) return;
      var left = Math.ceil(told.dataset.mins * Math.min(1, (y[n] - innerHeight) / (y[n] - y[0] - innerHeight)));
      told.textContent = scrollY < 40 ? read : left > 0 ? left + (left > 1 ? " minutes" : " minute") + " left" : "That’s all of it";
    };
    var ask = function () { asked = asked || requestAnimationFrame(look); };
    addEventListener("scroll", ask, { passive: true }); addEventListener("resize", ask); addEventListener("load", ask); addEventListener("hashchange", ask); look();
  }

  var copy = document.querySelector(".copy");
  if (copy && navigator.clipboard) {
    copy.hidden = false;
    copy.addEventListener("click", function () { navigator.clipboard.writeText(document.querySelector("#cite+pre").textContent.trim()).then(function () { copy.textContent = "Copied"; setTimeout(function () { copy.textContent = "Copy it"; }, 2000); }); });
  }

  /* a table that is still too wide for a small phone scrolls sideways, also with the keyboard */
  document.querySelectorAll(".nums").forEach(function (d) {
    d.addEventListener("toggle", function () { var w = d.querySelector(".wide"); if (w.scrollWidth > w.clientWidth) w.tabIndex = 0; else w.removeAttribute("tabindex"); });
  });

  /* charts: a line that follows the pointer (or the arrow keys), and a note on every square */
  document.querySelectorAll(".plot").forEach(function (fig) {
    var tip = document.createElement("div"); tip.className = "tip"; tip.hidden = true; tip.setAttribute("role", "status"); fig.append(tip);
    function hide() { tip.hidden = true; fig.classList.remove("on"); }
    function place(x, y) {
      var box = fig.getBoundingClientRect(); tip.hidden = false;
      tip.style.left = Math.max(0, Math.min(box.width - tip.offsetWidth, x - box.left + (x - box.left > box.width / 2 ? -tip.offsetWidth - 14 : 14))) + "px";
      tip.style.top = Math.max(0, y - box.top - tip.offsetHeight / 2) + "px";
    }
    function row(strong, text, colour) {
      var b = document.createElement("div"), v = document.createElement("strong");
      if (colour) { var k = document.createElement("i"); k.style.background = colour; b.append(k); }
      v.textContent = strong; b.append(v, " " + text); tip.append(b);
    }
    fig.querySelectorAll(".hit").forEach(function (g) {
      function show() { var t = g.dataset.tip.split("|"), r = g.getBoundingClientRect(); tip.textContent = ""; row(t[0], ""); var d = document.createElement("div"); d.textContent = t[1]; tip.append(d); place(r.left + r.width / 2, r.height > 60 ? r.top + r.height / 2 : r.top - 34); }
      g.addEventListener("pointerenter", show); g.addEventListener("focus", show); g.addEventListener("pointerleave", hide); g.addEventListener("blur", hide);
    });
    fig.querySelectorAll(".chart[data-x]").forEach(function (svg) {
      var X = svg.dataset.x.split(",").map(Number), Y = svg.dataset.y.split(",").map(Number), hair = svg.querySelector(".hair"), n = X[3],
        lines = [].map.call(svg.querySelectorAll("polyline"), function (l) {
          return { name: l.dataset.name, colour: getComputedStyle(l), at: l.getAttribute("points").split(" ").map(function (p) { p = p.split(","); return [X[2] + (p[0] - X[0]) / (X[1] - X[0]) * (X[3] - X[2]), Y[2] + (p[1] - Y[0]) / (Y[1] - Y[0]) * (Y[3] - Y[2])]; }) };
        });
      function value(pts, v) {
        if (v < pts[0][0] - 0.5) return null;
        for (var i = 1; i < pts.length; i++) if (pts[i][0] >= v) { var a = pts[i - 1], b = pts[i]; return a[1] + (b[1] - a[1]) * (b[0] === a[0] ? 1 : Math.max(0, (v - a[0]) / (b[0] - a[0]))); }
        return pts[pts.length - 1][1];
      }
      function show(v) {
        n = Math.round(Math.max(X[2], Math.min(X[3], v))); tip.textContent = "";
        var k = svg.getBoundingClientRect(), z = k.width / svg.viewBox.baseVal.width, x = X[0] + (n - X[2]) / (X[3] - X[2]) * (X[1] - X[0]);
        hair.setAttribute("transform", "translate(" + x + ")"); fig.classList.add("on");
        var head = document.createElement("div"); head.textContent = "After " + n + " " + svg.dataset.of; tip.append(head);
        lines.forEach(function (l) { var y = value(l.at, n); if (y !== null) row(svg.dataset.unit ? y.toFixed(1) + svg.dataset.unit : y.toFixed(2), l.name, l.colour.stroke); });
        place(k.left + x * z, k.top + k.height * 0.3);
      }
      svg.addEventListener("pointermove", function (e) { var k = svg.getBoundingClientRect(); show(X[2] + ((e.clientX - k.left) * svg.viewBox.baseVal.width / k.width - X[0]) / (X[1] - X[0]) * (X[3] - X[2])); });
      svg.addEventListener("pointerleave", hide); svg.addEventListener("blur", hide);
      svg.addEventListener("focus", function () { if (svg.matches(":focus-visible")) show(n); });
      svg.addEventListener("keydown", function (e) { var d = { ArrowLeft: -1, ArrowRight: 1 }[e.key]; if (d) { e.preventDefault(); show(n + d * Math.max(1, Math.round((X[3] - X[2]) / 32))); } });
    });
  });

  var river = document.querySelector(".river");
  function boxes(e) {
    var n = e ? e.detail : 0;
    if (!e) try { n = (JSON.parse(localStorage.robot || "{}").log || "").split("1").length - 1; } catch (err) {}
    river.textContent = "";
    for (var i = 0; i < Math.min(6, n); i++) {
      var b = document.createElement("span"); b.className = "sp sp-box";
      b.style.cssText = "left:" + [62, 18, 83, 40, 7, 72][i] + "%;top:" + [21, 27, 24, 30, 24, 33][i] + "px;animation-delay:-" + i * 0.45 + "s"; river.append(b);
    }
  }
  boxes(); document.addEventListener("boxes", boxes);
})();
