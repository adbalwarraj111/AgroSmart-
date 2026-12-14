/* Floating golden pollen particles for the login page left panel.
   Pure canvas, no libraries. Skipped when "reduce motion" is set. */
(function () {
  var panel = document.querySelector('.left-panel');
  if (!panel) return;
  if (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

  var c = document.createElement('canvas');
  c.className = 'dust-canvas';
  panel.appendChild(c);
  var ctx = c.getContext('2d');
  var dpr = Math.min(window.devicePixelRatio || 1, 2);
  var w = 0, h = 0, parts = [];

  function spawn(initial) {
    return {
      x: Math.random() * w,
      y: initial ? Math.random() * h : h + 12,
      r: 0.6 + Math.random() * 1.8,
      vy: 0.15 + Math.random() * 0.35,
      ph: Math.random() * Math.PI * 2,
      a: 0.3 + Math.random() * 0.5
    };
  }

  function size() {
    w = panel.clientWidth;
    h = panel.clientHeight;
    c.width = w * dpr;
    c.height = h * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    var n = Math.round(Math.min(60, Math.max(16, (w * h) / 18000)));
    parts = [];
    for (var i = 0; i < n; i++) parts.push(spawn(true));
  }

  function tick() {
    ctx.clearRect(0, 0, w, h);
    for (var i = 0; i < parts.length; i++) {
      var p = parts[i];
      p.y -= p.vy;
      p.ph += 0.012;
      p.x += Math.sin(p.ph) * 0.3;
      if (p.y < -12) { parts[i] = spawn(false); p = parts[i]; }
      ctx.beginPath();
      ctx.fillStyle = 'rgba(255,226,140,' + p.a.toFixed(2) + ')';
      ctx.shadowBlur = 8;
      ctx.shadowColor = 'rgba(255,214,110,0.8)';
      ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
      ctx.fill();
    }
    requestAnimationFrame(tick);
  }

  window.addEventListener('resize', size);
  size();
  tick();
})();
