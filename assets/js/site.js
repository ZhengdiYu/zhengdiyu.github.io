/* Zhengdi Yu — site interactions. No dependencies. */
(function () {
  "use strict";
  var root = document.documentElement;
  root.classList.remove("no-js");

  /* ---- design style: Voxel (default) <-> Classic ---- */
  var picks = document.querySelectorAll("[data-style-pick]");
  // carry ?style= on internal links when it is in the URL (local file:// previews)
  var keepInLinks = picks.length > 0 || /[?&]style=/.test(location.search);
  var markStyle = function () {
    var cur = root.getAttribute("data-style");
    picks.forEach(function (b) { b.setAttribute("aria-pressed", b.getAttribute("data-style-pick") === cur); });
    var st = document.querySelector(".style-toggle");
    if (st) {
      var label = cur.indexOf("voxel") === 0 ? "Switch to classic style" : "Switch to voxel style";
      st.setAttribute("aria-label", label); st.setAttribute("title", label);
    }
    if (!keepInLinks) return;
    document.querySelectorAll("a[href]").forEach(function (a) {
      var h = a.getAttribute("href");
      if (!/\.html/.test(h) || /^(https?:|mailto:)/.test(h)) return;
      var parts = h.split("#"), base = parts[0].replace(/\?style=[\w-]+/, "");
      a.setAttribute("href", base + "?style=" + cur + (parts[1] ? "#" + parts[1] : ""));
    });
  };
  var applyStyle = function (s) {
    root.setAttribute("data-style", s);
    var vox = document.getElementById("voxel-css");
    if (vox) vox.disabled = s.indexOf("voxel") !== 0;
    var fav = document.getElementById("favicon");
    if (fav) fav.href = fav.href.replace(/favicon(-voxel)?\.svg/, s.indexOf("voxel") === 0 ? "favicon-voxel.svg" : "favicon.svg");
    try {
      localStorage.setItem("style", s);
      if (keepInLinks) history.replaceState(null, "", location.pathname + "?style=" + s + location.hash);
    } catch (e) {}
    markStyle();
  };
  picks.forEach(function (b) {
    b.addEventListener("click", function () { applyStyle(b.getAttribute("data-style-pick")); });
  });
  var styleToggle = document.querySelector(".style-toggle");
  if (styleToggle) {
    styleToggle.addEventListener("click", function () {
      var cur = root.getAttribute("data-style") || "voxel-thin";
      applyStyle(cur.indexOf("voxel") === 0 ? cur.replace("voxel", "classic") : cur.replace("classic", "voxel"));
    });
  }
  markStyle();

  /* ---- theme ---- */
  var toggle = document.querySelector(".theme-toggle");
  if (toggle) {
    toggle.addEventListener("click", function () {
      var next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
      root.setAttribute("data-theme", next);
      try { localStorage.setItem("theme", next); } catch (e) {}
    });
  }

  /* ---- nav: shadow on scroll, mobile menu, active section ---- */
  var nav = document.querySelector(".nav");
  var onScroll = function () { nav && nav.classList.toggle("scrolled", window.scrollY > 8); };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();
  var menuBtn = document.querySelector(".menu-toggle");
  if (menuBtn) {
    menuBtn.addEventListener("click", function () {
      var open = nav.classList.toggle("open");
      menuBtn.setAttribute("aria-expanded", open);
    });
    document.querySelectorAll(".nav-links a").forEach(function (a) {
      a.addEventListener("click", function () { nav.classList.remove("open"); });
    });
  }
  var sectionLinks = document.querySelectorAll('.nav-links a[href^="#"]');
  if (sectionLinks.length && "IntersectionObserver" in window) {
    var map = {};
    sectionLinks.forEach(function (a) { map[a.getAttribute("href").slice(1)] = a; });
    var spy = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting && map[e.target.id]) {
          sectionLinks.forEach(function (a) { a.classList.remove("active"); });
          map[e.target.id].classList.add("active");
        }
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    Object.keys(map).forEach(function (id) { var el = document.getElementById(id); el && spy.observe(el); });
  }

  /* ---- emails (assembled at runtime to deter scrapers) ---- */
  document.querySelectorAll("[data-u][data-d]").forEach(function (el) {
    var addr = el.getAttribute("data-u") + "@" + el.getAttribute("data-d");
    el.setAttribute("href", "mailto:" + addr);
    if (!el.hasAttribute("data-keep")) el.textContent = addr;
  });

  /* ---- abstract / bibtex toggles ---- */
  document.addEventListener("click", function (ev) {
    var btn = ev.target.closest("[data-toggle]");
    if (btn) {
      var target = document.getElementById(btn.getAttribute("data-toggle"));
      var group = btn.closest(".pub");
      var willOpen = !target.classList.contains("open");
      if (group) {
        group.querySelectorAll(".pub-extra.open").forEach(function (x) { x.classList.remove("open"); });
        group.querySelectorAll("[data-toggle]").forEach(function (b) { b.setAttribute("aria-expanded", "false"); });
      }
      if (willOpen) { target.classList.add("open"); btn.setAttribute("aria-expanded", "true"); }
      return;
    }
    var copy = ev.target.closest(".copy-btn");
    if (copy) {
      var text = copy.parentNode.querySelector("pre").textContent;
      var done = function () { copy.textContent = "Copied ✓"; setTimeout(function () { copy.textContent = "Copy"; }, 1600); };
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text).then(done);
      } else {
        var ta = document.createElement("textarea");
        ta.value = text; document.body.appendChild(ta); ta.select();
        try { document.execCommand("copy"); done(); } catch (e) {}
        document.body.removeChild(ta);
      }
    }
    var more = ev.target.closest(".news-more");
    if (more) {
      var list = document.querySelector(".news");
      var expanded = list.classList.toggle("expanded");
      more.querySelector("span").textContent = expanded ? "Show less" : "Show all news";
    }
  });

  /* ---- publication filters ---- */
  var filters = document.querySelectorAll(".filter");
  filters.forEach(function (f) {
    f.addEventListener("click", function () {
      filters.forEach(function (x) { x.classList.remove("active"); x.setAttribute("aria-pressed", "false"); });
      f.classList.add("active"); f.setAttribute("aria-pressed", "true");
      var key = f.getAttribute("data-filter");
      document.querySelectorAll(".pub[data-tags]").forEach(function (p) {
        p.style.display = key === "all" || p.getAttribute("data-tags").indexOf(key) > -1 ? "" : "none";
      });
      document.querySelectorAll(".year-group").forEach(function (g) {
        var any = Array.prototype.some.call(g.querySelectorAll(".pub"), function (p) { return p.style.display !== "none"; });
        g.classList.toggle("empty", !any);
      });
    });
  });

  /* ---- lazy autoplay videos: play only when visible ---- */
  var vids = document.querySelectorAll("video[data-autoplay]");
  if ("IntersectionObserver" in window) {
    var vio = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        var v = e.target;
        if (e.isIntersecting) {
          if (!v.src && v.dataset.src) { v.src = v.dataset.src; }
          var p = v.play(); if (p && p.catch) p.catch(function () {});
        } else { v.pause(); }
      });
    }, { rootMargin: "200px 0px" });
    vids.forEach(function (v) { vio.observe(v); });
  } else {
    vids.forEach(function (v) { if (v.dataset.src) v.src = v.dataset.src; v.play(); });
  }

  /* ---- visitor globe (ClustrMaps) ----
     Local file:// previews can't load the widget, so they get a short note.
     On the live site, give the widget time; if it never renders (e.g. blocked
     by a content blocker), hide the card instead of leaving an empty box. */
  var globe = document.querySelector(".globe");
  if (globe) {
    var local = location.protocol === "file:";
    var globeRendered = function () {
      var inside = Array.prototype.some.call(globe.querySelectorAll("*"), function (el) {
        return !/^(SCRIPT|P)$/.test(el.tagName);
      });
      return inside || !!document.querySelector('iframe[src*="clustrmaps"], img[src*="clustrmaps"], a[href*="clustrmaps"], canvas');
    };
    setTimeout(function () {
      if (globeRendered()) return;
      if (local) { globe.classList.add("empty"); return; }
      var card = globe.closest(".globe-card");
      if (card) card.classList.add("globe-off");
    }, local ? 3000 : 12000);
  }

  /* ---- reveal on scroll ---- */
  var reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window) {
    var rio = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); rio.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -8% 0px" });
    reveals.forEach(function (el) { rio.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("in"); });
  }
})();
