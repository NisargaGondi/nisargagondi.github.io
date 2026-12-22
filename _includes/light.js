/* Day or night, where the sun is over Pittsburgh, and which season it is there. Runs before the first paint. */
(function (root) {
  var dark = matchMedia("(prefers-color-scheme: dark)");
  function sun(now) {
    var rad = Math.PI / 180, lat = 40.44 * rad, lon = -79.99, d = now / 864e5 - 10957.5,
      g = (357.529 + 0.98560028 * d) * rad, l = (280.459 + 0.98564736 * d + 1.915 * Math.sin(g) + 0.02 * Math.sin(2 * g)) * rad,
      e = 23.439 * rad, dec = Math.asin(Math.sin(e) * Math.sin(l)), ra = Math.atan2(Math.cos(e) * Math.sin(l), Math.cos(l)) / rad,
      h = ((280.46061837 + 360.98564736629 * d + lon - ra) % 360 + 540) % 360 - 180;
    return { up: Math.asin(Math.sin(lat) * Math.sin(dec) + Math.cos(lat) * Math.cos(dec) * Math.cos(h * rad)) / rad, morning: h < 0 };
  }
  window.setLight = function () {
    var pick, s = sun(+new Date());
    try { pick = localStorage.theme; } catch (e) {}
    var night = pick ? pick === "dark" : dark.matches;
    root.dataset.theme = night ? "dark" : "light";
    root.dataset.light = night ? (s.up > -9 ? "glow" : "night") : s.up > 9 ? "day" : s.up < -1 ? "dusk" : s.morning ? "dawn" : "gold";
    root.style.setProperty("--sun", s.up < -1 ? 0.8 : Math.max(0, Math.min(1, s.up / 45)).toFixed(3));
    var m = document.querySelector("meta[name=theme-color]");
    if (m) m.content = night ? "#0b1226" : "#ffffff";
    return s;
  };
  setLight();
  var there = new Date(+new Date() - 18e6), date = there.getUTCMonth() * 100 + 100 + there.getUTCDate();
  root.dataset.season = date < 315 || date > 1130 ? "winter" : date < 601 ? "spring" : date < 922 ? "summer" : "fall";
  dark.addEventListener("change", setLight);
})(document.documentElement);
