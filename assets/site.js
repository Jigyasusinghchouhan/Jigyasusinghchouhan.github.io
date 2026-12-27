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

  /* card tilt (fine pointers only) */
  if (!reduced && window.matchMedia("(pointer: fine)").matches) {
    document.querySelectorAll(".card, .stat").forEach(function (card) {
      card.addEventListener("pointermove", function (e) {
        var r = card.getBoundingClientRect();
        var x = (e.clientX - r.left) / r.width - 0.5;
        var y = (e.clientY - r.top) / r.height - 0.5;
        card.style.transform = "translateY(-7px) perspective(900px) rotateX(" + (-y * 5) + "deg) rotateY(" + (x * 6) + "deg)";
      });
      card.addEventListener("pointerleave", function () { card.style.transform = ""; });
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
})();
