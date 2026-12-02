/* ============================================================
   animations.js — scroll reveals, tilt, progress, tooltips
   ============================================================ */
(function () {
  "use strict";

  var reduced = window.KD && KD.reducedMotion ? KD.reducedMotion() : false;

  /* ---------- Scroll reveal via IntersectionObserver ---------- */
  var revealEls = document.querySelectorAll(".reveal, .reveal-left, .reveal-right, .reveal-scale");
  if (!reduced && "IntersectionObserver" in window && revealEls.length) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.classList.add("revealed");
          io.unobserve(en.target);
        }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -36px 0px" });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add("revealed"); });
  }

  /* ---------- Subtle 3D tilt on cards (.tilt) ---------- */
  var tiltEls = document.querySelectorAll(".tilt");
  if (!reduced && tiltEls.length && window.matchMedia("(hover:hover)").matches) {
    tiltEls.forEach(function (el) {
      var max = 5;
      el.addEventListener("mousemove", function (e) {
        var r = el.getBoundingClientRect();
        var x = (e.clientX - r.left) / r.width - 0.5;
        var y = (e.clientY - r.top) / r.height - 0.5;
        el.style.transform = "rotateY(" + (x * max * 2) + "deg) rotateX(" + (-y * max * 2) + "deg) translateZ(0)";
      });
      el.addEventListener("mouseleave", function () { el.style.transform = ""; });
    });
  }

  /* ---------- Animate .progress-line bars when visible ---------- */
  var bars = document.querySelectorAll(".progress-line span[data-w]");
  if (bars.length && "IntersectionObserver" in window) {
    var io2 = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.style.width = en.target.getAttribute("data-w") + "%";
          io2.unobserve(en.target);
        }
      });
    }, { threshold: 0.4 });
    bars.forEach(function (b) { io2.observe(b); });
  }

  /* ---------- Accordion ---------- */
  document.querySelectorAll(".acc-head").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var item = btn.closest(".acc-item, .faq-item");
      if (!item) return;
      var open = item.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
  });

  /* ---------- Skill tooltips ---------- */
  var tip = document.createElement("div");
  tip.className = "tooltip";
  tip.setAttribute("role", "tooltip");
  document.body.appendChild(tip);
  var showTip = function (e) {
    var el = e.currentTarget;
    var txt = el.getAttribute("data-tip");
    if (!txt) return;
    tip.textContent = txt;
    tip.classList.add("show");
    var r = el.getBoundingClientRect();
    var x = Math.min(Math.max(10, r.left + r.width / 2 - tip.offsetWidth / 2), window.innerWidth - tip.offsetWidth - 10);
    var y = r.top - tip.offsetHeight - 10;
    if (y < 8) y = r.bottom + 10;
    tip.style.left = x + "px";
    tip.style.top = y + "px";
  };
  var hideTip = function () { tip.classList.remove("show"); };
  document.querySelectorAll("[data-tip]").forEach(function (el) {
    el.addEventListener("mouseenter", showTip);
    el.addEventListener("focus", showTip);
    el.addEventListener("mouseleave", hideTip);
    el.addEventListener("blur", hideTip);
  });

  /* ---------- Lazy image fade-in ---------- */
  document.querySelectorAll("img[data-fade]").forEach(function (img) {
    if (img.complete && img.naturalWidth > 0) { img.style.opacity = "1"; return; }
    img.style.opacity = "0";
    img.style.transition = "opacity .5s ease";
    img.addEventListener("load", function () { img.style.opacity = "1"; });
    img.addEventListener("error", function () { img.style.opacity = "1"; });
  });

  /* ---------- Case-study TOC active state ---------- */
  var tocLinks = document.querySelectorAll(".case-toc a[href^='#']");
  if (tocLinks.length && "IntersectionObserver" in window) {
    var secs = [];
    tocLinks.forEach(function (a) {
      var sec = document.getElementById(a.getAttribute("href").slice(1));
      if (sec) secs.push({ a: a, sec: sec });
    });
    if (secs.length) {
      var io3 = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) {
            tocLinks.forEach(function (a) { a.classList.remove("active"); });
            var hit = secs.find(function (s) { return s.sec === en.target; });
            if (hit) hit.a.classList.add("active");
          }
        });
      }, { rootMargin: "-40% 0px -55% 0px" });
      secs.forEach(function (s) { io3.observe(s.sec); });
    }
  }
})();
