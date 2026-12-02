/* ============================================================
   navigation.js — sticky header, mobile drawer, active states
   ============================================================ */
(function () {
  "use strict";

  var header = document.querySelector(".site-header");
  var toggle = document.querySelector(".nav-toggle");
  var drawer = document.querySelector(".mobile-nav");

  /* Sticky shadow */
  function onScroll() {
    if (!header) return;
    header.classList.toggle("scrolled", window.scrollY > 8);
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* Mobile drawer */
  if (toggle && drawer) {
    toggle.addEventListener("click", function () {
      var open = drawer.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
      toggle.innerHTML = open
        ? '<i class="fa-solid fa-xmark" aria-hidden="true"></i>'
        : '<i class="fa-solid fa-bars" aria-hidden="true"></i>';
    });
    /* Close on link click + Escape */
    drawer.addEventListener("click", function (e) {
      if (e.target.closest("a")) {
        drawer.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
        toggle.innerHTML = '<i class="fa-solid fa-bars" aria-hidden="true"></i>';
      }
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && drawer.classList.contains("open")) {
        drawer.classList.remove("open");
        toggle.setAttribute("aria-expanded", "false");
        toggle.focus();
      }
    });
  }

  /* Active nav highlighting (works from root and from project-details/) */
  var page = (document.body.getAttribute("data-page") || "").toLowerCase();
  var links = document.querySelectorAll("[data-nav]");
  for (var i = 0; i < links.length; i++) {
    var key = links[i].getAttribute("data-nav").toLowerCase();
    if (key && key === page) {
      links[i].classList.add("active");
      links[i].setAttribute("aria-current", "page");
    }
  }

  /* Back-to-top button */
  var top = document.querySelector(".back-top");
  if (top) {
    var showTop = function () { top.classList.toggle("show", window.scrollY > 500); };
    window.addEventListener("scroll", showTop, { passive: true });
    showTop();
    top.addEventListener("click", function () {
      window.scrollTo({ top: 0, behavior: KD.reducedMotion() ? "auto" : "smooth" });
    });
  }

  /* Auto copyright year */
  var yr = document.querySelector("[data-year]");
  if (yr) yr.textContent = String(new Date().getFullYear());
})();
