/* A short silent film over a still picture. It plays only while it is on your screen, and waits for a click if you asked for less motion or less data. */
(function () {
  var fig = document.querySelector("[data-film]"), root = document.documentElement, note = fig.querySelector(".film"), button = note.querySelector("button"), v = document.createElement("video"),
    phone = matchMedia("(max-width:760px)"), wanted = !matchMedia("(prefers-reduced-motion:reduce)").matches && !(navigator.connection || {}).saveData, seen = false;
  if (!window.IntersectionObserver || !v.canPlayType('video/mp4; codecs="avc1.640032"')) return;
  v.muted = v.loop = v.playsInline = true; v.setAttribute("aria-label", note.firstChild.textContent.trim());

  function reel() { return fig.dataset.film + (phone.matches ? "-phone" : "") + (root.dataset.theme === "dark" ? "-night" : "-day") + ".mp4"; }
  function go() {
    button.textContent = wanted ? "Pause" : "Play it";
    var other = v.getAttribute("src") !== reel(); if (other) v.classList.remove("on");      // the light or the width changed: same moment, other film
    if (!wanted || !seen) return v.pause();
    if (other) {
      var t = v.currentTime || 0; v.src = reel();
      if (t) v.addEventListener("loadedmetadata", function () { v.currentTime = t; }, { once: true });
    }
    if (!v.parentNode) fig.querySelector(".view").append(v);
    var p = v.play(); if (p) p.catch(function (e) { if (e.name === "NotAllowedError") { wanted = false; button.textContent = "Play it"; } });
  }
  v.addEventListener("playing", function () { v.classList.add("on"); });
  v.addEventListener("error", function () { v.remove(); note.hidden = true; });      // the still picture is still there
  button.addEventListener("click", function () { wanted = !wanted; seen = true; go(); });
  new IntersectionObserver(function (e) { seen = e[e.length - 1].isIntersecting; go(); }, { threshold: 0.3 }).observe(fig);
  new MutationObserver(go).observe(root, { attributes: true, attributeFilter: ["data-theme"] });
  if (phone.addEventListener) phone.addEventListener("change", go);
  note.hidden = false; go();
})();
