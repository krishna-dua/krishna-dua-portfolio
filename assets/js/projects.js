/* ============================================================
   projects.js — case-study "related projects" strip (inline data)
   + featured card micro-interactions
   ============================================================ */
(function () {
  "use strict";

  document.addEventListener("DOMContentLoaded", function () {
    var holder = document.getElementById("related-projects");
    if (!holder || !window.KD_DATA || !window.KD_DATA.related) return;

    var list = window.KD_DATA.related || [];
    var html = "";
    list.forEach(function (p) {
      html += ''
        + '<a class="related-card card hover" href="' + KD.esc(p.href) + '">'
        + '<span class="badge badge-blue">' + KD.esc(p.cat) + '</span>'
        + '<h3>' + KD.esc(p.title) + '</h3>'
        + '<p>' + KD.esc(KD.clampText(p.desc, 110)) + '</p>'
        + '<span class="card-link">View case study <i class="fa-solid fa-arrow-right" aria-hidden="true"></i></span>'
        + '</a>';
    });
    holder.innerHTML = '<div class="grid grid-3">' + html + "</div>";

    /* Gentle hover lift for related cards */
    document.querySelectorAll(".related-card").forEach(function (c) {
      c.style.display = "flex";
      c.style.flexDirection = "column";
      c.style.textDecoration = "none";
      c.style.color = "inherit";
    });
  });
})();
