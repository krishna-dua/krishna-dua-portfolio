/* ============================================================
   contact.js — accessible client-side validation + mailto
   fallback (no backend configured by default).
   Messages are composed in the visitor's own email client;
   this website never stores or transmits form data itself.
   ============================================================ */
(function () {
  "use strict";

  document.addEventListener("DOMContentLoaded", function () {
    var form = document.getElementById("contact-form");
    if (!form) return;

    var status = document.getElementById("form-status");
    var btn = document.getElementById("form-submit");
    var EMAIL = "software.developer.krishna@gmail.com";

    function setError(id, on, msg) {
      var field = document.getElementById(id);
      if (!field) return;
      var wrap = field.closest(".field");
      var err = wrap ? wrap.querySelector(".err-msg") : null;
      if (wrap) wrap.classList.toggle("has-error", !!on);
      if (err && msg) err.textContent = msg;
      field.setAttribute("aria-invalid", on ? "true" : "false");
    }

    function validEmail(v) {
      return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);
    }

    function validate() {
      var ok = true;
      var name = document.getElementById("cf-name");
      var email = document.getElementById("cf-email");
      var subject = document.getElementById("cf-subject");
      var message = document.getElementById("cf-message");

      if (!name.value.trim() || name.value.trim().length < 2) {
        setError("cf-name", true, "Please enter your name (min 2 characters)."); ok = false;
      } else setError("cf-name", false);

      if (!validEmail(email.value.trim())) {
        setError("cf-email", true, "Please enter a valid email address."); ok = false;
      } else setError("cf-email", false);

      if (!subject.value.trim()) {
        setError("cf-subject", true, "Please choose a subject."); ok = false;
      } else setError("cf-subject", false);

      if (message.value.trim().length < 10) {
        setError("cf-message", true, "Message should be at least 10 characters."); ok = false;
      } else setError("cf-message", false);

      return ok;
    }

    ["cf-name", "cf-email", "cf-subject", "cf-message"].forEach(function (id) {
      var el = document.getElementById(id);
      if (el) el.addEventListener("blur", validate);
    });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      if (!validate()) {
        if (status) {
          status.className = "form-status show info";
          status.textContent = "Please fix the highlighted fields and try again.";
        }
        return;
      }

      /* Honest mailto fallback — opens the visitor's email client */
      var name = document.getElementById("cf-name").value.trim();
      var email = document.getElementById("cf-email").value.trim();
      var subject = document.getElementById("cf-subject");
      var subjectTxt = subject.options[subject.selectedIndex] ? subject.options[subject.selectedIndex].text : "Enquiry";
      var message = document.getElementById("cf-message").value.trim();

      var body = "Name: " + name + "\n"
        + "Email: " + email + "\n"
        + "Subject: " + subjectTxt + "\n\n"
        + message + "\n\n— Sent from the portfolio contact form (mailto fallback).";

      var href = "mailto:" + EMAIL
        + "?subject=" + encodeURIComponent("[Portfolio] " + subjectTxt + " — " + name)
        + "&body=" + encodeURIComponent(body);

      if (status) {
        status.className = "form-status show ok";
        status.innerHTML = "✓ Your email app is opening with the message <strong>pre-filled and pre-addressed</strong> to Krishna — just press <strong>send</strong> there. "
          + "If nothing opens within a few seconds, <a href='https://www.linkedin.com/in/krishna-dua-807771267/' target='_blank' rel='noopener'>message Krishna on LinkedIn</a> instead. "
          + "This website never stores your message.";
      }

      var win = null;
      try { win = window.open(href, "_blank"); } catch (err) { win = null; }
      if (!win) window.location.href = href;

      form.reset();
      if (btn) btn.textContent = "Compose Email Again";
    });

    /* Copy LinkedIn URL button */
    var copyBtn = document.getElementById("copy-linkedin");
    if (copyBtn) {
      copyBtn.addEventListener("click", function () {
        if (navigator.clipboard) {
          navigator.clipboard.writeText("https://www.linkedin.com/in/krishna-dua-807771267/").then(function () {
            var old = copyBtn.innerHTML;
            copyBtn.innerHTML = '<i class="fa-solid fa-check" aria-hidden="true"></i> Copied';
            setTimeout(function () { copyBtn.innerHTML = old; }, 1800);
          });
        }
      });
    }
  });
})();
