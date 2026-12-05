(function () {
  'use strict';
  var root = document.documentElement;
  // theme
  var saved = null; try { saved = localStorage.getItem('theme'); } catch (e) {}
  if (saved) root.setAttribute('data-theme', saved);
  var tbtn = document.getElementById('theme-toggle');
  if (tbtn) tbtn.addEventListener('click', function () {
    var next = root.getAttribute('data-theme') === 'light' ? 'dark' : 'light';
    root.setAttribute('data-theme', next);
    try { localStorage.setItem('theme', next); } catch (e) {}
  });
  // mobile menu
  var mb = document.getElementById('menu-btn'), links = document.getElementById('nav-links');
  if (mb && links) {
    mb.addEventListener('click', function () {
      var open = links.classList.toggle('open'); mb.setAttribute('aria-expanded', String(open));
    });
    links.addEventListener('click', function (e) { if (e.target.tagName === 'A') { links.classList.remove('open'); mb.setAttribute('aria-expanded', 'false'); } });
  }
  // reveal on scroll
  var rv = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.12 });
    rv.forEach(function (el) { io.observe(el); });
  } else { rv.forEach(function (el) { el.classList.add('in'); }); }
  // count-up numbers
  var reduce = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('[data-count]').forEach(function (el) {
    var end = parseInt(el.getAttribute('data-count'), 10), pre = el.getAttribute('data-pre') || '', suf = el.getAttribute('data-suf') || '';
    if (reduce || !('IntersectionObserver' in window)) { el.textContent = pre + end + suf; return; }
    var o = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return; o.disconnect();
        var t0 = performance.now();
        (function tick(t) { var p = Math.min(1, (t - t0) / 1100); el.textContent = pre + Math.round(end * (1 - Math.pow(1 - p, 3))) + suf; if (p < 1) requestAnimationFrame(tick); })(t0);
      });
    }, { threshold: 0.6 });
    o.observe(el);
  });
  // project filters
  var fb = document.querySelectorAll('.filter-btn'), cards = document.querySelectorAll('.proj');
  if (fb.length) {
    var apply = function (f) {
      fb.forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.filter === f)); });
      cards.forEach(function (c) { c.hidden = !(f === 'all' || c.dataset.category === f); });
    };
    fb.forEach(function (b) { b.addEventListener('click', function () { apply(b.dataset.filter); }); });
    apply('all');
    var openHash = function () { var t = location.hash && document.querySelector(location.hash); if (t) { var d = t.querySelector('details'); if (d) d.open = true; } };
    openHash(); window.addEventListener('hashchange', openHash);
  }
  // interactive shell
  var input = document.getElementById('shell-input'), out = document.getElementById('shell-out');
  if (input && out) {
    var jokes = ['It works on my machine. So we shipped the machine. That is Docker.', 'git push --force is not a personality.', 'Terraform plan: 1 to add, 0 to change, 47 to destroy. Wait, what.', 'Friday deploys are a form of extreme sports.', 'There are only two hard things: cache invalidation, naming things, and off-by-one errors.'];
    var cmds = {
      help: 'Commands: whoami, skills, projects, certification, contact, joke, coffee, clear',
      whoami: 'Jigyasu Singh Chouhan | DevOps, Platform &amp; SRE Engineer | Pune, India | open to remote',
      skills: 'AWS, Azure, Kubernetes, Terraform, Docker, Jenkins, GitHub Actions, GitLab CI/CD, SonarQube, Prometheus, Grafana, vLLM, Redis, RabbitMQ, Celery',
      projects: 'BreezeStay, Drishti Enterprise, Sutra Monitor, Multi-Model AI Infrastructure, Django CI/CD on AWS. Run: <a href="projects.html">open projects.html</a>',
      certification: 'AWS Certified Solutions Architect - Associate (SAA-C03), passed 5 December 2026',
      contact: 'jigyashu2001@gmail.com',
      coffee: 'error: the server does not have a resource type "coffee". Try a chai.',
      sudo: 'Nice try. This incident will be reported to nobody, because there is no incident.'
    };
    var ji = 0;
    input.addEventListener('keydown', function (e) {
      if (e.key !== 'Enter') return;
      var raw = input.value.trim(), v = raw.toLowerCase().split(' ')[0]; input.value = '';
      if (v === 'clear') { out.innerHTML = ''; return; }
      var safe = raw.replace(/[&<>]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;' }[c]; });
      var res = v === 'joke' ? jokes[ji++ % jokes.length] : (v === '' ? '' : (cmds[v] || 'bash: ' + safe.split(' ')[0] + ': command not found. Type help.'));
      out.insertAdjacentHTML('beforeend', '<div><span class="p">$</span> ' + safe + '</div><div class="out">' + res + '</div>');
      out.parentNode.scrollTop = out.parentNode.scrollHeight;
    });
  }
})();
