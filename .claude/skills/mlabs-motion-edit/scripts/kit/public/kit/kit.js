// MLabs motion kit (Edits 4-10): GSAP helpers, honeycomb wipe, bee flights.
// Classic script (loaded after gsap.min.js). Everything is seek-safe: tweens live on one paused timeline,
// bees are posed per frame from HyperFrames time by BeeFlight.at(t).
(function () {
  const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  const seg = (t, a, b) => clamp((t - a) / (b - a));
  const smooth = (x) => x * x * (3 - 2 * x);
  const backOut = (x, s = 1.70158) => 1 + (s + 1) * Math.pow(x - 1, 3) + s * Math.pow(x - 1, 2);
  const SVGNS = 'http://www.w3.org/2000/svg';

  // ---------- GSAP helpers ----------
  window.Kit = function (tl) {
    const IN = { opacity: 0, y: 30, filter: 'blur(14px)' };
    const ON = { opacity: 1, y: 0, filter: 'blur(0px)', duration: 0.45, ease: 'power3.out' };
    const K = {};
    K.word = (sel, at, extra = {}) => tl.fromTo(sel, { ...IN, ...(extra.from || {}) }, { ...ON, ...(extra.to || {}) }, at);
    K.bigIn = (sel, at, d = 0.5) => K.word(sel, at, { from: { scale: 0.9, y: 40, filter: 'blur(22px)' }, to: { scale: 1, duration: d, ease: 'expo.out' } });
    K.slam = (sel, at, s = 1.7, d = 0.22) => tl.fromTo(sel, { opacity: 0, scale: s, filter: 'blur(10px)' }, { opacity: 1, scale: 1, filter: 'blur(0px)', duration: d, ease: 'power4.in' }, at);
    K.out = (sel, at, d = 0.26) => tl.to(sel, { opacity: 0, filter: 'blur(20px)', scale: 1.04, duration: d, ease: 'power2.in' }, at);
    K.up = (sel, at, d = 0.22, stagger = 0.03) => tl.to(sel, { opacity: 0, y: -60, filter: 'blur(14px)', duration: d, ease: 'power2.in', stagger }, at);
    K.swap = (sel, at, d = 0.14) => tl.to(sel, { opacity: 0, filter: 'blur(16px)', scale: 1.06, duration: d, ease: 'power2.in' }, at);
    K.bar = (sel, at, d = 0.4) => tl.fromTo(sel, { scaleX: 0 }, { scaleX: 1, duration: d, ease: 'power2.out' }, at);
    K.pop = (sel, at, d = 0.4) => tl.fromTo(sel, { opacity: 0, scale: 0.3, y: 20 }, { opacity: 1, scale: 1, y: 0, duration: d, ease: 'back.out(2.4)' }, at);
    K.chipIn = (sel, at) => tl.fromTo(sel, { opacity: 0, y: 46, scale: 0.88, filter: 'blur(10px)' }, { opacity: 1, y: 0, scale: 1, filter: 'blur(0px)', duration: 0.5, ease: 'back.out(1.8)' }, at);
    K.slideIn = (sel, at, dx = -80) => tl.fromTo(sel, { opacity: 0, x: dx, filter: 'blur(12px)' }, { opacity: 1, x: 0, filter: 'blur(0px)', duration: 0.45, ease: 'expo.out' }, at);
    K.bubble = (sel, at, side = 'left') => tl.fromTo(sel, { opacity: 0, scale: 0.4, y: 40, transformOrigin: side === 'left' ? '0% 100%' : '100% 100%' }, { opacity: 1, scale: 1, y: 0, duration: 0.42, ease: 'back.out(1.9)' }, at);
    K.stamp = (sel, at, rot = -8) => tl.fromTo(sel, { opacity: 0, scale: 2.2, rotation: rot - 10 }, { opacity: 1, scale: 1, rotation: rot, duration: 0.2, ease: 'power4.in' }, at);
    // rotation wiggle (seek-safe, does not touch x/y)
    K.wiggle = (sel, at, deg = 4, n = 3) => tl.fromTo(sel, { rotation: 0 }, { rotation: deg, duration: 0.06, yoyo: true, repeat: n, ease: 'none', immediateRender: false }, at);
    K.flash = (sel, at, o = 0.85) => {
      tl.fromTo(sel, { opacity: 0 }, { opacity: o, duration: 0.04, immediateRender: false }, at);
      tl.to(sel, { opacity: 0, duration: 0.32, ease: 'power2.out' }, at + 0.05);
    };
    K.draw = (sel, at, d = 0.4, len = 1200) => tl.fromTo(sel, { strokeDasharray: len, strokeDashoffset: len }, { strokeDashoffset: 0, duration: d, ease: 'power2.out' }, at);
    K.shine = (sel, at, w = 700) => tl.fromTo(sel, { x: -160, skewX: -20 }, { x: w, skewX: -20, duration: 0.8, ease: 'power2.inOut', immediateRender: false }, at);
    // seek-safe text/number swaps: ids[i] is shown from times[i]
    K.stack = (ids, times) => {
      ids.forEach((id, i) => tl.set(id, { opacity: i === 0 ? 1 : 0 }, 0));
      times.forEach((tt, i) => {
        if (i === 0) return;
        tl.set(ids[i - 1], { opacity: 0 }, tt);
        tl.set(ids[i], { opacity: 1 }, tt);
      });
    };
    K.show = (sel, at) => tl.set(sel, { opacity: 1 }, at);
    K.hide = (sel, at) => tl.set(sel, { opacity: 0 }, at);

    // honeycomb wipe: hexes grow along a diagonal, cover the frame at `cover`, then shrink away in the same direction.
    K.hexWipe = (cover, svgSel = '#hexwipe') => {
      const hx = Array.from(document.querySelectorAll(`${svgSel} .hx`));
      const spread = 0.16;
      const d = 0.2;
      tl.fromTo(hx, { scale: 0 }, { scale: 1.17, duration: d, ease: 'power2.out', immediateRender: false, stagger: (i, el) => +el.dataset.d * spread }, cover - d - spread);
      tl.to(hx, { scale: 0, duration: d, ease: 'power2.in', stagger: (i, el) => +el.dataset.d * spread }, cover + 0.04);
    };
    return K;
  };

  // builds the hex wipe field inside <svg id="hexwipe">
  window.buildHexWipe = function (svgSel = '#hexwipe') {
    const svg = document.querySelector(svgSel);
    const R = 92;
    const w = Math.sqrt(3) * R;
    const h = 1.5 * R;
    const pts = [];
    for (let i = 0; i < 6; i++) {
      const a = Math.PI / 6 + (i * Math.PI) / 3;
      pts.push(`${(R * Math.cos(a)).toFixed(1)},${(R * Math.sin(a)).toFixed(1)}`);
    }
    const poly = pts.join(' ');
    let n = 0;
    for (let r = -1; r < 15; r++) {
      for (let c = -1; c < 8; c++) {
        const cx = c * w + (r % 2 ? w / 2 : 0);
        const cy = r * h;
        const dd = clamp((cx / 1080) * 0.45 + (cy / 1920) * 0.55);
        const g = document.createElementNS(SVGNS, 'polygon');
        g.setAttribute('points', poly);
        g.setAttribute('class', 'hx');
        const k = (n * 7919) % 23;
        g.setAttribute('fill', k === 0 ? '#131313' : k < 5 ? '#f0bd0a' : '#facc15');
        g.setAttribute('stroke', '#e2ad00');
        g.setAttribute('stroke-width', '4');
        g.setAttribute('transform', `translate(${cx.toFixed(1)} ${cy.toFixed(1)}) scale(0)`);
        g.style.transformBox = 'fill-box';
        g.style.transformOrigin = '50% 50%';
        g.dataset.d = dd.toFixed(3);
        svg.appendChild(g);
        n++;
      }
    }
    // GSAP owns the transform from here: start with the translate baked in via x/y.
    svg.querySelectorAll('.hx').forEach((g) => {
      const m = g.getAttribute('transform').match(/translate\(([-\d.]+) ([-\d.]+)\)/);
      g.removeAttribute('transform');
      gsap.set(g, { x: +m[1], y: +m[2], scale: 0, transformOrigin: '50% 50%' });
    });
  };

  // ---------- Surat map (stylised, not to scale) ----------
  // Tapi river from the north-east down to the west; Pal + Adajan north-west of it, Piplode + Vesu south.
  window.SURAT = {
    areas: { PAL: [175, 770], ADAJAN: [335, 935], PIPLODE: [715, 1265], VESU: [470, 1475] },
    river: 'M 1200 520 C 960 600, 820 800, 650 975 S 330 1185, -120 1170',
  };
  window.buildSuratMap = function (svgSel, { labels = true } = {}) {
    const svg = document.querySelector(svgSel);
    const add = (tag, attrs, parent = svg) => {
      const e = document.createElementNS(SVGNS, tag);
      Object.entries(attrs).forEach(([k, v]) => e.setAttribute(k, v));
      parent.appendChild(e);
      return e;
    };
    const g = add('g', { id: 'mapg' });
    // parks
    [[120, 1290, 150, 90], [880, 1520, 120, 150], [820, 700, 110, 80], [260, 1650, 160, 70], [600, 1700, 90, 60]].forEach(([x, y, rx, ry]) => add('ellipse', { cx: x, cy: y, rx, ry, fill: '#e6edd8' }, g));
    // minor street grid (slightly rotated blocks)
    const minor = add('g', { stroke: '#ffffff', 'stroke-width': 10, 'stroke-linecap': 'round', transform: 'rotate(-12 540 960)' }, g);
    for (let x = -400; x <= 1500; x += 120) add('line', { x1: x, y1: -300, x2: x, y2: 2300 }, minor);
    for (let y = -300; y <= 2300; y += 140) add('line', { x1: -400, y1: y, x2: 1500, y2: y }, minor);
    // river
    add('path', { d: SURAT.river, fill: 'none', stroke: '#cfe1ea', 'stroke-width': 130, 'stroke-linecap': 'round' }, g);
    add('path', { d: SURAT.river, fill: 'none', stroke: '#e3eef3', 'stroke-width': 60, 'stroke-linecap': 'round', opacity: 0.8 }, g);
    // ring roads + arterials
    const major = (d, w = 26) => {
      add('path', { d, fill: 'none', stroke: '#e3d8c1', 'stroke-width': w + 10, 'stroke-linecap': 'round' }, g);
      add('path', { d, fill: 'none', stroke: '#ffffff', 'stroke-width': w, 'stroke-linecap': 'round' }, g);
    };
    major('M 540 500 m -470 520 a 470 520 0 1 0 940 0 a 470 520 0 1 0 -940 0');
    major('M 540 760 m -260 300 a 260 300 0 1 0 520 0 a 260 300 0 1 0 -520 0', 20);
    major('M -50 820 L 1130 1120', 22);
    major('M 300 -50 L 700 1990', 22);
    major('M 1130 700 L -50 1560', 18);
    // bridges over the Tapi
    [[560, 1050, 760, 900], [380, 1190, 470, 1060], [880, 760, 760, 640]].forEach(([x1, y1, x2, y2]) => major(`M ${x1} ${y1} L ${x2} ${y2}`, 16));
    add('text', { x: 860, y: 735, fill: '#9fbccb', 'font-family': 'Montserrat', 'font-weight': 700, 'font-style': 'italic', 'font-size': 30, 'letter-spacing': 6, transform: 'rotate(-38 860 735)' }, g).textContent = 'TAPI';
    if (labels) {
      Object.entries(SURAT.areas).forEach(([name, [x, y]]) => {
        const t = add('text', { x, y: y + 64, 'text-anchor': 'middle', fill: '#a89f8b', 'font-family': 'Montserrat', 'font-weight': 800, 'font-size': 28, 'letter-spacing': 7, class: 'area-label' }, g);
        t.textContent = name;
      });
    }
    return g;
  };

  // ---------- bees ----------
  // keys: [[t, x, y, scale], ...]  x/y = bee centre in px. Between keys the bee flies on a
  // Catmull-Rom curve (time-parametrised Hermite); it hovers (bob + sway) and tilts into its flight.
  window.BeeFlight = function () {
    const list = [];
    function hermite(keys, t) {
      const n = keys.length;
      if (t <= keys[0][0]) return { x: keys[0][1], y: keys[0][2], s: keys[0][3], vx: 0, vy: 0 };
      if (t >= keys[n - 1][0]) return { x: keys[n - 1][1], y: keys[n - 1][2], s: keys[n - 1][3], vx: 0, vy: 0 };
      let i = 0;
      while (i < n - 2 && t > keys[i + 1][0]) i++;
      const k0 = keys[Math.max(0, i - 1)];
      const k1 = keys[i];
      const k2 = keys[i + 1];
      const k3 = keys[Math.min(n - 1, i + 2)];
      const dt = k2[0] - k1[0];
      const u = (t - k1[0]) / dt;
      const tan = (a, b, c, d, j) => {
        // tangent at k1 and k2 (units per second), zero at the ends so flights ease in and out
        const m1 = a === b ? 0 : ((c[j] - a[j]) / (c[0] - a[0])) * 0.85;
        const m2 = d === c ? 0 : ((d[j] - b[j]) / (d[0] - b[0])) * 0.85;
        return [m1, m2];
      };
      const out = {};
      ['x', 'y', 's'].forEach((name, idx) => {
        const j = idx + 1;
        const [m1, m2] = tan(k0, k1, k2, k3, j);
        const p0 = k1[j];
        const p1 = k2[j];
        const h00 = 2 * u ** 3 - 3 * u ** 2 + 1;
        const h10 = u ** 3 - 2 * u ** 2 + u;
        const h01 = -2 * u ** 3 + 3 * u ** 2;
        const h11 = u ** 3 - u ** 2;
        out[name] = h00 * p0 + h10 * dt * m1 + h01 * p1 + h11 * dt * m2;
        const d00 = 6 * u ** 2 - 6 * u;
        const d10 = 3 * u ** 2 - 4 * u + 1;
        const d01 = -6 * u ** 2 + 6 * u;
        const d11 = 3 * u ** 2 - 2 * u;
        out['v' + name] = (d00 * p0 + d10 * dt * m1 + d01 * p1 + d11 * dt * m2) / dt;
      });
      return out;
    }
    function add(sel, keys, o = {}) {
      const el = typeof sel === 'string' ? document.querySelector(sel) : sel;
      const b = { el, keys, o, ph: o.phase ?? list.length * 1.7, dots: [] };
      el.style.width = `${o.size || 300}px`;
      el.style.opacity = '0';
      if (o.trail) {
        const svg = document.querySelector(o.trail);
        const t0 = keys[0][0];
        const t1 = keys[keys.length - 1][0];
        let last = null;
        for (let t = t0; t <= t1; t += 1 / 60) {
          const p = hermite(keys, t);
          if (last && Math.hypot(p.x - last.x, p.y - last.y) < (o.trailGap || 26)) continue;
          if (Math.hypot(p.vx, p.vy) < 60) continue;
          const c = document.createElementNS(SVGNS, 'circle');
          c.setAttribute('cx', p.x.toFixed(1));
          c.setAttribute('cy', (p.y + (o.trailDy ?? 30)).toFixed(1));
          c.setAttribute('r', o.trailR || 6);
          c.setAttribute('fill', o.trailColor || '#131313');
          c.setAttribute('opacity', '0');
          svg.appendChild(c);
          b.dots.push({ c, t });
          last = p;
        }
      }
      list.push(b);
      return b;
    }
    function at(t) {
      for (const b of list) {
        const { el, keys, o } = b;
        const t0 = keys[0][0];
        const t1 = o.until ?? keys[keys.length - 1][0];
        const life = o.trailLife ?? 1.1;
        b.dots.forEach(({ c, t: td }) => {
          const a = t < td ? 0 : 1 - seg(t, td + life * 0.5, td + life);
          c.setAttribute('opacity', (a * (o.trailOpacity ?? 0.32)).toFixed(3));
        });
        if (t < t0 - 1e-4 || t > t1) {
          el.style.opacity = '0';
          continue;
        }
        const p = hermite(keys, t);
        const bob = (o.bob ?? 12) * Math.sin(2 * Math.PI * 0.9 * t + b.ph);
        const sway = (o.sway ?? 4) * Math.sin(2 * Math.PI * 0.55 * t + b.ph * 1.3);
        const tilt = clamp(p.vx / 45, -18, 18);
        const buzz = (o.buzz ?? 1.2) * Math.sin(t * 157 + b.ph);
        let s = p.s;
        if (o.pop) s *= Math.max(0.001, backOut(seg(t, t0, t0 + 0.38), 2.2));
        let op = 1;
        if (o.fadeIn) op *= seg(t, t0, t0 + o.fadeIn);
        if (o.fadeOut) op *= 1 - seg(t, t1 - o.fadeOut, t1);
        if (o.shrinkOut) s *= 1 - smooth(seg(t, t1 - o.shrinkOut, t1)) * 0.999;
        const w = o.size || 300;
        const sx = (o.flip ? -1 : 1) * s;
        el.style.opacity = op.toFixed(3);
        el.style.transform = `translate(${(p.x - w / 2).toFixed(1)}px, ${(p.y - w * 0.46 + bob + buzz).toFixed(1)}px) rotate(${(sway + tilt).toFixed(2)}deg) scale(${sx.toFixed(4)}, ${s.toFixed(4)})`;
      }
    }
    return { add, at };
  };
})();
