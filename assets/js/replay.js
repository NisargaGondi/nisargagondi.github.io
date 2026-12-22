/* An attack from the paper, one step at a time. Without this file the whole run is simply there to read. */
document.querySelectorAll(".replay").forEach(function (fig) {
  var dial = fig.querySelector("input"), steps = [].slice.call(fig.querySelectorAll("[data-at]")), faces = fig.querySelectorAll(".face"), last = +dial.max, timer;
  function at(n) {
    dial.value = n; dial.setAttribute("aria-valuetext", n + " of " + last);
    steps.forEach(function (s) { s.classList.toggle("later", s.dataset.at > n); });
    faces.forEach(function (f) { f.style.setProperty("--f", f.dataset.faces[n]); });
  }
  function play(n) {
    at(n);
    if (n === last) return;
    var words = Math.max.apply(0, steps.map(function (s) { return +s.dataset.at === n && !s.querySelector(".sheet") ? s.textContent.length : 0; }));
    timer = setTimeout(play, n === 1 ? 2600 : 700 + words * 17, n + 1);
  }
  fig.querySelector(".go").addEventListener("click", function () { clearTimeout(timer); play(0); });
  dial.addEventListener("input", function () { clearTimeout(timer); at(+dial.value); });
  at(last); fig.querySelector(".dial").hidden = false;
});
