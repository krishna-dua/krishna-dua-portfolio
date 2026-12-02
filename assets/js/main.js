/* ============================================================
   main.js — entry point: boots shared modules
   ============================================================ */
(function () {
  "use strict";

  /* Guard: surface unexpected JS errors in dev only (no console spam in prod) */
  window.addEventListener("error", function () { /* noop — keep console clean */ });

  /* Modules used across pages are self-initialising on DOMContentLoaded:
     - navigation.js  (header, drawer, active link, back-to-top, year)
     - animations.js  (reveals, tilt, accordions, tooltips, TOC)
     - filters.js     (projects + skills filtering/search)
     - projects.js    (case-study related strip)
     - contact.js     (contact form validation + mailto)
     - three-scene.js (homepage 3D hero; auto-fallback) */

  /* Print resume shortcut */
  var printBtn = document.getElementById("print-resume");
  if (printBtn) {
    printBtn.addEventListener("click", function () { window.print(); });
  }

  /* External links: safety + honest icon hint */
  document.addEventListener("DOMContentLoaded", function () {
    document.querySelectorAll("a[target='_blank']").forEach(function (a) {
      if (a.hostname && a.hostname !== window.location.hostname) {
        a.setAttribute("rel", "noopener noreferrer");
      }
    });
  });
})();
