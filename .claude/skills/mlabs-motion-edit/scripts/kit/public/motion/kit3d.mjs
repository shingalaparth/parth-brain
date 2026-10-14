// MLabs motion kit 3D (Edits 4-10): glossy honey/ink props on a light wall + a cue engine.
// Every frame is a pure function of HyperFrames time. A reel lists "cues" (prop, window, rest
// position, enter/exit style); the stage poses them, renders with sub-frame motion blur on fast
// beats, and fades/blurs the canvas when props enter alone.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { glyph, coinFace, glowSprite, cardFace } from './textures.mjs';

export { THREE };
export const W = 1080;
export const H = 1920;
export const FOV = 30;
export const CAM_Z = 20;
export const PX = H / (2 * CAM_Z * Math.tan((FOV / 2) * Math.PI / 180)); // pixels per world unit at z = 0
export const INK = 0x121212;
export const HONEY = 0xfacc15;
export const RED = 0xff5a4e;

// ---------- math ----------
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const seg = (t, a, b) => clamp((t - a) / (b - a));
export const lerp = (a, b, k) => a + (b - a) * k;
export const expoOut = (x) => (x >= 1 ? 1 : 1 - Math.pow(2, -10 * x));
export const cubicIn = (x) => x * x * x;
export const cubicOut = (x) => 1 - Math.pow(1 - x, 3);
export const cubicInOut = (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
export const backOut = (x, s = 1.70158) => 1 + (s + 1) * Math.pow(x - 1, 3) + s * Math.pow(x - 1, 2);
export const damp = (u, k, w) => Math.exp(-k * u) * Math.cos(w * u);
export const wx = (px) => (px - W / 2) / PX;
export const wy = (py) => (H / 2 - py) / PX;
export const V = (px, py, z = 0) => new THREE.Vector3(wx(px), wy(py), z);
export const vlerp = (a, b, k) => new THREE.Vector3(lerp(a.x, b.x, k), lerp(a.y, b.y, k), lerp(a.z, b.z, k));
export function lcg(seed) {
  let s = seed >>> 0;
  return () => {
    s = (s * 1664525 + 1013904223) >>> 0;
    return s / 4294967296;
  };
}
export const hash = (i) => {
  const x = Math.sin(i * 127.1 + 311.7) * 43758.5453;
  return x - Math.floor(x);
};
// falls with gravity from `from` to `to` in `dur`, then a small damped bounce
export function drop(t, t0, dur, from, to) {
  const k = cubicIn(seg(t, t0, t0 + dur));
  const p = vlerp(from, to, k);
  if (t > t0 + dur) p.y += 0.16 * Math.exp(-9 * (t - t0 - dur)) * Math.abs(Math.sin(18 * (t - t0 - dur)));
  return p;
}

// ---------- materials ----------
export const inkMat = () => new THREE.MeshPhysicalMaterial({ color: INK, roughness: 0.26, metalness: 0.05, clearcoat: 1, clearcoatRoughness: 0.06 });
export const honeyMat = () => new THREE.MeshPhysicalMaterial({ color: HONEY, roughness: 0.3, metalness: 0, clearcoat: 0.8, clearcoatRoughness: 0.12 });
export const creamMat = () => new THREE.MeshPhysicalMaterial({ color: 0xf7f2e4, roughness: 0.45, clearcoat: 0.5, clearcoatRoughness: 0.2 });
export const whiteMat = () => new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: 0.35, clearcoat: 0.7, clearcoatRoughness: 0.15 });
export const redMat = () => new THREE.MeshPhysicalMaterial({ color: RED, roughness: 0.3, clearcoat: 0.9, clearcoatRoughness: 0.1 });
export const steelMat = () => new THREE.MeshStandardMaterial({ color: 0xb9b9b9, metalness: 0.9, roughness: 0.28 });
export function texFrom(canvasEl) {
  const tex = new THREE.CanvasTexture(canvasEl);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  return tex;
}
export function shadowed(obj, on = true) {
  obj.traverse((o) => {
    if (o.isMesh) o.castShadow = on;
  });
  return obj;
}
export function decal(kind, size, fg = '#131313', bg = '#facc15') {
  const m = new THREE.Mesh(new THREE.PlaneGeometry(size, size), new THREE.MeshBasicMaterial({ map: texFrom(glyph(kind, fg, bg)), transparent: true, depthWrite: false }));
  m.castShadow = false;
  return m;
}
export function roundedRectShape(w, h, r) {
  const s = new THREE.Shape();
  const x = -w / 2;
  const y = -h / 2;
  s.moveTo(x + r, y);
  s.lineTo(x + w - r, y);
  s.quadraticCurveTo(x + w, y, x + w, y + r);
  s.lineTo(x + w, y + h - r);
  s.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
  s.lineTo(x + r, y + h);
  s.quadraticCurveTo(x, y + h, x, y + h - r);
  s.lineTo(x, y + r);
  s.quadraticCurveTo(x, y, x + r, y);
  return s;
}
function canvas2d(w, h) {
  const c = document.createElement('canvas');
  c.width = w;
  c.height = h;
  return [c, c.getContext('2d')];
}
export function rr(ctx, x, y, w, h, r) {
  ctx.beginPath();
  ctx.moveTo(x + r, y);
  ctx.arcTo(x + w, y, x + w, y + h, r);
  ctx.arcTo(x + w, y + h, x, y + h, r);
  ctx.arcTo(x, y + h, x, y, r);
  ctx.arcTo(x, y, x + w, y, r);
  ctx.closePath();
}

// ---------- props ----------
export function buildBox(decalKind = 'hexlogo') {
  const g = new THREE.Group();
  g.add(new THREE.Mesh(new RoundedBoxGeometry(1.5, 1.2, 1.2, 4, 0.05), new THREE.MeshPhysicalMaterial({ color: 0xf2bf2a, roughness: 0.55, clearcoat: 0.25, clearcoatRoughness: 0.4 })));
  const tapeMat = new THREE.MeshPhysicalMaterial({ color: INK, roughness: 0.3, clearcoat: 0.8 });
  const top = new THREE.Mesh(new THREE.BoxGeometry(0.3, 0.02, 1.215), tapeMat);
  top.position.y = 0.6;
  const front = new THREE.Mesh(new THREE.BoxGeometry(0.3, 0.5, 0.02), tapeMat);
  front.position.set(0, 0.36, 0.6);
  g.add(top, front);
  const d = decal(decalKind, 0.42, '#131313', '#f2bf2a');
  d.position.set(-0.42, -0.22, 0.606);
  g.add(d);
  shadowed(g);
  d.castShadow = false;
  return g;
}

export function buildTile(kind, size = 1.4, yellow = false) {
  const g = new THREE.Group();
  const depth = size * 0.28;
  g.add(new THREE.Mesh(new RoundedBoxGeometry(size, size, depth, 5, size * 0.2), yellow ? honeyMat() : inkMat()));
  const face = decal(kind, size * 0.78, yellow ? '#131313' : '#ffffff', yellow ? '#FACC15' : '#131313');
  face.position.z = depth / 2 + 0.004;
  g.add(face);
  shadowed(g);
  face.castShadow = false;
  return g;
}

export function buildQuestion(mat = inkMat) {
  const g = new THREE.Group();
  const pts = [[-0.62, 0.8], [-0.52, 1.18], [-0.14, 1.42], [0.3, 1.38], [0.6, 1.08], [0.6, 0.7], [0.32, 0.42], [0.06, 0.2], [0, -0.06], [0, -0.32]];
  const curve = new THREE.CatmullRomCurve3(pts.map(([x, y]) => new THREE.Vector3(x, y, 0)));
  const r = 0.21;
  g.add(new THREE.Mesh(new THREE.TubeGeometry(curve, 160, r, 36, false), mat()));
  for (const p of [pts[0], pts[pts.length - 1]]) {
    const cap = new THREE.Mesh(new THREE.SphereGeometry(r, 36, 18), mat());
    cap.position.set(p[0], p[1], 0);
    g.add(cap);
  }
  const dot = new THREE.Mesh(new THREE.SphereGeometry(0.27, 40, 20), honeyMat());
  dot.position.set(0, -0.92, 0);
  g.add(dot);
  g.children.forEach((c) => (c.position.y -= 0.25));
  shadowed(g);
  return g;
}

// hexagonal honeycomb cell, face to camera. kind = glyph on the face (or null)
// flat-top hexagon (vertices at 0°, 60°, ...): comb neighbours sit at 30° + 60°·k, sqrt(3)·r away
export function buildHexCell(kind = null, style = 'honey', r = 1) {
  const g = new THREE.Group();
  const shape = new THREE.Shape();
  const r0 = r * 0.9;
  for (let i = 0; i < 6; i++) {
    const a = (i * Math.PI) / 3;
    if (i) shape.lineTo(r0 * Math.cos(a), r0 * Math.sin(a));
    else shape.moveTo(r0 * Math.cos(a), r0 * Math.sin(a));
  }
  shape.closePath();
  const depth = 0.3 * r;
  const bt = 0.07 * r;
  const geo = new THREE.ExtrudeGeometry(shape, { depth, bevelEnabled: true, bevelThickness: bt, bevelSize: 0.08 * r, bevelSegments: 4 });
  geo.translate(0, 0, -depth / 2);
  const mat = style === 'ink' ? inkMat() : style === 'cream' ? creamMat() : style === 'red' ? redMat() : honeyMat();
  const prism = new THREE.Mesh(geo, mat);
  g.add(prism);
  if (kind) {
    const fg = style === 'ink' || style === 'red' ? '#ffffff' : '#131313';
    const bg = style === 'ink' ? '#131313' : style === 'red' ? '#ff5a4e' : '#facc15';
    const d = decal(kind, r * 1.0, style === 'ink' ? '#facc15' : fg, bg);
    d.position.z = depth / 2 + bt + 0.006;
    g.add(d);
  }
  shadowed(g);
  g.userData = { prism, mat };
  return g;
}

export function buildCoin() {
  const faceMat = new THREE.MeshPhysicalMaterial({ map: texFrom(coinFace()), metalness: 0.55, roughness: 0.3, clearcoat: 0.6 });
  const sideMat = new THREE.MeshPhysicalMaterial({ color: 0xd9a520, metalness: 0.7, roughness: 0.3 });
  const m = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.5, 0.09, 40), [sideMat, faceMat, faceMat]);
  m.rotation.x = Math.PI / 2;
  const g = new THREE.Group();
  g.add(m);
  shadowed(g);
  return g;
}

// InstancedMesh of ₹ coins thrown out of a point (closed-form ballistic, deterministic)
export function buildCoinBurst(n = 70, seed = 3, { vx = 15, vy0 = 8, vy1 = 19 } = {}) {
  const faceMat = new THREE.MeshPhysicalMaterial({ map: texFrom(coinFace()), metalness: 0.55, roughness: 0.3, clearcoat: 0.6 });
  const sideMat = new THREE.MeshPhysicalMaterial({ color: 0xd9a520, metalness: 0.7, roughness: 0.3 });
  const geo = new THREE.CylinderGeometry(0.34, 0.34, 0.06, 32);
  const mesh = new THREE.InstancedMesh(geo, [sideMat, faceMat, faceMat], n);
  mesh.castShadow = true;
  mesh.frustumCulled = false;
  const r = lcg(seed);
  const P = [];
  for (let i = 0; i < n; i++) {
    P.push({ vx: (r() - 0.5) * vx, vy: vy0 + r() * (vy1 - vy0), vz: (r() - 0.2) * 6, sx: (r() - 0.5) * 18, sy: (r() - 0.5) * 18, d: r() * 0.12, s: 0.7 + r() * 0.6 });
  }
  const m4 = new THREE.Matrix4();
  const q = new THREE.Quaternion();
  const e = new THREE.Euler();
  const pos = new THREE.Vector3();
  const sc = new THREE.Vector3();
  mesh.userData.at = (t, t0, src, g = 22) => {
    P.forEach((p, i) => {
      const age = t - t0 - p.d;
      if (age < 0) {
        sc.setScalar(0.0001);
        pos.copy(src);
      } else {
        pos.set(src.x + p.vx * age, src.y + p.vy * age - 0.5 * g * age * age, src.z + p.vz * age);
        sc.setScalar(p.s * Math.min(1, age * 8));
      }
      e.set(Math.PI / 2 + p.sx * Math.max(0, age), p.sy * Math.max(0, age), 0);
      q.setFromEuler(e);
      m4.compose(pos, q, sc);
      mesh.setMatrixAt(i, m4);
    });
    mesh.instanceMatrix.needsUpdate = true;
  };
  return mesh;
}

// smartphone; paint(ctx, t, w, h) draws the screen each frame (deterministic in t)
export function buildPhone(paint, { w = 3.2, h = 6.6, texW = 620, texH = 1290 } = {}) {
  const g = new THREE.Group();
  const body = new THREE.Mesh(new RoundedBoxGeometry(w, h, 0.34, 6, 0.42), inkMat());
  g.add(body);
  const bezel = new THREE.Mesh(new THREE.ShapeGeometry(roundedRectShape(w - 0.12, h - 0.12, 0.36), 12), new THREE.MeshPhysicalMaterial({ color: 0x050505, roughness: 0.1, clearcoat: 1 }));
  bezel.position.z = 0.172;
  g.add(bezel);
  const [c, ctx] = canvas2d(texW, texH);
  const tex = texFrom(c);
  const sw = w - 0.3;
  const sh = h - 0.3;
  const sgeo = new THREE.ShapeGeometry(roundedRectShape(sw, sh, 0.3), 16);
  const pos = sgeo.attributes.position;
  const uv = sgeo.attributes.uv;
  for (let i = 0; i < pos.count; i++) uv.setXY(i, (pos.getX(i) + sw / 2) / sw, (pos.getY(i) + sh / 2) / sh);
  const screen = new THREE.Mesh(sgeo, new THREE.MeshBasicMaterial({ map: tex, toneMapped: false }));
  screen.position.z = 0.176;
  g.add(screen);
  const glare = new THREE.Mesh(new THREE.PlaneGeometry(sw, sh), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.06, depthWrite: false }));
  glare.position.z = 0.18;
  glare.scale.set(0.5, 1, 1);
  glare.position.x = -sw * 0.22;
  g.add(glare);
  for (const [y, hh] of [[1.5, 0.6], [0.7, 0.9]]) {
    const btn = new THREE.Mesh(new RoundedBoxGeometry(0.08, hh, 0.12, 2, 0.03), inkMat());
    btn.position.set(w / 2 + 0.02, y, 0);
    g.add(btn);
  }
  shadowed(g);
  screen.castShadow = false;
  glare.castShadow = false;
  let last = -1;
  g.userData = {
    paint: (t) => {
      if (Math.abs(t - last) < 1e-5) return;
      last = t;
      ctx.clearRect(0, 0, texW, texH);
      paint(ctx, t, texW, texH);
      tex.needsUpdate = true;
    },
    canvas: c,
  };
  return g;
}

export function buildGift() {
  const g = new THREE.Group();
  const boxMat = honeyMat();
  const ribMat = inkMat();
  const body = new THREE.Mesh(new RoundedBoxGeometry(2.2, 1.7, 2.2, 4, 0.08), boxMat);
  body.position.y = 0.85;
  g.add(body);
  const inner = new THREE.Mesh(new THREE.PlaneGeometry(2.0, 2.0), new THREE.MeshStandardMaterial({ color: 0x8a6a00, roughness: 0.8 }));
  inner.rotation.x = -Math.PI / 2;
  inner.position.y = 1.705;
  g.add(inner);
  const r1 = new THREE.Mesh(new THREE.BoxGeometry(0.36, 1.72, 2.24), ribMat);
  r1.position.y = 0.85;
  const r2 = new THREE.Mesh(new THREE.BoxGeometry(2.24, 1.72, 0.36), ribMat);
  r2.position.y = 0.85;
  g.add(r1, r2);
  const lid = new THREE.Group();
  const lidBox = new THREE.Mesh(new RoundedBoxGeometry(2.42, 0.46, 2.42, 4, 0.08), boxMat);
  lid.add(lidBox);
  const l1 = new THREE.Mesh(new THREE.BoxGeometry(0.38, 0.48, 2.46), ribMat);
  const l2 = new THREE.Mesh(new THREE.BoxGeometry(2.46, 0.48, 0.38), ribMat);
  lid.add(l1, l2);
  for (const s of [-1, 1]) {
    const loop = new THREE.Mesh(new THREE.TorusGeometry(0.38, 0.12, 16, 40), ribMat);
    loop.position.set(s * 0.36, 0.42, 0);
    loop.rotation.set(0, 0, s * 0.5);
    loop.scale.set(1, 0.75, 1);
    lid.add(loop);
  }
  const knot = new THREE.Mesh(new THREE.SphereGeometry(0.17, 20, 12), ribMat);
  knot.position.y = 0.3;
  lid.add(knot);
  lid.position.y = 1.9;
  g.add(lid);
  const glow = new THREE.Sprite(new THREE.SpriteMaterial({ map: texFrom(glowSprite()), transparent: true, depthWrite: false, opacity: 0 }));
  glow.scale.set(7, 7, 1);
  glow.position.y = 2.2;
  g.add(glow);
  shadowed(g);
  g.userData = { lid, glow, top: 1.9 };
  return g;
}

export function buildCup() {
  const g = new THREE.Group();
  const prof = [[0.001, 0], [0.62, 0], [0.72, 0.1], [0.86, 1.2], [0.9, 1.42], [0.84, 1.42], [0.78, 1.25], [0.001, 1.25]];
  const cup = new THREE.Mesh(new THREE.LatheGeometry(prof.map(([x, y]) => new THREE.Vector2(x, y)), 64), honeyMat());
  g.add(cup);
  const sleeve = new THREE.Mesh(new THREE.CylinderGeometry(0.85, 0.77, 0.5, 64, 1, true), inkMat());
  sleeve.position.y = 0.62;
  g.add(sleeve);
  const coffee = new THREE.Mesh(new THREE.CircleGeometry(0.8, 48), new THREE.MeshPhysicalMaterial({ color: 0x5a3417, roughness: 0.25, clearcoat: 1 }));
  coffee.rotation.x = -Math.PI / 2;
  coffee.position.y = 1.3;
  g.add(coffee);
  const art = new THREE.Mesh(new THREE.CircleGeometry(0.3, 32), new THREE.MeshPhysicalMaterial({ color: 0xf3e2c0, roughness: 0.4 }));
  art.rotation.x = -Math.PI / 2;
  art.position.y = 1.305;
  art.scale.set(1, 1.3, 1);
  g.add(art);
  const handle = new THREE.Mesh(new THREE.TorusGeometry(0.36, 0.1, 16, 40, Math.PI * 1.2), honeyMat());
  handle.position.set(0.92, 0.72, 0);
  handle.rotation.z = -Math.PI * 0.6;
  g.add(handle);
  const saucer = new THREE.Mesh(new THREE.CylinderGeometry(1.45, 1.2, 0.14, 64), whiteMat());
  saucer.position.y = -0.07;
  g.add(saucer);
  const [sc, sctx] = canvas2d(128, 128);
  const sg = sctx.createRadialGradient(64, 64, 0, 64, 64, 64);
  sg.addColorStop(0, 'rgba(255,255,255,0.9)');
  sg.addColorStop(0.5, 'rgba(255,255,255,0.35)');
  sg.addColorStop(1, 'rgba(255,255,255,0)');
  sctx.fillStyle = sg;
  sctx.fillRect(0, 0, 128, 128);
  const glowTex = texFrom(sc);
  const steam = [];
  for (let i = 0; i < 6; i++) {
    const s = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, color: 0xffffff, transparent: true, depthWrite: false, opacity: 0 }));
    g.add(s);
    steam.push(s);
  }
  shadowed(g);
  g.userData = {
    steam: (t) => {
      steam.forEach((s, i) => {
        const u = ((t * 0.55 + i / steam.length) % 1);
        s.position.set(0.25 * Math.sin(u * 7 + i * 2.1) + (i % 2 ? 0.2 : -0.2), 1.5 + u * 2.4, 0.1);
        s.scale.setScalar(0.5 + u * 1.3);
        s.material.opacity = 0.3 * Math.sin(Math.PI * u);
      });
    },
  };
  return g;
}

// map pin, tip at the local origin
export function buildPin(body = 'honey') {
  const g = new THREE.Group();
  const prof = [];
  for (let i = 0; i <= 24; i++) {
    const a = -Math.PI / 2 + (i / 24) * Math.PI;
    prof.push(new THREE.Vector2(Math.max(0.001, 0.62 * Math.cos(a)), 1.55 + 0.62 * Math.sin(a)));
  }
  const tipProf = [new THREE.Vector2(0.001, 0), new THREE.Vector2(0.18, 0.4), new THREE.Vector2(0.45, 1.0), new THREE.Vector2(0.6, 1.4), ...prof.filter((p) => p.y > 1.4)];
  const pin = new THREE.Mesh(new THREE.LatheGeometry(tipProf, 64), body === 'ink' ? inkMat() : body === 'red' ? redMat() : honeyMat());
  g.add(pin);
  const dot = new THREE.Mesh(new THREE.SphereGeometry(0.25, 32, 16), body === 'honey' ? inkMat() : whiteMat());
  dot.position.set(0, 1.62, 0.5);
  dot.scale.set(1, 1, 0.5);
  g.add(dot);
  shadowed(g);
  return g;
}

export function buildPencil() {
  const g = new THREE.Group();
  const body = new THREE.Mesh(new THREE.CylinderGeometry(0.26, 0.26, 3.4, 6), honeyMat());
  g.add(body);
  const wood = new THREE.Mesh(new THREE.ConeGeometry(0.26, 0.62, 6), new THREE.MeshStandardMaterial({ color: 0xe8c9a0, roughness: 0.7 }));
  wood.rotation.x = Math.PI;
  wood.position.y = -2.01;
  g.add(wood);
  const lead = new THREE.Mesh(new THREE.ConeGeometry(0.085, 0.2, 12), inkMat());
  lead.rotation.x = Math.PI;
  lead.position.y = -2.23;
  g.add(lead);
  const ferrule = new THREE.Mesh(new THREE.CylinderGeometry(0.27, 0.27, 0.36, 24), steelMat());
  ferrule.position.y = 1.88;
  g.add(ferrule);
  const eraser = new THREE.Mesh(new THREE.CylinderGeometry(0.26, 0.26, 0.34, 24), new THREE.MeshPhysicalMaterial({ color: 0xff8a80, roughness: 0.6 }));
  eraser.position.y = 2.22;
  g.add(eraser);
  shadowed(g);
  return g;
}

export function buildPaper(lines = 5) {
  const g = new THREE.Group();
  const card = new THREE.Mesh(new RoundedBoxGeometry(3.2, 4.0, 0.08, 3, 0.03), whiteMat());
  g.add(card);
  const [c, ctx] = canvas2d(512, 640);
  ctx.fillStyle = '#ffffff';
  ctx.fillRect(0, 0, 512, 640);
  ctx.fillStyle = '#d9d2c2';
  for (let i = 0; i < lines; i++) {
    rr(ctx, 60, 110 + i * 92, i === 0 ? 300 : 392 - (i % 3) * 60, 26, 13);
    ctx.fill();
  }
  const face = new THREE.Mesh(new THREE.PlaneGeometry(3.1, 3.9), new THREE.MeshBasicMaterial({ map: texFrom(c), toneMapped: false }));
  face.position.z = 0.045;
  g.add(face);
  shadowed(g);
  face.castShadow = false;
  return g;
}

export function buildTruck() {
  const g = new THREE.Group();
  const cargo = new THREE.Mesh(new RoundedBoxGeometry(2.6, 1.7, 1.5, 4, 0.1), honeyMat());
  cargo.position.set(-0.55, 1.25, 0);
  g.add(cargo);
  const cab = new THREE.Mesh(new RoundedBoxGeometry(1.2, 1.3, 1.45, 4, 0.18), inkMat());
  cab.position.set(1.4, 1.05, 0);
  g.add(cab);
  const win = new THREE.Mesh(new RoundedBoxGeometry(0.62, 0.5, 1.47, 2, 0.08), new THREE.MeshPhysicalMaterial({ color: 0x9fb8c8, roughness: 0.05, clearcoat: 1 }));
  win.position.set(1.62, 1.33, 0);
  g.add(win);
  const d = decal('hexlogo', 0.9, '#131313', '#facc15');
  d.position.set(-0.55, 1.25, 0.76);
  g.add(d);
  const wheels = [];
  for (const x of [-1.25, 0.2, 1.45]) {
    for (const z of [-0.62, 0.62]) {
      const wgrp = new THREE.Group();
      const tyre = new THREE.Mesh(new THREE.CylinderGeometry(0.36, 0.36, 0.3, 28), inkMat());
      tyre.rotation.x = Math.PI / 2;
      const hub = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.16, 0.32, 16), steelMat());
      hub.rotation.x = Math.PI / 2;
      wgrp.add(tyre, hub);
      wgrp.position.set(x, 0.36, z);
      g.add(wgrp);
      wheels.push(wgrp);
    }
  }
  shadowed(g);
  d.castShadow = false;
  g.userData = { wheels };
  return g;
}

export function buildBulb() {
  const g = new THREE.Group();
  const glassProf = [[0.001, 1.6], [0.45, 1.55], [0.8, 1.3], [0.95, 0.9], [0.93, 0.48], [0.78, 0.12], [0.55, -0.22], [0.44, -0.52], [0.43, -0.72]];
  const glassMat = new THREE.MeshPhysicalMaterial({ color: 0xffffff, transparent: true, opacity: 0.28, roughness: 0.04, clearcoat: 1, side: THREE.DoubleSide, depthWrite: false, emissive: 0xffd54a, emissiveIntensity: 0 });
  const glass = new THREE.Mesh(new THREE.LatheGeometry(glassProf.map(([x, y]) => new THREE.Vector2(x, y)), 72), glassMat);
  g.add(glass);
  const baseProf = [[0.43, -0.7]];
  for (let i = 0; i < 6; i++) baseProf.push([0.47, -0.76 - i * 0.11], [0.43, -0.81 - i * 0.11]);
  baseProf.push([0.38, -1.42], [0.18, -1.55], [0.001, -1.58]);
  g.add(new THREE.Mesh(new THREE.LatheGeometry(baseProf.map(([x, y]) => new THREE.Vector2(x, y)), 64), new THREE.MeshStandardMaterial({ color: 0x2b2b2b, metalness: 0.85, roughness: 0.32 })));
  const collar = new THREE.Mesh(new THREE.TorusGeometry(0.45, 0.05, 16, 64), honeyMat());
  collar.rotation.x = Math.PI / 2;
  collar.position.y = -0.72;
  g.add(collar);
  const filMat = new THREE.MeshBasicMaterial({ color: 0x6a6a6a, toneMapped: false });
  const curve = new THREE.CatmullRomCurve3([[-0.22, -0.5], [-0.24, 0.35], [-0.12, 0.55], [0, 0.38], [0.12, 0.55], [0.24, 0.35], [0.22, -0.5]].map(([x, y]) => new THREE.Vector3(x, y, 0)));
  const fil = new THREE.Mesh(new THREE.TubeGeometry(curve, 96, 0.022, 10, false), filMat);
  g.add(fil);
  const glow = new THREE.Sprite(new THREE.SpriteMaterial({ map: texFrom(glowSprite()), transparent: true, depthWrite: false, opacity: 0 }));
  glow.scale.set(6.5, 6.5, 1);
  glow.position.y = 0.6;
  g.add(glow);
  shadowed(g);
  glass.castShadow = false;
  fil.castShadow = false;
  g.userData = {
    light: (k) => {
      glassMat.emissiveIntensity = 1.4 * k;
      filMat.color.setRGB(lerp(0.42, 1, k), lerp(0.42, 0.85, k), lerp(0.42, 0.35, k));
      glow.material.opacity = 0.9 * k;
    },
  };
  return g;
}

// stopwatch; hand angle via userData.set(turns)
export function buildClock() {
  const g = new THREE.Group();
  const rim = new THREE.Mesh(new THREE.TorusGeometry(1.25, 0.22, 24, 64), honeyMat());
  g.add(rim);
  const back = new THREE.Mesh(new THREE.CylinderGeometry(1.3, 1.3, 0.3, 64), honeyMat());
  back.rotation.x = Math.PI / 2;
  back.position.z = -0.12;
  g.add(back);
  const [c, ctx] = canvas2d(512, 512);
  ctx.fillStyle = '#fbf8f0';
  ctx.beginPath();
  ctx.arc(256, 256, 256, 0, Math.PI * 2);
  ctx.fill();
  ctx.strokeStyle = '#131313';
  for (let i = 0; i < 60; i++) {
    const a = (i / 60) * Math.PI * 2;
    const r0 = i % 5 ? 214 : 190;
    ctx.lineWidth = i % 5 ? 4 : 10;
    ctx.beginPath();
    ctx.moveTo(256 + r0 * Math.cos(a), 256 + r0 * Math.sin(a));
    ctx.lineTo(256 + 236 * Math.cos(a), 256 + 236 * Math.sin(a));
    ctx.stroke();
  }
  const face = new THREE.Mesh(new THREE.CircleGeometry(1.2, 64), new THREE.MeshBasicMaterial({ map: texFrom(c), toneMapped: false }));
  face.position.z = 0.04;
  g.add(face);
  const hand = new THREE.Group();
  const hm = new THREE.Mesh(new RoundedBoxGeometry(0.1, 0.95, 0.06, 2, 0.03), new THREE.MeshPhysicalMaterial({ color: RED, roughness: 0.3, clearcoat: 1 }));
  hm.position.y = 0.42;
  hand.add(hm);
  const hub = new THREE.Mesh(new THREE.CylinderGeometry(0.1, 0.1, 0.1, 20), inkMat());
  hub.rotation.x = Math.PI / 2;
  hand.add(hub);
  hand.position.z = 0.1;
  g.add(hand);
  const stem = new THREE.Mesh(new THREE.CylinderGeometry(0.14, 0.14, 0.4, 20), inkMat());
  stem.position.y = 1.6;
  g.add(stem);
  const btn = new THREE.Mesh(new RoundedBoxGeometry(0.6, 0.24, 0.3, 3, 0.08), inkMat());
  btn.position.y = 1.85;
  g.add(btn);
  shadowed(g);
  face.castShadow = false;
  g.userData = { set: (turns) => (hand.rotation.z = -turns * Math.PI * 2) };
  return g;
}

// wall calendar; paint(ctx, t) draws the slot grid each frame
export function buildCalendar(paint) {
  const g = new THREE.Group();
  const body = new THREE.Mesh(new RoundedBoxGeometry(3.6, 3.6, 0.3, 4, 0.18), whiteMat());
  g.add(body);
  const head = new THREE.Mesh(new RoundedBoxGeometry(3.6, 0.8, 0.34, 4, 0.18), honeyMat());
  head.position.y = 1.4;
  g.add(head);
  for (const x of [-1, 1]) {
    const ring = new THREE.Mesh(new THREE.TorusGeometry(0.18, 0.06, 12, 32), inkMat());
    ring.position.set(x, 1.85, 0.12);
    g.add(ring);
  }
  const [c, ctx] = canvas2d(512, 400);
  const tex = texFrom(c);
  const face = new THREE.Mesh(new THREE.PlaneGeometry(3.3, 2.58), new THREE.MeshBasicMaterial({ map: tex, toneMapped: false }));
  face.position.set(0, -0.32, 0.16);
  g.add(face);
  shadowed(g);
  face.castShadow = false;
  let last = -1;
  g.userData = {
    paint: (t) => {
      if (Math.abs(t - last) < 1e-5) return;
      last = t;
      ctx.clearRect(0, 0, 512, 400);
      ctx.fillStyle = '#ffffff';
      ctx.fillRect(0, 0, 512, 400);
      paint(ctx, t, 512, 400);
      tex.needsUpdate = true;
    },
  };
  return g;
}

export function buildFunnel() {
  const g = new THREE.Group();
  const prof = [[2.3, 2.2], [2.15, 2.0], [0.55, 0.2], [0.42, -0.1], [0.42, -1.2]];
  const outer = new THREE.Mesh(new THREE.LatheGeometry(prof.map(([x, y]) => new THREE.Vector2(x, y)), 64), new THREE.MeshPhysicalMaterial({ color: HONEY, roughness: 0.3, clearcoat: 0.8, side: THREE.DoubleSide }));
  g.add(outer);
  const lip = new THREE.Mesh(new THREE.TorusGeometry(2.24, 0.1, 16, 72), inkMat());
  lip.rotation.x = Math.PI / 2;
  lip.position.y = 2.15;
  g.add(lip);
  shadowed(g);
  return g;
}

// shopping bag (for "orders")
export function buildBag() {
  const g = new THREE.Group();
  const body = new THREE.Mesh(new RoundedBoxGeometry(1.7, 2.0, 0.8, 3, 0.06), honeyMat());
  g.add(body);
  const handle = new THREE.Mesh(new THREE.TorusGeometry(0.42, 0.07, 12, 40, Math.PI), inkMat());
  handle.position.y = 1.0;
  g.add(handle);
  const d = decal('hexlogo', 0.8, '#131313', '#facc15');
  d.position.z = 0.41;
  g.add(d);
  shadowed(g);
  d.castShadow = false;
  return g;
}

// ---------- stage ----------
export async function createStage({ out, cues = [], fast = [], shakes = [], pre = null, wallOpacity = 0.2, objects = [] }) {
  const glCanvas = document.createElement('canvas');
  glCanvas.width = W;
  glCanvas.height = H;
  const renderer = new THREE.WebGLRenderer({ canvas: glCanvas, alpha: true, antialias: true, preserveDrawingBuffer: true, premultipliedAlpha: true });
  renderer.setPixelRatio(1);
  renderer.setSize(W, H, false);
  renderer.setClearColor(0x000000, 0);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.NeutralToneMapping;
  renderer.toneMappingExposure = 1.0;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.VSMShadowMap;

  const scene = new THREE.Scene();
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.environmentIntensity = 0.95;
  const camera = new THREE.PerspectiveCamera(FOV, W / H, 0.1, 100);
  camera.position.set(0, 0, CAM_Z);
  const key = new THREE.DirectionalLight(0xfff6e6, 2.4);
  key.position.set(-3.5, 6, 14);
  key.castShadow = true;
  key.shadow.mapSize.set(1024, 1024);
  key.shadow.radius = 14;
  key.shadow.blurSamples = 20;
  key.shadow.bias = -0.0005;
  Object.assign(key.shadow.camera, { left: -9, right: 9, top: 12, bottom: -12, near: 2, far: 40 });
  scene.add(key);
  scene.add(new THREE.HemisphereLight(0xfff8ea, 0x8a7a55, 0.7));
  const wall = new THREE.Mesh(new THREE.PlaneGeometry(40, 60), new THREE.ShadowMaterial({ color: 0x3a2c08, opacity: wallOpacity }));
  wall.position.z = -1.7;
  wall.receiveShadow = true;
  scene.add(wall);

  const all = new Set();
  cues.forEach((c) => all.add(c.obj));
  objects.forEach((o) => all.add(o));
  all.forEach((o) => scene.add(o));
  all.forEach((o) => (o.visible = true));
  renderer.compile(scene, camera);
  renderer.render(scene, camera);
  all.forEach((o) => (o.visible = false));

  // objects shared by several cues: visible if any of their cues is
  const byObj = new Map();
  cues.forEach((c) => {
    if (!byObj.has(c.obj)) byObj.set(c.obj, []);
    byObj.get(c.obj).push(c);
  });

  function poseCue(c, t) {
    const ein = c.ein ?? 0.5;
    const eout = c.eout ?? 0.28;
    const k = seg(t, c.t0, c.t0 + ein);
    const at = typeof c.at === 'function' ? c.at(t) : c.at;
    let p = at.clone();
    let s = c.scale ?? 1;
    const ph = c.phase ?? c.t0 * 1.3;
    let ry = 0;
    switch (c.enter ?? 'fly') {
      case 'drop': {
        const from = at.clone();
        from.y += c.dropH ?? 9;
        p = drop(t, c.t0, ein * 0.7, from, at);
        break;
      }
      case 'fly': {
        const from = c.from ?? at.clone().add(new THREE.Vector3(0, -9, 4));
        const ek = expoOut(k);
        p = vlerp(from, at, ek);
        ry = (1 - ek) * (c.spinIn ?? 2.2);
        break;
      }
      case 'pop':
        s *= Math.max(0.0001, backOut(k, 2));
        ry = (1 - k) * (c.spinIn ?? 1.2);
        break;
      default:
        break;
    }
    const fl = c.float ?? 0.06;
    p.y += fl * Math.sin(t * 1.6 + ph);
    const wob = c.wob ?? 1;
    const r = c.rot ?? [0.15, -0.4, 0];
    const rx = r[0] + 0.03 * wob * Math.sin(t * 1.1 + ph);
    const rz = r[2] + 0.03 * wob * Math.sin(t * 1.3 + ph);
    ry += r[1] + 0.12 * wob * Math.sin(t * 0.8 + ph) + (c.spin ?? 0) * (t - c.t0);
    const e = cubicIn(seg(t, c.t1 - eout, c.t1));
    switch (c.exit ?? 'fall') {
      case 'fall': p.y -= e * 5; break;
      case 'up': p.y += e * 6; break;
      case 'shrink': s *= 1 - e * 0.999; break;
      case 'fly': p = vlerp(p, c.to, e); break;
      case 'left': p.x -= e * 8; break;
      case 'right': p.x += e * 8; break;
      default: break;
    }
    c.obj.position.copy(p);
    c.obj.rotation.set(rx, ry, rz);
    c.obj.scale.setScalar(s);
    if (c.update) c.update(t, c.obj, { k, e, p, s });
  }
  function poseAll(t) {
    if (pre) pre(t);
    byObj.forEach((list, obj) => {
      const c = list.find((q) => t >= q.t0 && t < q.t1);
      obj.visible = !!c;
      if (c) poseCue(c, t);
    });
    let cx = 0;
    let cy = 0;
    shakes.forEach(([t0, amp, dur = 0.5]) => {
      if (t < t0 || t > t0 + dur) return;
      const u = t - t0;
      const env = Math.exp((-5 * u) / dur);
      cx += amp * env * Math.sin(2 * Math.PI * 9 * u);
      cy += amp * 0.7 * env * Math.sin(2 * Math.PI * 7 * u + 1);
    });
    camera.position.set(cx + 0.03 * Math.sin(t * 0.3), cy, CAM_Z);
  }
  function look(t) {
    let blur = Infinity;
    let op = 0;
    let any = false;
    for (const c of cues) {
      if (t < c.t0 || t >= c.t1 || c.ghost) continue;
      any = true;
      const ein = c.ein ?? 0.5;
      const eout = c.eout ?? 0.28;
      const b = (c.focus === false ? 0 : 12 * (1 - seg(t, c.t0, c.t0 + Math.min(0.25, ein)))) + (c.blurOut === false ? 0 : 16 * seg(t, c.t1 - eout, c.t1));
      blur = Math.min(blur, b);
      op = Math.max(op, c.fadeOut === false ? 1 : 1 - seg(t, c.t1 - eout * 0.4, c.t1));
    }
    return any ? { blur, op } : { blur: 0, op: 0 };
  }
  const FAST = [...fast];
  cues.forEach((c) => {
    const ein = c.ein ?? 0.5;
    const eout = c.eout ?? 0.28;
    if ((c.enter ?? 'fly') !== 'none') FAST.push([c.t0 - 0.02, c.t0 + ein + 0.02]);
    if ((c.exit ?? 'fall') !== 'none') FAST.push([c.t1 - eout - 0.02, c.t1]);
  });
  shakes.forEach(([t0, , dur = 0.5]) => FAST.push([t0, t0 + dur * 0.6]));
  const anyVisible = (t) => cues.some((c) => t >= c.t0 && t < c.t1) || objects.some((o) => o.userData.live && o.userData.live(t));
  const SHUTTER = 0.5 / 30;
  const SAMPLES = 6;
  const ctx = out.getContext('2d');
  function renderAt(t) {
    ctx.globalCompositeOperation = 'source-over';
    ctx.globalAlpha = 1;
    ctx.clearRect(0, 0, W, H);
    if (anyVisible(t)) {
      const isFast = FAST.some(([a, b]) => t >= a && t <= b);
      const n = isFast ? SAMPLES : 1;
      if (n > 1) {
        ctx.globalCompositeOperation = 'lighter';
        ctx.globalAlpha = 1 / n;
      }
      for (let i = 0; i < n; i++) {
        const ts = n > 1 ? t - SHUTTER / 2 + (SHUTTER * i) / (n - 1) : t;
        poseAll(ts);
        renderer.render(scene, camera);
        ctx.drawImage(glCanvas, 0, 0);
      }
      ctx.globalCompositeOperation = 'source-over';
      ctx.globalAlpha = 1;
    }
    const lk = look(t);
    const op = Math.max(lk.op, objects.some((o) => o.userData.live && o.userData.live(t)) ? 1 : 0);
    out.style.filter = lk.blur > 0.25 ? `blur(${lk.blur.toFixed(2)}px)` : 'none';
    out.style.opacity = op.toFixed(3);
  }
  const v = new THREE.Vector3();
  function project(p) {
    v.copy(p).project(camera);
    return { x: (v.x * 0.5 + 0.5) * W, y: (-v.y * 0.5 + 0.5) * H };
  }
  return { scene, camera, renderer, renderAt, project };
}
