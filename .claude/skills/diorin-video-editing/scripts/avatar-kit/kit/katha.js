/* Mangalsutra Katha — shared builders + timeline helpers (seek-safe: everything is built once, tweens only). */
(function () {
  const NS = 'http://www.w3.org/2000/svg';
  const rng = (seed) => () => ((seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296);
  const svgEl = (tag, attrs, parent) => {
    const e = document.createElementNS(NS, tag);
    for (const k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  };
  const $ = (s) => (typeof s === 'string' ? document.querySelector(s) : s);
  const $$ = (s) => (typeof s === 'string' ? Array.from(document.querySelectorAll(s)) : s instanceof Element ? [s] : Array.from(s));

  /* ---------- static builders ---------- */
  function buildStars(sel, n = 110, seed = 7) {
    const svg = $(sel);
    const r = rng(seed);
    for (let i = 0; i < n; i++) {
      const y = r() * 1250;
      svgEl('circle', { cx: (r() * 1080).toFixed(1), cy: y.toFixed(1), r: (0.8 + r() * 2.2).toFixed(2), fill: '#f3e8d2', opacity: (0.25 + r() * 0.6).toFixed(2), class: i % 5 === 0 ? 'tw' : '' }, svg);
    }
  }
  // temple-town skyline silhouette (shikharas, domes, flags) along the bottom
  function buildSky(sel) {
    const svg = $(sel);
    const back = svgEl('g', { fill: '#141936' }, svg);
    const front = svgEl('g', { fill: '#080a19' }, svg);
    const shikhara = (g, x, w, h, base) => {
      const y = base - h;
      svgEl('path', { d: `M${x} ${base} L${x} ${base - h * 0.35} Q${x + w * 0.08} ${y + h * 0.25} ${x + w * 0.5} ${y} Q${x + w * 0.92} ${y + h * 0.25} ${x + w} ${base - h * 0.35} L${x + w} ${base} Z` }, g);
      svgEl('rect', { x: x + w * 0.5 - 3, y: y - 46, width: 6, height: 48 }, g);
      svgEl('path', { d: `M${x + w * 0.5 + 3} ${y - 46} l46 12 -46 12 z` }, g);
      svgEl('circle', { cx: x + w * 0.5, cy: y - 2, r: w * 0.07 }, g);
    };
    const dome = (g, x, w, base, hh) => {
      svgEl('rect', { x, y: base - hh, width: w, height: hh }, g);
      svgEl('path', { d: `M${x - 6} ${base - hh} Q${x + w / 2} ${base - hh - w * 0.9} ${x + w + 6} ${base - hh} Z` }, g);
    };
    shikhara(back, 120, 150, 330, 560);
    dome(back, 330, 120, 560, 150);
    shikhara(back, 700, 190, 420, 560);
    dome(back, 930, 110, 560, 170);
    svgEl('rect', { x: 0, y: 470, width: 1080, height: 90 }, back);
    shikhara(front, 470, 170, 360, 560);
    dome(front, 20, 140, 560, 110);
    dome(front, 860, 160, 560, 90);
    svgEl('rect', { x: 0, y: 500, width: 1080, height: 60 }, front);
    // windows (warm)
    const win = svgEl('g', { fill: 'rgba(255,190,120,0.55)' }, svg);
    [[60, 470], [100, 470], [905, 488], [955, 488], [540, 470]].forEach(([x, y]) => svgEl('rect', { x, y, width: 14, height: 22, rx: 7 }, win));
  }
  function buildPaper(sel, seed = 3) {
    const svg = $(sel);
    const f = svgEl('filter', { id: 'paperf' + seed, x: 0, y: 0, width: '100%', height: '100%' }, svgEl('defs', {}, svg));
    svgEl('feTurbulence', { type: 'fractalNoise', baseFrequency: '0.012 0.02', numOctaves: 4, seed }, f);
    svgEl('feColorMatrix', { values: '0 0 0 0 0.45  0 0 0 0 0.3  0 0 0 0 0.15  0 0 0 0.35 0' }, f);
    svgEl('rect', { width: 1080, height: 1920, filter: `url(#paperf${seed})` }, svg);
  }
  function buildGrain(sel) {
    const svg = $(sel);
    const f = svgEl('filter', { id: 'grainf' }, svgEl('defs', {}, svg));
    svgEl('feTurbulence', { type: 'fractalNoise', baseFrequency: 0.9, numOctaves: 2, seed: 4 }, f);
    svgEl('rect', { width: 1120, height: 1960, filter: 'url(#grainf)' }, svg);
  }
  // torn-paper card edges (deterministic)
  function tear(sel, seed = 1, amp = 7) {
    $$(sel).forEach((el, k) => {
      const r = rng(seed * 31 + k * 7);
      const pts = [];
      const step = 3.2;
      for (let x = 0; x <= 100; x += step) pts.push(`${x}% ${(r() * amp * 0.12).toFixed(2)}%`);
      for (let y = 0; y <= 100; y += step * 0.7) pts.push(`${(100 - r() * amp * 0.16).toFixed(2)}% ${y}%`);
      for (let x = 100; x >= 0; x -= step) pts.push(`${x}% ${(100 - r() * amp * 0.12).toFixed(2)}%`);
      for (let y = 100; y >= 0; y -= step * 0.7) pts.push(`${(r() * amp * 0.16).toFixed(2)}% ${y}%`);
      el.style.clipPath = `polygon(${pts.join(',')})`;
    });
  }
  // Mangalsutra illustration: beads on a catenary + pendant (brand rose-gold by default)
  function buildMS(sel, o = {}) {
    const svg = $(sel);
    const W = o.w || 900, sag = o.sag || 520, y0 = o.y0 || 20, n = o.n || 54;
    const gid = 'ms' + (svg.id || 'x');
    const defs = svgEl('defs', {}, svg);
    const grad = (id, stops, cx = '35%', cy = '30%') => {
      const g = svgEl('radialGradient', { id, cx, cy, r: '70%' }, defs);
      stops.forEach(([o2, c]) => svgEl('stop', { offset: o2, 'stop-color': c }, g));
    };
    grad(gid + 'k', [['0', '#6b6470'], ['0.35', '#1b1720'], ['1', '#050407']]);
    grad(gid + 'g', [['0', '#fff1c4'], ['0.45', '#dcb46c'], ['1', '#7a5520']]);
    grad(gid + 'r', [['0', '#fbe3ea'], ['0.45', '#bc8a97'], ['1', '#6e3a48']]);
    const glow = svgEl('filter', { id: gid + 'gl', x: '-50%', y: '-50%', width: '200%', height: '200%' }, defs);
    svgEl('feGaussianBlur', { stdDeviation: 14 }, glow);
    const cx = W / 2;
    const P = (u) => { // u in [0,1] along the chain
      const x = u * W;
      const k = (x - cx) / cx;
      return [x, y0 + sag * (1 - Math.pow(Math.abs(k), 1.7))];
    };
    const thread = svgEl('path', { d: Array.from({ length: 61 }, (_, i) => (i ? 'L' : 'M') + P(i / 60).map((v) => v.toFixed(1)).join(' ')).join(' '), fill: 'none', stroke: o.thread || '#c9a25c', 'stroke-width': 3, class: 'ms-thread' }, svg);
    const beads = svgEl('g', { class: 'ms-beads' }, svg);
    const list = [];
    for (let i = 0; i < n; i++) {
      const u = 0.02 + (0.96 * i) / (n - 1);
      if (Math.abs(u - 0.5) < 0.035) continue;
      const [x, y] = P(u);
      const gold = o.goldEvery && i % o.goldEvery === 0;
      const half = o.halves ? (u < 0.5 ? 'L' : 'R') : '';
      const c = svgEl('circle', { cx: x.toFixed(1), cy: y.toFixed(1), r: gold ? 8 : 10.5, fill: `url(#${gid}${gold ? 'g' : 'k'})`, class: `ms-b ${gold ? 'ms-gb' : 'ms-kb'} ${half}`, 'data-u': u.toFixed(3) }, beads);
      list.push(c);
    }
    const [px, py] = P(0.5);
    const pend = svgEl('g', { class: 'ms-pend', transform: `translate(${px} ${py})` }, svg);
    const inner = svgEl('g', { class: 'ms-pin' }, pend);
    const style = o.pendant || 'drop';
    if (style === 'thaali') {
      svgEl('circle', { cx: 0, cy: 6, r: 9, fill: `url(#${gid}g)` }, inner);
      svgEl('path', { d: 'M0 14 C 34 30 50 70 44 112 C 38 150 18 172 0 182 C -18 172 -38 150 -44 112 C -50 70 -34 30 0 14 Z', fill: `url(#${gid}g)`, stroke: '#7a5520', 'stroke-width': 3 }, inner);
      svgEl('path', { d: 'M0 46 C 18 70 22 100 0 140 C -22 100 -18 70 0 46 Z', fill: 'none', stroke: '#7a5520', 'stroke-width': 4 }, inner);
      svgEl('circle', { cx: 0, cy: 96, r: 9, fill: '#8c1f2e' }, inner);
    } else if (style === 'discs') {
      [-40, 40].forEach((dx) => {
        svgEl('circle', { cx: dx, cy: 52, r: 40, fill: `url(#${gid}g)`, stroke: '#7a5520', 'stroke-width': 3 }, inner);
        svgEl('circle', { cx: dx, cy: 52, r: 24, fill: 'none', stroke: '#fff1c4', 'stroke-width': 3, opacity: 0.7 }, inner);
        svgEl('circle', { cx: dx, cy: 52, r: 6, fill: '#7a5520' }, inner);
      });
      svgEl('circle', { cx: 0, cy: 8, r: 9, fill: `url(#${gid}g)` }, inner);
    } else if (style === 'vati') {
      [-46, 46].forEach((dx) => {
        svgEl('path', { d: `M${dx - 40} 18 Q${dx} 112 ${dx + 40} 18 Z`, fill: `url(#${gid}g)`, stroke: '#7a5520', 'stroke-width': 3 }, inner);
        svgEl('path', { d: `M${dx - 26} 30 Q${dx} 84 ${dx + 26} 30`, fill: 'none', stroke: '#fff1c4', 'stroke-width': 3, opacity: 0.7 }, inner);
      });
      svgEl('circle', { cx: 0, cy: 8, r: 9, fill: `url(#${gid}g)` }, inner);
    } else {
      svgEl('circle', { cx: 0, cy: 6, r: 8, fill: `url(#${gid}g)` }, inner);
      svgEl('path', { d: 'M0 16 C 40 50 58 92 58 128 C 58 170 30 196 0 196 C -30 196 -58 170 -58 128 C -58 92 -40 50 0 16 Z', fill: `url(#${gid}g)`, stroke: '#7a5520', 'stroke-width': 3 }, inner);
      svgEl('path', { d: 'M0 40 C 28 66 40 98 40 126 C 40 158 22 176 0 176 C -22 176 -40 158 -40 126 C -40 98 -28 66 0 40 Z', fill: `url(#${gid}r)` }, inner);
      svgEl('path', { d: 'M-14 86 C -24 104 -26 122 -20 138', fill: 'none', stroke: '#fff', 'stroke-width': 6, 'stroke-linecap': 'round', opacity: 0.55 }, inner);
      for (let a = 0; a < 14; a++) {
        const t = (a / 14) * Math.PI * 2;
        svgEl('circle', { cx: (Math.sin(t) * 49).toFixed(1), cy: (122 - Math.cos(t) * 64).toFixed(1), r: 4, fill: '#fff8e6', opacity: 0.9 }, inner);
      }
    }
    const halo = svgEl('ellipse', { cx: 0, cy: 110, rx: 90, ry: 110, fill: '#e6bfca', opacity: o.glow ?? 0.55, filter: `url(#${gid}gl)`, class: 'ms-halo' });
    pend.insertBefore(halo, inner);
    return { beads: list, pend, inner, thread, halo };
  }
  // ring of N segments around a centre (for 100 sharad / muhurta-style clocks)
  function buildRing(sel, n, R = 330, w = 70, gap = 0.012) {
    const svg = $(sel);
    const g = svgEl('g', { transform: 'translate(400 400)' }, svg);
    const segs = [];
    for (let i = 0; i < n; i++) {
      const a0 = (i / n) * Math.PI * 2 - Math.PI / 2 + gap, a1 = ((i + 1) / n) * Math.PI * 2 - Math.PI / 2 - gap;
      const p = (a, r) => `${(Math.cos(a) * r).toFixed(1)} ${(Math.sin(a) * r).toFixed(1)}`;
      segs.push(svgEl('path', { d: `M${p(a0, R)} A${R} ${R} 0 0 1 ${p(a1, R)} L${p(a1, R - w)} A${R - w} ${R - w} 0 0 0 ${p(a0, R - w)} Z`, fill: 'rgba(243,232,210,0.07)', stroke: 'rgba(243,232,210,0.28)', 'stroke-width': 1.5, class: 'seg' }, g));
    }
    svgEl('circle', { r: R + 26, fill: 'none', stroke: 'rgba(243,232,210,0.25)', 'stroke-width': 2 }, g);
    svgEl('circle', { r: R - w - 22, fill: '#0e1230', stroke: 'rgba(243,232,210,0.3)', 'stroke-width': 2 }, g);
    return segs;
  }
  function buildEye(svg, x, y, s = 1) {
    const g = svgEl('g', { transform: `translate(${x} ${y}) scale(${s})`, class: 'eye' }, $(svg));
    svgEl('path', { d: 'M-46 0 Q0 -36 46 0 Q0 36 -46 0 Z', fill: '#f3e8d2', stroke: '#1a1430', 'stroke-width': 4 }, g);
    svgEl('circle', { r: 15, fill: '#3a2a52' }, g);
    svgEl('circle', { r: 6, fill: '#050407' }, g);
    svgEl('circle', { cx: 5, cy: -5, r: 3, fill: '#fff' }, g);
    return g;
  }
  // brass diya with a flickerable flame (#flame) and glow (#dglow)
  function buildDiya(sel) {
    const diya = $(sel);
    const dd = svgEl('defs', {}, diya);
    const fg = svgEl('radialGradient', { id: 'flm', cx: '50%', cy: '70%', r: '60%' }, dd);
    [['0', '#fff7d6'], ['0.4', '#ffc65a'], ['1', '#e0602a']].forEach(([o, c]) => svgEl('stop', { offset: o, 'stop-color': c }, fg));
    const bl = svgEl('filter', { id: 'blr', x: '-80%', y: '-80%', width: '260%', height: '260%' }, dd);
    svgEl('feGaussianBlur', { stdDeviation: 26 }, bl);
    svgEl('circle', { cx: 200, cy: 150, r: 120, fill: '#ffb85a', opacity: 0.45, filter: 'url(#blr)', id: 'dglow' }, diya);
    svgEl('path', { d: 'M40 230 Q200 360 360 230 Q330 214 300 222 Q200 250 100 222 Q70 214 40 230 Z', fill: '#a8742c', stroke: '#5a3a12', 'stroke-width': 4 }, diya);
    svgEl('path', { d: 'M90 236 Q200 300 310 236', fill: 'none', stroke: '#f3d28a', 'stroke-width': 4, opacity: 0.7 }, diya);
    svgEl('path', { d: 'M200 120 C 228 160 230 196 200 222 C 170 196 172 160 200 120 Z', fill: 'url(#flm)', id: 'flame' }, diya);
  }
  // split text into grapheme spans (Devanagari-safe)
  function graphemes(sel) {
    $$(sel).forEach((el) => {
      const seg = new Intl.Segmenter('hi', { granularity: 'grapheme' });
      const txt = el.textContent;
      el.textContent = '';
      for (const { segment } of seg.segment(txt)) {
        const s = document.createElement('span');
        s.className = 'gr';
        s.textContent = segment;
        s.style.opacity = '0';
        el.appendChild(s);
      }
    });
  }

  /* ---------- timeline helpers ---------- */
  function Katha(tl) {
    const K = {};
    const IN = {
      up: [{ opacity: 0, y: 34 }, { opacity: 1, y: 0, duration: 0.38, ease: 'power3.out' }],
      fade: [{ opacity: 0 }, { opacity: 1, duration: 0.3, ease: 'power1.out' }],
      pop: [{ opacity: 0, scale: 0.6 }, { opacity: 1, scale: 1, duration: 0.42, ease: 'back.out(2)' }],
      slam: [{ opacity: 0, scale: 1.45 }, { opacity: 1, scale: 1, duration: 0.3, ease: 'power4.out' }],
      left: [{ opacity: 0, x: -70 }, { opacity: 1, x: 0, duration: 0.4, ease: 'power3.out' }],
      right: [{ opacity: 0, x: 70 }, { opacity: 1, x: 0, duration: 0.4, ease: 'power3.out' }],
      down: [{ opacity: 0, y: -40 }, { opacity: 1, y: 0, duration: 0.38, ease: 'power3.out' }],
    };
    K.in = (sel, t, kind = 'up', extra = {}) => {
      const [a, b] = IN[kind];
      return tl.fromTo(sel, { ...a }, { ...b, ...extra, immediateRender: false }, t);
    };
    K.out = (sel, t, d = 0.22) => tl.to(sel, { opacity: 0, duration: d, ease: 'power1.in' }, t);
    K.set = (sel, t, v) => tl.set(sel, v, t);
    // scene window: fade in at t0, out at t1, slow camera push on its .cam
    K.scene = (sel, t0, t1, o = {}) => {
      const f = o.fade ?? 0.18;
      tl.fromTo(sel, { opacity: 0 }, { opacity: 1, duration: f, ease: 'none', immediateRender: false }, t0);
      if (t1 != null) tl.to(sel, { opacity: 0, duration: f, ease: 'none' }, t1 - f);
      const cam = $(sel + ' > .cam');
      if (cam && o.push !== 0) tl.fromTo(cam, { scale: 1 }, { scale: 1 + (o.push ?? 0.035), duration: (t1 ?? t0 + 6) - t0, ease: 'none', immediateRender: false }, t0);
    };
    K.world = (name, t, d = 0.25) => ['#navy', '#parch', '#rosew'].forEach((s) => tl.to(s, { opacity: s === '#' + name ? 1 : 0, duration: d, ease: 'none' }, t));
    // headline: small line, then big line
    K.head = (sel, t, t2 = null, t3 = null) => {
      K.in(sel + ' .s', t, 'up');
      K.in(sel + ' .b, ' + sel + ' .bi', t2 ?? t + 0.14, 'slam');
      if ($(sel + ' .sub')) K.in(sel + ' .sub', t3 ?? (t2 ?? t) + 0.3, 'fade');
    };
    K.card = (sel, t, rot = -2, from = 'up') => {
      const y0 = from === 'up' ? 160 : from === 'down' ? -160 : 0;
      const x0 = from === 'left' ? -260 : from === 'right' ? 260 : 0;
      return tl.fromTo(sel, { opacity: 0, x: x0, y: y0, rotation: rot - 7, scale: 0.94 }, { opacity: 1, x: 0, y: 0, rotation: rot, scale: 1, duration: 0.55, ease: 'back.out(1.3)', immediateRender: false }, t);
    };
    K.type = (sel, t, dur) => {
      const g = $$(sel + ' .gr');
      if (g.length) tl.to(g, { opacity: 1, duration: 0.05, stagger: dur / g.length, ease: 'none' }, t);
    };
    K.lit = (sel, t, color = '#8c5363') => tl.to(sel, { color, duration: 0.18, ease: 'power1.out' }, t);
    K.count = (sel, t, from, to, dur, fmt = (v) => Math.round(v)) => {
      const el = $(sel);
      const o = { v: from };
      el.textContent = fmt(from);
      tl.to(o, { v: to, duration: dur, ease: 'power2.out', onUpdate: () => (el.textContent = fmt(o.v)) }, t);
    };
    K.draw = (sel, t, dur = 0.5, ease = 'power2.inOut') => {
      $$(sel).forEach((p) => {
        const L = p.getTotalLength ? p.getTotalLength() : 1000;
        p.style.strokeDasharray = `${L} ${L}`;
        p.style.strokeDashoffset = L;
      });
      tl.to(sel, { strokeDashoffset: 0, duration: dur, ease }, t);
    };
    K.beads = (ms, t, dur = 1.2, fromCentre = true) => {
      const arr = ms.beads.slice();
      if (fromCentre) arr.sort((a, b) => Math.abs(a.dataset.u - 0.5) - Math.abs(b.dataset.u - 0.5));
      tl.fromTo(arr, { scale: 0, transformOrigin: '50% 50%' }, { scale: 1, duration: 0.22, ease: 'back.out(3)', stagger: dur / arr.length, immediateRender: true }, t);
    };
    K.pendant = (ms, t) => {
      tl.fromTo(ms.inner, { y: -60, opacity: 0, rotation: 0, svgOrigin: '0 0' }, { y: 0, opacity: 1, duration: 0.45, ease: 'back.out(1.6)', immediateRender: true }, t);
      tl.fromTo(ms.inner, { rotation: 9, svgOrigin: '0 0' }, { rotation: 0, duration: 2.2, ease: 'elastic.out(1, 0.25)', immediateRender: false }, t + 0.2);
    };
    // tick/cross a checkbox option: kind 'x' | 'v'; strike=true draws a line through the text
    K.check = (sel, t, kind = 'x', strike = kind === 'x') => {
      const p = $(sel + ' .' + kind);
      K.draw(p, t, 0.28, 'power2.out');
      tl.set(p, { opacity: 1 }, t);
      const st = $(sel + ' .st');
      if (strike && st) tl.fromTo(st, { scaleX: 0 }, { scaleX: 1, duration: 0.3, ease: 'power2.out', immediateRender: true }, t + 0.1);
    };
    K.stamp = (sel, t, rot = -8) => tl.fromTo(sel, { opacity: 0, scale: 1.7, rotation: rot + 6 }, { opacity: 1, scale: 1, rotation: rot, duration: 0.26, ease: 'power4.in', immediateRender: false }, t);
    K.punch = (sel, t, s = 1.06, d = 0.5) => tl.fromTo(sel, { scale: s }, { scale: 1, duration: d, ease: 'power3.out', immediateRender: false }, t);
    K.flash = (t, d = 0.22, color = '#fff6ea') => {
      tl.set('#flash', { background: color }, t);
      tl.fromTo('#flash', { opacity: 0.75 }, { opacity: 0, duration: d, ease: 'power2.out', immediateRender: false }, t);
    };
    K.twinkle = (sel, total) => {
      $$(sel).forEach((s, i) => tl.fromTo(s, { opacity: 0.15 }, { opacity: 0.95, duration: 0.9 + (i % 4) * 0.35, yoyo: true, repeat: Math.floor(total / (1.8 + (i % 4) * 0.7)), ease: 'sine.inOut', immediateRender: false }, (i * 0.37) % 2));
    };
    K.brand = (t) => { K.in('#brand', t, 'up'); };
    return K;
  }

  window.KathaKit = { buildStars, buildSky, buildPaper, buildGrain, tear, buildMS, buildRing, buildEye, buildDiya, graphemes, Katha, svgEl, rng };
})();
