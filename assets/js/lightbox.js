/* ============================================================
   lightbox.js — full-screen screenshot viewer
   Click any .shot-frame / .proj-media image → overlay viewer
   with prev/next browsing, keyboard navigation, swipe support.
   ============================================================ */
(function () {
  "use strict";

  var imgs = function () {
    return Array.prototype.slice.call(
      document.querySelectorAll(".shot-frame img, .proj-media img, .case-banner img")
    ).filter(function (i) { return i.currentSrc || i.src; });
  };

  if (!document.querySelector(".shot-frame, .proj-media, .case-banner")) return;

  /* Build overlay once */
  var backdrop = document.createElement("div");
  backdrop.className = "lb-backdrop";
  backdrop.setAttribute("role", "dialog");
  backdrop.setAttribute("aria-modal", "true");
  backdrop.setAttribute("aria-label", "Screenshot viewer");
  backdrop.innerHTML =
    '<button class="lb-close" aria-label="Close viewer"><i class="fa-solid fa-xmark" aria-hidden="true"></i></button>' +
    '<button class="lb-btn lb-prev" aria-label="Previous screenshot"><i class="fa-solid fa-chevron-left" aria-hidden="true"></i></button>' +
    '<div class="lb-stage"><img alt=""><div class="lb-cap"></div><div class="lb-count"></div></div>' +
    '<button class="lb-btn lb-next" aria-label="Next screenshot"><i class="fa-solid fa-chevron-right" aria-hidden="true"></i></button>';
  document.body.appendChild(backdrop);

  var stageImg = backdrop.querySelector(".lb-stage img");
  var stageCap = backdrop.querySelector(".lb-cap");
  var stageCnt = backdrop.querySelector(".lb-count");
  var group = [], idx = 0, lastFocus = null;

  function render() {
    var img = group[idx];
    if (!img) return;
    var fig = img.closest("figure");
    var cap = fig ? fig.querySelector("figcaption") : null;
    stageImg.src = img.currentSrc || img.src;
    stageImg.alt = img.alt || "Screenshot";
    stageCap.textContent = cap ? cap.textContent : (img.alt || "");
    stageCnt.textContent = (idx + 1) + " / " + group.length;
  }

  function open(target) {
    group = imgs();
    idx = Math.max(0, group.indexOf(target));
    lastFocus = document.activeElement;
    backdrop.classList.add("open");
    document.body.style.overflow = "hidden";
    render();
    backdrop.querySelector(".lb-close").focus();
    document.addEventListener("keydown", onKey);
  }

  function close() {
    backdrop.classList.remove("open");
    document.body.style.overflow = "";
    document.removeEventListener("keydown", onKey);
    if (lastFocus) lastFocus.focus();
  }

  function step(d) {
    if (!group.length) return;
    idx = (idx + d + group.length) % group.length;
    render();
  }

  function onKey(e) {
    if (e.key === "Escape") close();
    else if (e.key === "ArrowLeft") step(-1);
    else if (e.key === "ArrowRight") step(1);
  }

  /* Wire clickable images */
  document.addEventListener("click", function (e) {
    var img = e.target.closest(".shot-frame img, .proj-media img, .case-banner img");
    if (img) { e.preventDefault(); open(img); return; }
    if (backdrop.classList.contains("open")) {
      if (e.target.closest(".lb-close")) close();
      else if (e.target.closest(".lb-prev")) step(-1);
      else if (e.target.closest(".lb-next")) step(1);
      else if (e.target === backdrop) close();
    }
  });

  /* Touch swipe */
  var tx = null;
  backdrop.addEventListener("touchstart", function (e) {
    tx = e.touches[0].clientX;
  }, { passive: true });
  backdrop.addEventListener("touchend", function (e) {
    if (tx === null) return;
    var dx = e.changedTouches[0].clientX - tx;
    if (Math.abs(dx) > 48) step(dx > 0 ? -1 : 1);
    tx = null;
  }, { passive: true });

  /* Make focusable */
  document.querySelectorAll(".shot-frame img, .proj-media img, .case-banner img").forEach(function (img) {
    img.setAttribute("tabindex", "0");
    img.setAttribute("role", "button");
    img.setAttribute("aria-label", "Open screenshot in full-screen viewer");
    img.addEventListener("keydown", function (e) {
      if (e.key === "Enter" || e.key === " ") { e.preventDefault(); open(img); }
    });
  });
})();
