/* ============================================================
   utilities.js — shared helpers
   ============================================================ */
window.KD = window.KD || {};

KD.$ = function (sel, ctx) { return (ctx || document).querySelector(sel); };
KD.$$ = function (sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); };

KD.on = function (el, ev, fn, opts) { if (el) el.addEventListener(ev, fn, opts || false); };

KD.clampText = function (str, n) {
  if (!str) return "";
  return str.length > n ? str.slice(0, n - 1).trimEnd() + "…" : str;
};

/* Respect reduced-motion preference */
KD.reducedMotion = function () {
  return window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
};

/* Escape HTML in dynamic strings */
KD.esc = function (s) {
  return String(s == null ? "" : s)
    .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
};

/* Debounce */
KD.debounce = function (fn, ms) {
  var t;
  return function () {
    var args = arguments, self = this;
    clearTimeout(t);
    t = setTimeout(function () { fn.apply(self, args); }, ms || 200);
  };
};
