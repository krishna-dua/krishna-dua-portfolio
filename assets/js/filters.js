/* ============================================================
   filters.js — project + skill category filters & live search
   ============================================================ */
(function () {
  "use strict";

  function wireFilters(opts) {
    var chips = document.querySelectorAll(opts.chipSel);
    var items = document.querySelectorAll(opts.itemSel);
    var input = document.querySelector(opts.searchSel);
    var count = document.querySelector(opts.countSel);
    var empty = document.querySelector(opts.emptySel);
    if (!items.length) return;

    var state = { cat: "all", q: "" };

    function apply() {
      var shown = 0;
      var q = state.q.trim().toLowerCase();
      items.forEach(function (item) {
        var cat = (item.getAttribute(opts.catAttr) || "").toLowerCase();
        var hay = (item.getAttribute(opts.searchAttr) || item.textContent || "").toLowerCase();
        var okCat = state.cat === "all" || cat.split(",").indexOf(state.cat) !== -1;
        var okQ = !q || hay.indexOf(q) !== -1;
        var show = okCat && okQ;
        item.style.display = show ? "" : "none";
        if (show) shown++;
      });
      if (count) {
        count.textContent = shown + (shown === 1 ? " result" : " results");
      }
      if (empty) empty.style.display = shown === 0 ? "block" : "none";
      if (opts.gridSel && window.KD) {
        var grid = document.querySelector(opts.gridSel);
        if (grid) grid.classList.add("filtered");
      }
    }

    chips.forEach(function (chip) {
      chip.addEventListener("click", function () {
        chips.forEach(function (c) { c.classList.remove("active"); });
        chip.classList.add("active");
        state.cat = chip.getAttribute("data-filter") || "all";
        apply();
        if (opts.onFilter) opts.onFilter(state.cat);
      });
    });

    if (input) {
      input.addEventListener("input", KD.debounce(function () {
        state.q = input.value;
        apply();
      }, 160));
    }
  }

  document.addEventListener("DOMContentLoaded", function () {
    /* Projects page */
    wireFilters({
      chipSel: ".fchip[data-filter][data-scope='projects']",
      itemSel: ".project-item",
      catAttr: "data-cats",
      searchAttr: "data-search",
      searchSel: "#project-search",
      countSel: "#project-count",
      emptySel: "#projects-empty",
      gridSel: "#projects-grid",
      onFilter: function () {
        var grid = document.getElementById("projects-grid");
        if (grid && grid.getBoundingClientRect().top < 0) {
          grid.scrollIntoView({ behavior: KD.reducedMotion() ? "auto" : "smooth", block: "start" });
        }
      }
    });

    /* Skills page */
    wireFilters({
      chipSel: ".fchip[data-filter][data-scope='skills']",
      itemSel: ".skill-item",
      catAttr: "data-cats",
      searchAttr: "data-search",
      searchSel: "#skill-search",
      countSel: "#skill-count",
      emptySel: "#skills-empty"
    });
  });
})();
