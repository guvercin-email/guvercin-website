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
    if ((d && d.mobile) || /android|iphone|ipad|ipod|cros|windows phone/i.test(p + " " + ua) ||
        (/mac/i.test(p) && navigator.maxTouchPoints > 1)) return null;
    var platform = p || ua;
    if (/win32|win64|windows/i.test(platform)) return "windows";
    if (/mac/i.test(platform)) return "macos";
    if (/linux/i.test(platform)) return "linux";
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
      consentText: "may we count this visit with Google Analytics? it only measures page views. the app itself never collects anything.",
      consentLink: "privacy policy",
      consentAccept: "allow",
      consentDecline: "no thanks",
      consentChanged: "your analytics choice was cleared. you will be asked again."
    },
    tr: {
      macos: "macOS için indir",
      windows: "Windows için indir",
      linux: "Linux için indir",
      recommended: "bu bilgisayar için",
      copied: "kopyalandı",
      consentText: "bu ziyareti Google Analytics ile sayabilir miyiz? yalnızca sayfa görüntülemelerini ölçer. uygulamanın kendisi hiçbir şey toplamaz.",
      consentLink: "gizlilik politikası",
      consentAccept: "izin ver",
      consentDecline: "hayır, teşekkürler",
      consentChanged: "analitik tercihin silindi. sana yeniden sorulacak."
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

    var links = panel.querySelectorAll("a[href]");

    var setOpen = function (state) {
      open = state;
      panel.hidden = !state;
      navToggle.setAttribute("aria-expanded", state ? "true" : "false");
      document.body.style.overflow = state ? "hidden" : "";
      if (state) {
        if (links.length) links[0].focus();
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
      if (e.shiftKey && document.activeElement === navToggle) {
        e.preventDefault();
        links[links.length - 1].focus();
      } else if (!e.shiftKey && document.activeElement === links[links.length - 1]) {
        e.preventDefault();
        navToggle.focus();
      }
    });

    panel.addEventListener("click", function (e) {
      if (e.target === panel || e.target.closest("a")) setOpen(false);
    });

    window.addEventListener("resize", function () {
      if (open && window.innerWidth > 900) setOpen(false);
    });
  }

  /* ------------------------------------------------- screenshot stage -- */
  document.querySelectorAll("[data-shot-stage]").forEach(function (stage) {
    var tabs = Array.from(stage.querySelectorAll("[data-shot-tabs] [data-shot-tab]"));
    var panels = stage.querySelectorAll("[data-shot-panel]");
    var captions = stage.querySelectorAll("[data-shot-caption]");
    var current = 0;
    var preloadTimer;

    function load(index, priority) {
      var theme = document.documentElement.dataset.theme === "dark" ? "dark" : "light";
      var image = panels[index].querySelector(".shot--" + theme);
      image.fetchPriority = priority;
      image.loading = "eager";
    }

    function refresh() {
      load(current, "high");
      clearTimeout(preloadTimer);
      // Wait for rapid key presses to settle before fetching a neighbour.
      if (navigator.connection && navigator.connection.saveData) return;
      preloadTimer = setTimeout(function () {
        load((current + 1) % tabs.length, "low");
      }, 250);
    }

    function select(index) {
      current = index;
      refresh();
      tabs.forEach(function (tab, i) {
        var active = i === index;
        tab.setAttribute("aria-selected", String(active));
        tab.tabIndex = active ? 0 : -1;
        panels[i].hidden = captions[i].hidden = !active;
      });
      tabs[index].focus({ preventScroll: true });
      tabs[index].scrollIntoView({ block: "nearest", inline: "nearest" });
    }

    tabs.forEach(function (tab, i) {
      tab.addEventListener("click", function () { select(i); });
      tab.addEventListener("keydown", function (e) {
        var next;
        switch (e.key) {
          case "ArrowRight": next = (i + 1) % tabs.length; break;
          case "ArrowLeft": next = (i + tabs.length - 1) % tabs.length; break;
          case "Home": next = 0; break;
          case "End": next = tabs.length - 1; break;
          default: return;
        }
        e.preventDefault();
        select(next);
      });
    });
    if (toggle) toggle.addEventListener("click", refresh);
    refresh();
  });

  /* Match the chapter crossing the reading line below the sticky header. */
  document.querySelectorAll("[data-feature-index]").forEach(function (index) {
    var links = Array.from(index.querySelectorAll('a[href^="#"]'));
    var chapters = links.map(function (link) { return document.getElementById(link.hash.slice(1)); });
    var current;
    var pending = false;

    function update() {
      pending = false;
      var line = Math.max(96, window.innerHeight * 0.25);
      var next = links[0];
      for (var i = 0; i < chapters.length; i++) {
        if (chapters[i].getBoundingClientRect().top > line) break;
        next = links[i];
      }
      if (current === next) return;
      if (current) current.removeAttribute("aria-current");
      current = next;
      current.setAttribute("aria-current", "true");
    }

    function schedule() {
      if (!pending) window.requestAnimationFrame(update);
      pending = true;
    }
    window.addEventListener("scroll", schedule, { passive: true });
    window.addEventListener("resize", schedule);
    window.addEventListener("load", schedule);
    update();
  });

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
      var label = btn.textContent;
      var timer;
      btn.hidden = false;
      btn.setAttribute("aria-live", "polite");
      function done() {
        clearTimeout(timer);
        btn.textContent = T.copied;
        timer = setTimeout(function () { btn.textContent = label; }, 1600);
      }
      btn.addEventListener("click", function () {
        var pre = btn.parentNode.querySelector("pre");
        function fallback() {
          // Leave the commands selected for manual copy if permission is denied.
          var selection = window.getSelection();
          selection.selectAllChildren(pre);
          try {
            if (document.execCommand("copy")) {
              selection.removeAllRanges();
              done();
            }
          } catch (e) { /* manual copy */ }
        }
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(pre.textContent).then(done, fallback);
        } else {
          fallback();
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
    no.className = "btn btn--ink btn--sm";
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
      window["ga-disable-" + window.GA_MEASUREMENT_ID] = false;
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
      window["ga-disable-" + window.GA_MEASUREMENT_ID] = true;
      ev.currentTarget.textContent = T.consentChanged;
      showConsentBanner();
    });
  }
})();
