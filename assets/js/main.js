/* guvercin.email — the only script on this site.
   Nothing here is required for the page to work; it only improves it. */
(function () {
  "use strict";

  var RELEASES = "https://github.com/guvercin-email/guvercin-desktop/releases/latest";

  /* ------------------------------------------------------------ platform -- */
  function detect() {
    var d = navigator.userAgentData;
    var p = (d && d.platform) || navigator.platform || "";
    var ua = navigator.userAgent || "";
    var s = (p + " " + ua).toLowerCase();
    if (s.indexOf("android") > -1) return null;
    if (s.indexOf("win") > -1) return "windows";
    if (s.indexOf("mac") > -1 || s.indexOf("iphone") > -1 || s.indexOf("ipad") > -1) {
      return "macos";
    }
    if (s.indexOf("linux") > -1 || s.indexOf("x11") > -1) return "linux";
    return null;
  }

  /* The few strings this script writes itself, in the two site languages. */
  var LANG = document.documentElement.lang === "tr" ? "tr" : "en";
  var T = {
    en: {
      macos: "download for macOS",
      windows: "download for Windows",
      linux: "download for Linux",
      recommended: "for this computer",
      copied: "copied",
      consentText: "May we count this visit with Google Analytics? It only measures page views. The app itself never collects anything.",
      consentLink: "privacy policy",
      consentAccept: "allow",
      consentDecline: "no thanks",
      consentChanged: "Your analytics choice was cleared. You will be asked again."
    },
    tr: {
      macos: "macOS için indir",
      windows: "Windows için indir",
      linux: "Linux için indir",
      recommended: "bu bilgisayar için",
      copied: "kopyalandı",
      consentText: "Bu ziyareti Google Analytics ile sayabilir miyiz? Yalnızca sayfa görüntülemelerini ölçer. Uygulamanın kendisi hiçbir şey toplamaz.",
      consentLink: "gizlilik politikası",
      consentAccept: "izin ver",
      consentDecline: "hayır, teşekkürler",
      consentChanged: "Analitik tercihin silindi. Sana yeniden sorulacak."
    }
  }[LANG];

  var os = detect();

  if (os) {
    var buttons = document.querySelectorAll("[data-os-button]");
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].textContent = T[os];
    }
    /* download ledger: mark every row for this OS and fill its note slot */
    var rows = document.querySelectorAll('[data-os-row="' + os + '"]');
    for (var r0 = 0; r0 < rows.length; r0++) {
      rows[r0].classList.add("is-detected");
      var slot = rows[r0].querySelector("[data-os-note]");
      if (slot && r0 === 0) slot.textContent = T.recommended;
    }
  }

  /* --------------------------------------------------------------- theme -- */
  var toggle = document.querySelector(".theme-toggle");
  if (toggle) {
    toggle.addEventListener("click", function () {
      var current = document.documentElement.getAttribute("data-theme");
      var next = current === "dark" ? "light" : "dark";
      document.documentElement.setAttribute("data-theme", next);
      toggle.setAttribute("aria-pressed", next === "dark" ? "true" : "false");
      try {
        localStorage.setItem("guvercin-theme", next);
      } catch (e) {
        /* private mode: the choice simply does not persist */
      }
    });
    toggle.setAttribute(
      "aria-pressed",
      document.documentElement.getAttribute("data-theme") === "dark" ? "true" : "false"
    );
  }

  /* ------------------------------------------------------- mobile menu --- */
  var navToggle = document.querySelector(".nav-toggle");
  var panel = document.getElementById("mobile-menu");
  if (navToggle && panel) {
    var open = false;

    var focusables = function () {
      return panel.querySelectorAll("a[href], button:not([disabled])");
    };

    var setOpen = function (state) {
      open = state;
      panel.hidden = !state;
      navToggle.setAttribute("aria-expanded", state ? "true" : "false");
      document.body.style.overflow = state ? "hidden" : "";
      if (state) {
        var f = focusables();
        if (f.length) f[0].focus();
      } else {
        navToggle.focus();
      }
    };

    navToggle.addEventListener("click", function () {
      setOpen(!open);
    });

    document.addEventListener("keydown", function (e) {
      if (!open) return;
      if (e.key === "Escape") {
        setOpen(false);
        return;
      }
      if (e.key !== "Tab") return;
      var f = focusables();
      if (!f.length) return;
      var first = f[0];
      var last = f[f.length - 1];
      if (e.shiftKey && document.activeElement === first) {
        e.preventDefault();
        last.focus();
      } else if (!e.shiftKey && document.activeElement === last) {
        e.preventDefault();
        first.focus();
      }
    });

    panel.addEventListener("click", function (e) {
      if (e.target === panel) setOpen(false);
    });

    window.addEventListener("resize", function () {
      if (open && window.innerWidth > 900) setOpen(false);
    });
  }

  /* ------------------------------------------------- screenshot stage -- */
  /* [data-shot-stage] holds a role=tablist ([data-shot-tabs]) of
     [data-shot-tab=key] buttons, the matching [data-shot-panel=key] panels and
     [data-shot-caption=key] captions. Arrow keys, Home and End move focus. */
  var stages = document.querySelectorAll("[data-shot-stage]");
  for (var st = 0; st < stages.length; st++) {
    (function (stageEl) {
      var tabs = stageEl.querySelectorAll("[data-shot-tab]");
      var select = function (tab, focus) {
        var key = tab.getAttribute("data-shot-tab");
        for (var t = 0; t < tabs.length; t++) {
          var on = tabs[t] === tab;
          tabs[t].setAttribute("aria-selected", on ? "true" : "false");
          tabs[t].tabIndex = on ? 0 : -1;
        }
        var parts = stageEl.querySelectorAll("[data-shot-panel], [data-shot-caption]");
        for (var p = 0; p < parts.length; p++) {
          var k = parts[p].getAttribute("data-shot-panel") || parts[p].getAttribute("data-shot-caption");
          parts[p].hidden = k !== key;
        }
        if (focus) tab.focus();
        if (tab.scrollIntoView && focus) tab.scrollIntoView({ block: "nearest", inline: "nearest" });
      };
      for (var i2 = 0; i2 < tabs.length; i2++) {
        tabs[i2].addEventListener("click", function (e) { select(e.currentTarget, false); });
        tabs[i2].addEventListener("keydown", function (e) {
          var list = Array.prototype.slice.call(tabs);
          var at = list.indexOf(e.currentTarget);
          var next = null;
          if (e.key === "ArrowRight") next = list[(at + 1) % list.length];
          else if (e.key === "ArrowLeft") next = list[(at - 1 + list.length) % list.length];
          else if (e.key === "Home") next = list[0];
          else if (e.key === "End") next = list[list.length - 1];
          if (next) { e.preventDefault(); select(next, true); }
        });
      }
    })(stages[st]);
  }

  /* --------------------------------------------------- en / tr toggle -- */
  /* Record the choice so the redirect in the page head stops guessing. */
  var langLinks = document.querySelectorAll("[data-lang-link]");
  for (var ll = 0; ll < langLinks.length; ll++) {
    langLinks[ll].addEventListener("click", function (e) {
      try {
        localStorage.setItem("guvercin-lang", e.currentTarget.getAttribute("data-lang-link"));
      } catch (err) { /* private mode */ }
    });
  }

  /* ------------------------------------------------------------- reveal -- */
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var items = document.querySelectorAll(".reveal");
  if (!reduce && "IntersectionObserver" in window && items.length) {
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (entry, n) {
          if (!entry.isIntersecting) return;
          var el = entry.target;
          var delay = (parseInt(el.getAttribute("data-delay"), 10) || n) * 60;
          setTimeout(function () {
            el.classList.add("is-visible");
          }, Math.min(delay, 300));
          io.unobserve(el);
        });
      },
      { rootMargin: "0px 0px -8% 0px", threshold: 0.05 }
    );
    for (var j = 0; j < items.length; j++) io.observe(items[j]);
  } else {
    for (var k = 0; k < items.length; k++) items[k].classList.add("is-visible");
  }

  /* --------------------------------------------------------------- copy -- */
  var copyButtons = document.querySelectorAll(".copy-btn");
  for (var m = 0; m < copyButtons.length; m++) {
    (function (btn) {
      btn.hidden = false;
      btn.addEventListener("click", function () {
        var pre = btn.parentNode.querySelector("pre");
        if (!pre) return;
        var text = pre.textContent;
        var done = function () {
          var was = btn.textContent;
          btn.textContent = T.copied;
          setTimeout(function () {
            btn.textContent = was;
          }, 1600);
        };
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(text).then(done, function () {});
        } else {
          var ta = document.createElement("textarea");
          ta.value = text;
          document.body.appendChild(ta);
          ta.select();
          try {
            document.execCommand("copy");
            done();
          } catch (e) {
            /* nothing to do — the text is selectable by hand */
          }
          document.body.removeChild(ta);
        }
      });
    })(copyButtons[m]);
  }

  /* ------------------------------------------------------------ language -- */
  /* The picker navigates; picking a language also records the choice, so the
     redirect in the page head stops guessing from then on. */
  var langSelect = document.getElementById("lang-select");
  if (langSelect) {
    langSelect.addEventListener("change", function () {
      var opt = langSelect.options[langSelect.selectedIndex];
      if (!opt || !opt.value) return;
      try {
        localStorage.setItem("guvercin-lang", opt.getAttribute("data-lang"));
      } catch (e) {
        /* private mode: the choice holds for this page load only */
      }
      window.location.href = opt.value;
    });
  }

  /* Keep the releases URL honest even if a button loses its href somehow. */
  var dl = document.querySelectorAll("[data-release-link]");
  for (var n2 = 0; n2 < dl.length; n2++) {
    if (!dl[n2].getAttribute("href")) dl[n2].setAttribute("href", RELEASES);
  }
  /* ------------------------------------------------------------- consent -- */
  /* Analytics stays off until the visitor says yes. The choice is kept in
     localStorage; the privacy page has a button that clears it. */
  var CONSENT_KEY = "guvercin-analytics";
  function readConsent() {
    try { return localStorage.getItem(CONSENT_KEY); } catch (e) { return null; }
  }
  function writeConsent(value) {
    try {
      if (value) localStorage.setItem(CONSENT_KEY, value);
      else localStorage.removeItem(CONSENT_KEY);
    } catch (e) { /* private mode: the choice holds for this page load only */ }
  }
  function showConsentBanner() {
    if (document.getElementById("consent")) return;
    var privacy = LANG === "tr" ? "/tr/privacy.html" : "/privacy.html";
    var box = document.createElement("div");
    box.id = "consent";
    box.className = "consent";
    box.setAttribute("role", "region");
    box.setAttribute("aria-label", T.consentLink);
    var p = document.createElement("p");
    p.appendChild(document.createTextNode(T.consentText + " "));
    var a = document.createElement("a");
    a.href = privacy;
    a.textContent = T.consentLink;
    p.appendChild(a);
    var row = document.createElement("div");
    row.className = "consent__actions";
    var no = document.createElement("button");
    no.type = "button";
    no.className = "btn btn--secondary btn--sm";
    no.textContent = T.consentDecline;
    var yes = document.createElement("button");
    yes.type = "button";
    yes.className = "btn btn--primary btn--sm";
    yes.textContent = T.consentAccept;
    no.addEventListener("click", function () {
      writeConsent("denied");
      box.parentNode.removeChild(box);
    });
    yes.addEventListener("click", function () {
      writeConsent("granted");
      box.parentNode.removeChild(box);
      if (window.guvercinLoadAnalytics) window.guvercinLoadAnalytics();
    });
    row.appendChild(no);
    row.appendChild(yes);
    box.appendChild(p);
    box.appendChild(row);
    document.body.appendChild(box);
  }
  if (!readConsent() && window.GA_MEASUREMENT_ID) showConsentBanner();

  var resetButtons = document.querySelectorAll("[data-consent-reset]");
  for (var r = 0; r < resetButtons.length; r++) {
    resetButtons[r].addEventListener("click", function (ev) {
      writeConsent(null);
      ev.currentTarget.textContent = T.consentChanged;
      showConsentBanner();
    });
  }
})();
