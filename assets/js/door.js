/* The locked post. The password and the page behind the door are on a server, so there is nothing to find in this file or in the
   repository. Good instinct, though. */
(function () {
  var page = document.querySelector(".locked"), ART = JSON.parse(document.getElementById("robot-art").textContent);
  var form = page.querySelector(".key"), field = form.querySelector("input"), line = page.querySelector(".told"), lockup = page.querySelector(".lockup"), inside = page.querySelector(".inside"), still = page.querySelector(".scene");
  var calm = matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- the lock ---------- */
  var LOCK = /^(localhost|127\.0\.0\.1)$/.test(location.hostname) ? "http://localhost:8787" : "https://board.nisargagondi.com", last = 0;
  function reach(how) { return fetch(LOCK, Object.assign({ signal: AbortSignal.timeout(10000) }, how)); }
  async function keepTrying(how) {                        // some networks lose the first connection or two, a VPN for example. So knock again before calling it stuck
    for (var n = 0; ; n++) {
      try { return await reach(how); } catch (e) { if (n === 4 || e.name !== "TypeError") throw e; if (n && busy) told("No answer. Knocking again."); await wait(300 + n * 500); }
    }
  }
  async function ask(word, more) {                        // the server says no, or sends the page behind the door
    var how = { method: "POST", body: JSON.stringify(Object.assign({ password: word }, more)) };
    if (more && Date.now() - last > 60000) await keepTrying({ mode: "no-cors" });     // nobody should be on the wall twice, so sign only once, over a connection that works
    var res = await (more ? reach(how) : keepTrying(how)), said = await res.json(); last = Date.now();
    if (!res.ok) throw said; return said;
  }

  /* ---------- the scene: 160 by 90, with the door on the same sheet, under it ---------- */
  var cv = document.createElement("canvas"), g = cv.getContext("2d"), img = {}, DOOR = { x: 62, y: 21, w: 40, h: 55 }, FLOOR = 82, tick = 0;
  var bot = { x: 43, eyes: "flat" }, swan = "listen", say = { who: "bot", t: "PASSWORD?" }, gap = 0, got = null, busy = false, knocks = 0;
  cv.width = 160; cv.height = 90; cv.className = "art"; cv.setAttribute("role", "img"); cv.setAttribute("aria-label", still.querySelector("img").alt);
  function load(n, src) { var im = new Image(); im.onload = function () { img[n] = im; draw(); }; im.src = src; }
  ["day", "night"].forEach(function (l) { load("door" + l, "/assets/art/door-" + l + ".png"); load("robot" + l, "/assets/art/robot-" + l + ".png"); });
  function light() { return document.documentElement.dataset.theme === "dark" ? "night" : "day"; }
  function put(n, x, y) { var a = ART.at[n]; g.drawImage(img["robot" + light()], a[0], a[1], a[2], a[3], x, y, a[2], a[3]); }
  function wide(t) { var n = -1; for (var c of t) n += ART.font[c][0].length + 1; return n; }
  function type(t, x, y, on) { for (var c of t) { var r = ART.font[c]; for (var j = 0; j < 5; j++) for (var i = 0; i < r[j].length; i++) if (r[j][i] === "1") (on || g).fillRect(x + i, y + j, 1, 1); x += r[0].length + 1; } }
  function letters(t) { return t.normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[‘’]/g, "'").replace(/[“”]/g, '"').toUpperCase().split("").map(function (c) { return ART.font[c] ? c : " "; }).join("").replace(/\s+/g, " ").trim(); }
  function bubble(t) {
    t = letters(t) || "???"; var max = 16, out = [];
    while (t.length > max && out.length < 2) { var at = t.lastIndexOf(" ", max); at = at > 5 ? at : max; out.push(t.slice(0, at).trim()); t = t.slice(at).trim(); }
    return out.concat(t.length > max ? t.slice(0, max - 3) + "..." : t).join("\n");
  }
  function board(t, cx, bottom, ink, paper) {
    var lines = t.split("\n"), w = Math.max.apply(0, lines.map(wide)) + 10, h = lines.length * 8 + 5, x = Math.max(1, Math.min(159 - w, Math.round(cx - w / 2))), y = Math.max(1, bottom - h); bottom = y + h;
    g.fillStyle = ink; g.fillRect(x + 1, y, w - 2, h); g.fillRect(x, y + 1, w, h - 2); [7, 5, 3, 1].forEach(function (n, i) { g.fillRect(cx - (n >> 1), bottom + i, n, 1); });
    g.fillStyle = paper; g.fillRect(x + 1, y + 1, w - 2, h - 2); [5, 3, 1].forEach(function (n, i) { g.fillRect(cx - (n >> 1), bottom - 1 + i, n, 1); });
    g.fillStyle = ink; lines.forEach(function (l, i) { type(l, x + Math.round((w - wide(l)) / 2), y + 4 + i * 8); });
  }
  function draw() {
    var l = light(), s = img["door" + l], x = bot.x, y = FLOOR; if (!s || !img["robot" + l]) return;
    g.clearRect(0, 0, 160, 90); g.drawImage(s, 0, 0, 160, 90, 0, 0, 160, 90);
    if (got && img["room" + l]) g.drawImage(img["room" + l], DOOR.x, DOOR.y);
    if (gap < DOOR.w) g.drawImage(s, 0, 91, DOOR.w - gap, DOOR.h, DOOR.x + gap, DOOR.y, DOOR.w - gap, DOOR.h);
    g.fillStyle = gap ? (l === "day" ? "#4fc3a1" : "#55e0b6") : l === "day" ? "#d8493b" : "#c94435"; g.fillRect(118, 46, 2, 1);
    put("legs0", x, y - 7); put("body", x, y - 24); put("head", x, y - 44); put("eyes-" + bot.eyes, x + 4, y - 35);
    if (got && gap && img["snack" + l]) { g.drawImage(img["snack" + l], x + 17, y - 27); put("arm-hold", x + 6, y - 15); } else put("arm-down", x + 9, y - 20);
    g.drawImage(s, 41, 91, 25, 8, x - 2, y - 43, 25, 8);
    put("swan-" + swan, 117, y - 41);
    if (say) board(say.t, say.who === "bot" ? x + 11 : 117 + ART.crown[swan][0] + 7, say.who === "bot" ? 31 : 38 + ART.crown[swan][1], "#14181b", l === "day" ? "#ffffff" : "#e6ebf7");
  }
  function wait(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }
  function told(t) { line.textContent = t; }

  /* ---------- knocking ---------- */
  var NO = [["NO.", "That’s not it."], ["NOPE.", "That’s not it either."], ["NOT HERE.", "“Not here,” it says, and looks over its shoulder."], ["STILL NO.", "Still not it."], ["GOOD GUESS.\nBAD PASSWORD.", "Not it, but it liked that one."],
    ["ON THE BRIDGE,\nMAYBE.", "“On the bridge, maybe.” It shouldn’t have said that."], ["NO.", "Not it."], ["DO I LOOK LIKE\nI'M JOKING?", "It has exactly one face for this."]];
  async function knock(t) {
    if (busy) return; busy = true;
    var help = /\b(clue|hint|help|password|please)\b/i.test(t), t0 = Date.now(), said, r;
    told(""); say = { who: "swan", t: bubble(t) }; swan = "talk"; bot.eyes = "down"; draw();
    try {
      said = await ask(t); await wait(Math.max(0, 900 - (Date.now() - t0))); swan = "listen";
      if (said.open) return await enter(said, t);
      r = said.robot ? [said.robot, said.text] : help ? NO[2] : NO[knocks++ % NO.length];
    } catch (e) { swan = "listen"; r = e && e.slow ? ["SLOW DOWN.", "That’s a lot of guesses. Try again in a minute."] : ["IT'S STUCK.", "The door is stuck. Check your connection and try again. A VPN can jam it, too."]; }
    bot.eyes = "flat"; say = { who: "bot", t: r[0] }; told(r[1]); draw(); field.select(); busy = false;
  }
  form.addEventListener("submit", function (e) { e.preventDefault(); var t = field.value.trim(); if (!t) { say = { who: "bot", t: "PASSWORD?" }; draw(); return field.focus(); } knock(t); });
  cv.addEventListener("click", function () { if (busy || got) return; say = { who: "bot", t: say && say.t === "I'M ON DUTY." ? "NOT HERE." : "I'M ON DUTY." }; draw(); });

  /* ---------- the way in ---------- */
  async function enter(said, word, quiet) {
    got = said.page; busy = true;
    ["room", "snack"].forEach(function (n) { ["day", "night"].forEach(function (l) { load(n + l, got.art[n][l]); }); });
    try { localStorage.door = word; } catch (e) {}
    if (!quiet) {
      bot.eyes = "sad"; say = { who: "bot", t: "OH." }; draw(); await wait(1100);
      say = null; told("The door is opening."); swan = "win"; bot.eyes = "look";
      for (gap = 1; gap < DOOR.w && !calm; gap += 2) { if (gap > 8 && bot.x > 22) bot.x -= 1; draw(); await wait(45); }
      say = { who: "swan", t: "HONK!" };
    }
    gap = DOOR.w; bot.x = 22; bot.eyes = "happy"; if (quiet) say = null; draw(); if (!quiet) await wait(900);
    page.classList.add("open"); lockup.hidden = true; inside.innerHTML = got.html; inside.hidden = false;
    cv.setAttribute("aria-label", got.alt);
    new Function("root", "tools", got.js)(inside, { ask: function (more) { return ask(word, more); }, wall: said.wall, data: got.data, art: ART, type: type, wide: wide, light: light, img: img });
    if (!quiet) { inside.tabIndex = -1; inside.focus({ preventScroll: true }); }
    swan = "listen"; say = null; draw(); busy = false;
  }

  still.replaceChildren(cv); page.classList.add("on");
  new MutationObserver(draw).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
  if (!calm) setInterval(function () { if (document.hidden || busy) return; tick++; if (tick % 30 === 0) { cv.was = bot.eyes; bot.eyes = "shut"; draw(); } else if (tick % 30 === 1 && cv.was) { bot.eyes = cv.was; cv.was = null; draw(); } }, 140);
  var before = null; try { before = localStorage.door; } catch (e) {}
  if (before) {
    lockup.style.visibility = "hidden";
    ask(before).then(function (said) { if (!said.open) { localStorage.removeItem("door"); throw 0; } return enter(said, before, true); }).catch(function () { busy = false; got = null; gap = 0; bot.x = 43; draw(); }).then(function () { lockup.style.visibility = ""; });
  }
})();
