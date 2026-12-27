"use strict";
(function () {
  var reduced = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* mobile nav */
  var btn = document.getElementById("menu-btn");
  var links = document.getElementById("nav-links");
  if (btn && links) {
    btn.addEventListener("click", function () {
      var open = links.classList.toggle("open");
      btn.setAttribute("aria-expanded", open ? "true" : "false");
    });
    links.addEventListener("click", function (e) {
      if (e.target.closest("a")) { links.classList.remove("open"); btn.setAttribute("aria-expanded", "false"); }
    });
  }

  /* nav shadow */
  var nav = document.querySelector(".nav");
  if (nav) {
    var onScroll = function () { nav.classList.toggle("scrolled", window.scrollY > 24); };
    window.addEventListener("scroll", onScroll, { passive: true }); onScroll();
  }

  /* scroll reveal + stagger */
  var rv = Array.prototype.slice.call(document.querySelectorAll(".rv"));
  rv.forEach(function (el, i) { el.style.setProperty("--d", ((i % 3) * 0.12) + "s"); });
  if (reduced || !("IntersectionObserver" in window)) {
    rv.forEach(function (el) { el.classList.add("in"); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
    rv.forEach(function (el) { io.observe(el); });
  }

  /* count-up stats */
  function countUp(el) {
    var target = parseFloat(el.getAttribute("data-count"));
    if (isNaN(target)) return;
    var pre = el.getAttribute("data-pre") || "", suf = el.getAttribute("data-suf") || "";
    if (reduced) { el.textContent = pre + target + suf; return; }
    var start = null, dur = 1500;
    function step(ts) {
      if (!start) start = ts;
      var p = Math.min((ts - start) / dur, 1);
      var eased = 1 - Math.pow(1 - p, 3);
      el.textContent = pre + Math.round(target * eased) + suf;
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  var counters = document.querySelectorAll("[data-count]");
  if ("IntersectionObserver" in window && !reduced) {
    var cio = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { countUp(en.target); cio.unobserve(en.target); }
      });
    }, { threshold: 0.5 });
    counters.forEach(function (el) { cio.observe(el); });
  } else { counters.forEach(countUp); }

  /* typing rotator */
  var typed = document.querySelector(".typed span");
  if (typed && !reduced) {
    var lines = [
      "automate --everything --pray-never",
      "kubectl get pods -n production",
      "terraform plan  # 0 to destroy. phew.",
      "deploy --safe --observable --friday=false",
      "building BreezeStay, one pilot home at a time"
    ];
    var li = 0, ci = lines[0].length, deleting = true;
    typed.textContent = lines[0];
    (function tick() {
      var word = lines[li];
      if (deleting) {
        ci--;
        if (ci <= 0) { deleting = false; li = (li + 1) % lines.length; ci = 0; }
      } else {
        ci++;
        if (ci >= lines[li].length) { deleting = true; typed.textContent = lines[li]; setTimeout(tick, 2100); return; }
      }
      typed.textContent = lines[li].slice(0, Math.max(ci, 0));
      setTimeout(tick, deleting ? 34 : 62);
    })();
  }

  /* card tilt + shine (fine pointers only) */
  if (!reduced && window.matchMedia("(pointer: fine)").matches) {
    document.querySelectorAll(".card, .stat").forEach(function (card) {
      card.addEventListener("pointermove", function (e) {
        var r = card.getBoundingClientRect();
        var x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
        card.style.setProperty("--ry", ((x - 0.5) * 9).toFixed(2) + "deg");
        card.style.setProperty("--rx", ((0.5 - y) * 8).toFixed(2) + "deg");
        card.style.setProperty("--mx", (x * 100).toFixed(1) + "%");
        card.style.setProperty("--my", (y * 100).toFixed(1) + "%");
      });
      card.addEventListener("pointerleave", function () {
        card.style.setProperty("--rx", "0deg"); card.style.setProperty("--ry", "0deg");
      });
    });
  }

  /* project filters */
  var filterBtns = document.querySelectorAll(".filter-btn");
  if (filterBtns.length) {
    var setFilter = function (name) {
      filterBtns.forEach(function (b) {
        b.setAttribute("aria-pressed", b.getAttribute("data-filter") === name ? "true" : "false");
      });
      document.querySelectorAll("#project-list .proj").forEach(function (p) {
        var show = name === "all" || p.getAttribute("data-category") === name;
        p.hidden = !show;
        if (show) p.classList.add("in");
      });
    };
    filterBtns.forEach(function (b) {
      b.addEventListener("click", function () { setFilter(b.getAttribute("data-filter")); });
    });
    setFilter("all");
  }

  /* tiny shell */
  var input = document.getElementById("shell-input");
  var out = document.getElementById("shell-out");
  if (input && out) {
    var jokes = [
      "It works on my machine. So we shipped the machine — that is Docker.",
      "git push --force is not a personality.",
      "Kubernetes: because one container was getting too relaxing.",
      "Friday deploys are a form of extreme sports."
    ];
    var cmds = {
      help: "Commands: <b>whoami</b> · <b>now</b> · <b>projects</b> · <b>skills</b> · <b>breezestay</b> · <b>contact</b> · <b>resume</b> · <b>joke</b> · <b>coffee</b> · <b>clear</b>",
      whoami: "Jigyasu Singh Chouhan — DevOps / Platform / SRE Engineer, Pune. DevOps Engineer at <b>Sigma Solve</b> (present, rejoined Dec 2026) and Founder &amp; Sole Engineer of <b>BreezeStay</b>.",
      now: "Currently: DevOps Engineer @ <b>Sigma Solve</b> (Dec 2026 – Present) + building BreezeStay's first Pune pilot home.",
      projects: "BreezeStay · Drishti Enterprise · Sutra Monitor · Multi-Model AI Infrastructure · Django CI/CD on AWS — see <b>projects.html</b>.",
      skills: "AWS · Azure · Kubernetes · Terraform · Jenkins · GitHub Actions · Docker · Prometheus · Grafana · vLLM · Python · Bash · TypeScript",
      breezestay: "🏡 Zero-brokerage, owner-authorised rentals. First Pune pilot home preparing — no homes open for booking yet. <b>breezestay.in</b>",
      contact: "jigyashu2001@gmail.com · linkedin.com/in/jigyasusinghchouhan · Pune, India (remote-friendly)",
      resume: "Use the Resume button up top, or the footer link — <b>Jigyasu Singh Chouhan_2026.pdf</b>.",
      coffee: "☕ Brewing… error: the server doesn't have a resource type \"coffee\". Chai it is."
    };
    function print(html, cls) {
      var div = document.createElement("div");
      div.className = "out" + (cls ? " " + cls : "");
      div.innerHTML = html;
      out.appendChild(div);
      var body = out.parentElement;
      if (body) body.scrollTop = body.scrollHeight;
    }
    input.addEventListener("keydown", function (e) {
      if (e.key !== "Enter") return;
      var raw = input.value.trim();
      input.value = "";
      if (!raw) return;
      print("$ " + raw.replace(/</g, "&lt;"), "cmd");
      var cmd = raw.toLowerCase().split(/\s+/)[0];
      if (cmd === "clear") { out.innerHTML = ""; return; }
      if (cmd === "joke") { print(jokes[Math.floor(Math.random() * jokes.length)]); return; }
      if (cmd === "sudo") { print("Nice try. This incident will be reported to… me. I am the admin."); return; }
      print(cmds[cmd] || ("command not found: " + cmd.replace(/</g, "&lt;") + " — try <b>help</b>"));
    });
  }

  /* scroll progress */
  var bar = document.getElementById("reel-progress");
  if (bar) {
    var upd = function () {
      var h = document.documentElement.scrollHeight - window.innerHeight;
      bar.style.transform = "scaleX(" + (h > 0 ? Math.min(window.scrollY / h, 1) : 0) + ")";
    };
    window.addEventListener("scroll", upd, { passive: true }); upd();
  }

  /* opening: film leader countdown, title card, curtains */
  var intro = document.getElementById("intro");
  var root = document.documentElement;
  if (intro && root.classList.contains("intro-on")) {
    var num = intro.querySelector(".count");
    var done = false, timers = [];
    var finish = function () {
      if (done) return; done = true;
      timers.forEach(clearTimeout);
      intro.classList.add("st-title", "st-out");
      setTimeout(function () { intro.classList.add("st-gone"); root.classList.remove("intro-on"); }, 1200);
      try { sessionStorage.setItem("intro", "1"); } catch (e) {}
    };
    var n = 3;
    var tick = function () {
      num.textContent = n;
      if (n === 0) { intro.classList.add("st-title"); timers.push(setTimeout(finish, 1500)); return; }
      n--; timers.push(setTimeout(tick, 650));
    };
    tick();
    intro.querySelector(".skipbtn").addEventListener("click", finish);
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" || e.key === "Enter" || e.key === " ") finish(); });
  }

  /* 3D hero scene: pointer + scroll parallax, click to explode layers */
  var world = document.querySelector(".world");
  var sceneEl = document.querySelector(".scene");
  if (world && sceneEl && !reduced) {
    var baseRx = 58, baseRz = -38;
    var setView = function (dx, dy) {
      world.style.setProperty("--rx", (baseRx + dy * -8).toFixed(1) + "deg");
      world.style.setProperty("--rz", (baseRz + dx * 14).toFixed(1) + "deg");
    };
    sceneEl.addEventListener("pointermove", function (e) {
      var r = sceneEl.getBoundingClientRect();
      setView((e.clientX - r.left) / r.width - 0.5, (e.clientY - r.top) / r.height - 0.5);
    });
    sceneEl.addEventListener("pointerleave", function () { setView(0, 0); });
    sceneEl.addEventListener("click", function () { world.classList.toggle("explode"); });
    window.addEventListener("scroll", function () {
      var y = Math.min(window.scrollY, 600);
      sceneEl.style.translate = "0 " + (y * 0.12).toFixed(1) + "px";
    }, { passive: true });
  }

  /* hero motes: soft floating light on a 2D canvas */
  var cv = document.getElementById("motes");
  if (cv && !reduced && cv.getContext) {
    var ctx = cv.getContext("2d"), W = 0, H = 0, dpr = Math.min(window.devicePixelRatio || 1, 2), motes = [], running = true;
    var cols = ["255,138,31", "255,95,162", "255,210,63", "255,126,182"];
    var size = function () {
      var r = cv.getBoundingClientRect(); W = r.width; H = r.height;
      cv.width = W * dpr; cv.height = H * dpr; ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      var count = Math.round(Math.min(70, W / 16));
      motes = [];
      for (var i = 0; i < count; i++) motes.push({
        x: Math.random() * W, y: Math.random() * H, r: 1.5 + Math.random() * 4.5,
        vy: 0.15 + Math.random() * 0.5, vx: (Math.random() - 0.5) * 0.3, c: cols[i % cols.length], p: Math.random() * 6.28
      });
    };
    size();
    window.addEventListener("resize", size);
    document.addEventListener("visibilitychange", function () { running = !document.hidden; if (running) loop(); });
    var vis = true;
    if ("IntersectionObserver" in window) new IntersectionObserver(function (en) { vis = en[0].isIntersecting; if (vis && running) loop(); }).observe(cv);
    var looping = false;
    function loop() {
      if (looping) return; looping = true;
      (function frame() {
        if (!running || !vis) { looping = false; return; }
        ctx.clearRect(0, 0, W, H);
        for (var i = 0; i < motes.length; i++) {
          var m = motes[i];
          m.y -= m.vy; m.x += m.vx + Math.sin(m.p += 0.012) * 0.2;
          if (m.y < -10) { m.y = H + 10; m.x = Math.random() * W; }
          var a = 0.25 + 0.35 * Math.abs(Math.sin(m.p));
          var g = ctx.createRadialGradient(m.x, m.y, 0, m.x, m.y, m.r * 3);
          g.addColorStop(0, "rgba(" + m.c + "," + a + ")"); g.addColorStop(1, "rgba(" + m.c + ",0)");
          ctx.fillStyle = g; ctx.beginPath(); ctx.arc(m.x, m.y, m.r * 3, 0, 6.283); ctx.fill();
        }
        requestAnimationFrame(frame);
      })();
    }
    loop();
  }

  /* reveal fallback: never leave content hidden after fast scrolls or jumps */
  var sweep = function () {
    document.querySelectorAll(".rv:not(.in)").forEach(function (el) {
      var r = el.getBoundingClientRect();
      if (r.top < window.innerHeight * 0.95) el.classList.add("in");
    });
  };
  window.addEventListener("scroll", sweep, { passive: true });
  window.addEventListener("hashchange", sweep);
  setTimeout(sweep, 1200);

  /* cursor glow + magnetic buttons (fine pointers) */
  if (!reduced && window.matchMedia("(pointer: fine)").matches) {
    var glow = document.createElement("div"); glow.className = "cursor-glow"; glow.setAttribute("aria-hidden", "true");
    document.body.appendChild(glow);
    window.addEventListener("pointermove", function (e) {
      glow.style.opacity = "1"; glow.style.transform = "translate(" + e.clientX + "px," + e.clientY + "px)";
    }, { passive: true });
    document.querySelectorAll(".btn.primary, .btn.amber").forEach(function (b) {
      b.addEventListener("pointermove", function (e) {
        var r = b.getBoundingClientRect();
        b.style.translate = ((e.clientX - r.left - r.width / 2) * 0.12).toFixed(1) + "px " + ((e.clientY - r.top - r.height / 2) * 0.2).toFixed(1) + "px";
      });
      b.addEventListener("pointerleave", function () { b.style.translate = ""; });
    });
  }
})();
