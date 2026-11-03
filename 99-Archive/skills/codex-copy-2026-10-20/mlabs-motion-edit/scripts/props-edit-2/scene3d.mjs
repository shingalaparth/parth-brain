// Three.js props for "Motion Edit of MLabs 2" (the hiring trap reel).
// Every frame is a pure function of HyperFrames time: sceneAt(t) poses the props,
// renderAt(t) renders (with sub-frame accumulation on fast beats) into the output canvas.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { cardFace, glyph, glowSprite } from './textures.mjs';

const W = 1080;
const H = 1920;
const FOV = 30;
const CAM_Z = 20;
const PX = H / (2 * CAM_Z * Math.tan((FOV / 2) * Math.PI / 180)); // pixels per world unit at z = 0
const INK = 0x121212;
const HONEY = 0xfacc15;
const RED = 0xff5a4e;

// ---------- math helpers ----------
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const seg = (t, a, b) => clamp((t - a) / (b - a));
const lerp = (a, b, k) => a + (b - a) * k;
const expoOut = (x) => (x >= 1 ? 1 : 1 - Math.pow(2, -10 * x));
const cubicIn = (x) => x * x * x;
const cubicInOut = (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
const backOut = (x, s = 1.70158) => 1 + (s + 1) * Math.pow(x - 1, 3) + s * Math.pow(x - 1, 2);
const damp = (u, k, w) => Math.exp(-k * u) * Math.cos(w * u);
const wx = (px) => (px - W / 2) / PX;
const wy = (py) => (H / 2 - py) / PX;
const V = (px, py, z = 0) => new THREE.Vector3(wx(px), wy(py), z);
const vlerp = (a, b, k) => new THREE.Vector3(lerp(a.x, b.x, k), lerp(a.y, b.y, k), lerp(a.z, b.z, k));

function lcg(seed) {
  let s = seed >>> 0;
  return () => {
    s = (s * 1664525 + 1013904223) >>> 0;
    return s / 4294967296;
  };
}

// ---------- materials ----------
function inkMat() {
  return new THREE.MeshPhysicalMaterial({ color: INK, roughness: 0.26, metalness: 0.05, clearcoat: 1, clearcoatRoughness: 0.06 });
}
function honeyMat() {
  return new THREE.MeshPhysicalMaterial({ color: HONEY, roughness: 0.3, metalness: 0, clearcoat: 0.8, clearcoatRoughness: 0.12 });
}
function texFrom(canvasEl) {
  const tex = new THREE.CanvasTexture(canvasEl);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  return tex;
}
function shadowed(obj) {
  obj.traverse((o) => {
    if (o.isMesh) o.castShadow = true;
  });
  return obj;
}

function roundedRectShape(w, h, r, tail = null) {
  const s = new THREE.Shape();
  const x = -w / 2;
  const y = -h / 2;
  s.moveTo(x + r, y);
  if (tail === 'left') {
    s.lineTo(x + r + 0.2, y);
    s.lineTo(x + 0.1, y - 0.5);
    s.lineTo(x + r + 0.75, y);
  }
  if (tail === 'right') {
    s.lineTo(x + w - r - 0.75, y);
    s.lineTo(x + w - 0.1, y - 0.5);
    s.lineTo(x + w - r - 0.2, y);
  }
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

// ---------- props ----------
function buildRocket() {
  const g = new THREE.Group();
  const prof = [[0, 2.1], [0.14, 1.98], [0.3, 1.7], [0.45, 1.25], [0.55, 0.7], [0.58, 0.1], [0.56, -0.5], [0.5, -1.0], [0.42, -1.3], [0.36, -1.42], [0, -1.42]];
  const body = new THREE.Mesh(new THREE.LatheGeometry(prof.map(([x, y]) => new THREE.Vector2(x, y)), 72), inkMat());
  g.add(body);
  const ring = new THREE.Mesh(new THREE.TorusGeometry(0.21, 0.055, 20, 48), honeyMat());
  ring.position.set(0, 0.55, 0.55);
  g.add(ring);
  const glass = new THREE.Mesh(
    new THREE.CircleGeometry(0.2, 48),
    new THREE.MeshPhysicalMaterial({ color: 0x1d2a33, roughness: 0.05, metalness: 0.2, clearcoat: 1 }),
  );
  glass.position.set(0, 0.55, 0.565);
  g.add(glass);
  const finShape = new THREE.Shape();
  finShape.moveTo(0, 0.1);
  finShape.lineTo(0.55, -0.35);
  finShape.quadraticCurveTo(0.72, -0.78, 0.6, -1.05);
  finShape.lineTo(0, -0.62);
  finShape.closePath();
  const finGeo = new THREE.ExtrudeGeometry(finShape, { depth: 0.07, bevelEnabled: true, bevelThickness: 0.025, bevelSize: 0.025, bevelSegments: 3 });
  finGeo.translate(0, 0, -0.035);
  for (const a of [0, Math.PI, -Math.PI / 2, Math.PI / 2]) {
    const holder = new THREE.Group();
    holder.rotation.y = a;
    const fin = new THREE.Mesh(finGeo, honeyMat());
    fin.position.set(0.38, -0.55, 0);
    holder.add(fin);
    g.add(holder);
  }
  const nozzle = new THREE.Mesh(new THREE.CylinderGeometry(0.27, 0.36, 0.26, 40), new THREE.MeshStandardMaterial({ color: 0x3a3a3a, metalness: 0.9, roughness: 0.3 }));
  nozzle.position.y = -1.54;
  g.add(nozzle);
  const flame = new THREE.Group();
  const outer = new THREE.Mesh(new THREE.ConeGeometry(0.3, 1.0, 32, 1, true), new THREE.MeshBasicMaterial({ color: 0xffb21e, transparent: true, opacity: 0.85, depthWrite: false, side: THREE.DoubleSide }));
  outer.rotation.x = Math.PI;
  outer.position.y = -0.5;
  const inner = new THREE.Mesh(new THREE.ConeGeometry(0.16, 0.6, 32), new THREE.MeshBasicMaterial({ color: 0xfff1b8, transparent: true, opacity: 0.95, depthWrite: false }));
  inner.rotation.x = Math.PI;
  inner.position.y = -0.3;
  flame.add(outer, inner);
  flame.position.y = -1.67;
  g.add(flame);
  g.userData.flame = flame;
  shadowed(g);
  outer.castShadow = false;
  inner.castShadow = false;
  g.rotation.order = 'XZY';
  return g;
}

function buildCard() {
  const g = new THREE.Group();
  const w = 3.4;
  const h = 2.15;
  const shape = roundedRectShape(w, h, 0.2);
  const body = new THREE.Mesh(
    new THREE.ExtrudeGeometry(shape, { depth: 0.05, bevelEnabled: true, bevelThickness: 0.02, bevelSize: 0.02, bevelSegments: 3, curveSegments: 16 }),
    new THREE.MeshPhysicalMaterial({ color: 0x0c0c0c, roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.1 }),
  );
  body.geometry.translate(0, 0, -0.025);
  g.add(body);
  const faceGeo = new THREE.ShapeGeometry(shape, 24);
  const pos = faceGeo.attributes.position;
  const uv = faceGeo.attributes.uv;
  for (let i = 0; i < pos.count; i++) uv.setXY(i, (pos.getX(i) + w / 2) / w, (pos.getY(i) + h / 2) / h);
  const face = new THREE.Mesh(
    faceGeo,
    new THREE.MeshPhysicalMaterial({ map: texFrom(cardFace()), roughness: 0.32, metalness: 0.15, clearcoat: 1, clearcoatRoughness: 0.08 }),
  );
  face.position.z = 0.047;
  g.add(face);
  shadowed(g);
  return g;
}

function buildTile(kind, size, yellow = false) {
  const g = new THREE.Group();
  const depth = size * 0.28;
  const box = new THREE.Mesh(new RoundedBoxGeometry(size, size, depth, 5, size * 0.2), yellow ? honeyMat() : inkMat());
  g.add(box);
  const fg = yellow ? '#131313' : '#ffffff';
  const bg = yellow ? '#FACC15' : '#131313';
  const face = new THREE.Mesh(
    new THREE.PlaneGeometry(size * 0.78, size * 0.78),
    new THREE.MeshBasicMaterial({ map: texFrom(glyph(kind, fg, bg)), transparent: true, depthWrite: false }),
  );
  face.position.z = depth / 2 + 0.004;
  g.add(face);
  shadowed(g);
  face.castShadow = false;
  return g;
}

function buildQuestion() {
  const g = new THREE.Group();
  const pts = [[-0.62, 0.8], [-0.52, 1.18], [-0.14, 1.42], [0.3, 1.38], [0.6, 1.08], [0.6, 0.7], [0.32, 0.42], [0.06, 0.2], [0, -0.06], [0, -0.32]];
  const curve = new THREE.CatmullRomCurve3(pts.map(([x, y]) => new THREE.Vector3(x, y, 0)));
  const r = 0.21;
  const tube = new THREE.Mesh(new THREE.TubeGeometry(curve, 160, r, 36, false), inkMat());
  g.add(tube);
  for (const p of [pts[0], pts[pts.length - 1]]) {
    const cap = new THREE.Mesh(new THREE.SphereGeometry(r, 36, 18), inkMat());
    cap.position.set(p[0], p[1], 0);
    g.add(cap);
  }
  const dot = new THREE.Mesh(new THREE.SphereGeometry(0.27, 40, 20), honeyMat());
  dot.position.set(0, -0.92, 0);
  g.add(dot);
  g.children.forEach((c) => c.position.y -= 0.25);
  shadowed(g);
  return g;
}

// ---------- scene ----------
function buildBox(decalKind = 'hexlogo') {
  const g = new THREE.Group();
  const body = new THREE.Mesh(
    new RoundedBoxGeometry(1.5, 1.2, 1.2, 4, 0.05),
    new THREE.MeshPhysicalMaterial({ color: 0xf2bf2a, roughness: 0.55, clearcoat: 0.25, clearcoatRoughness: 0.4 }),
  );
  g.add(body);
  const tapeMat = new THREE.MeshPhysicalMaterial({ color: INK, roughness: 0.3, clearcoat: 0.8 });
  const top = new THREE.Mesh(new THREE.BoxGeometry(0.3, 0.02, 1.215), tapeMat);
  top.position.y = 0.6;
  const front = new THREE.Mesh(new THREE.BoxGeometry(0.3, 0.5, 0.02), tapeMat);
  front.position.set(0, 0.36, 0.6);
  g.add(top, front);
  const decal = new THREE.Mesh(
    new THREE.PlaneGeometry(0.42, 0.42),
    new THREE.MeshBasicMaterial({ map: texFrom(glyph(decalKind, '#131313', '#f2bf2a')), transparent: true, depthWrite: false }),
  );
  decal.position.set(-0.42, -0.22, 0.606);
  g.add(decal);
  shadowed(g);
  decal.castShadow = false;
  return g;
}

function buildArrow() {
  const g = new THREE.Group();
  const pts = [V(230, 1090), V(420, 1300), V(560, 1185), V(840, 1540)];
  const curve = new THREE.CurvePath();
  for (let i = 0; i < pts.length - 1; i++) curve.add(new THREE.LineCurve3(pts[i], pts[i + 1]));
  const tubeGeo = new THREE.TubeGeometry(curve, 240, 0.12, 24, false);
  const tube = new THREE.Mesh(tubeGeo, inkMat());
  g.add(tube);
  const head = new THREE.Mesh(new THREE.ConeGeometry(0.34, 0.62, 40), honeyMat());
  const last = pts[3].clone().sub(pts[2]).normalize();
  head.position.copy(pts[3]).add(last.clone().multiplyScalar(0.2));
  head.quaternion.setFromUnitVectors(new THREE.Vector3(0, 1, 0), last);
  g.add(head);
  const bars = [];
  [[340, 2.3], [540, 1.6], [740, 0.95]].forEach(([px, h]) => {
    const bar = new THREE.Mesh(new RoundedBoxGeometry(0.85, h, 0.5, 3, 0.06), new THREE.MeshPhysicalMaterial({ color: 0xe8e2d2, roughness: 0.4, clearcoat: 0.6 }));
    bar.geometry.translate(0, h / 2, 0);
    bar.position.copy(V(px, 1680, -0.7));
    bars.push(bar);
    g.add(bar);
  });
  shadowed(g);
  g.userData = { tube, head, bars, indexCount: tubeGeo.index.count };
  return g;
}

function buildBlocks() {
  const g = new THREE.Group();
  const heights = [2, 3, 4, 3, 2];
  const cubes = [];
  const geo = new RoundedBoxGeometry(0.62, 0.62, 0.62, 3, 0.07);
  heights.forEach((h, c) => {
    for (let r = 0; r < h; r++) {
      const honey = (c === 2 && r === h - 1) || (c === 0 && r === 0) || (c === 3 && r === 1);
      const m = new THREE.Mesh(geo, honey ? honeyMat() : inkMat());
      m.userData = { x: (c - 2) * 0.68, y: 0.31 + r * 0.66, order: 0 };
      cubes.push(m);
      g.add(m);
    }
  });
  // drop order: bottom rows first, left to right
  cubes.slice().sort((a, b) => a.userData.y - b.userData.y || a.userData.x - b.userData.x).forEach((m, i) => (m.userData.order = i));
  shadowed(g);
  g.userData = { cubes };
  return g;
}

function buildHexCore() {
  const g = new THREE.Group();
  const prism = new THREE.Mesh(new THREE.CylinderGeometry(1.0, 1.0, 0.45, 6), honeyMat());
  prism.rotation.x = Math.PI / 2;
  prism.rotation.y = Math.PI / 6;
  g.add(prism);
  const m = new THREE.Mesh(
    new THREE.PlaneGeometry(1.15, 1.15),
    new THREE.MeshBasicMaterial({ map: texFrom(glyph('M', '#131313', '#facc15')), transparent: true, depthWrite: false }),
  );
  m.position.z = 0.232;
  g.add(m);
  shadowed(g);
  m.castShadow = false;
  return g;
}

function steelMat() {
  return new THREE.MeshStandardMaterial({ color: 0xb9bcc2, metalness: 0.95, roughness: 0.22 });
}
function redMat() {
  return new THREE.MeshPhysicalMaterial({ color: RED, roughness: 0.3, clearcoat: 0.8, clearcoatRoughness: 0.1 });
}

// mousetrap: honey wooden base, steel snap bar hinged at x = 0 (rotates about z), D2C box as bait
function buildTrap() {
  const g = new THREE.Group();
  const base = new THREE.Mesh(
    new RoundedBoxGeometry(3.4, 0.24, 1.6, 3, 0.07),
    new THREE.MeshPhysicalMaterial({ color: 0xe0a63a, roughness: 0.6, clearcoat: 0.3 }),
  );
  base.position.y = -0.12;
  g.add(base);
  // wood grain stripes
  for (let i = 0; i < 5; i++) {
    const s = new THREE.Mesh(new THREE.BoxGeometry(3.2, 0.005, 0.03), new THREE.MeshBasicMaterial({ color: 0xb98222 }));
    s.position.set(0, 0.002, -0.6 + i * 0.3);
    g.add(s);
  }
  const hinge = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.07, 1.4, 20), steelMat());
  hinge.rotation.x = Math.PI / 2;
  hinge.position.set(0, 0.08, 0);
  g.add(hinge);
  for (const z of [-0.45, 0.45]) {
    const coil = new THREE.Mesh(new THREE.TorusGeometry(0.15, 0.035, 10, 32), steelMat());
    coil.position.set(0, 0.12, z);
    g.add(coil);
  }
  const plate = new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.03, 0.42), new THREE.MeshStandardMaterial({ color: 0x8c8f96, metalness: 0.9, roughness: 0.3 }));
  plate.position.set(1.05, 0.02, 0);
  g.add(plate);
  const bait = buildBox('txt:D2C');
  bait.scale.setScalar(0.42);
  bait.position.set(1.05, 0.29, 0);
  bait.rotation.y = -0.25;
  g.add(bait);
  // snap bar (U shape) in a pivot group
  const pivot = new THREE.Group();
  pivot.position.set(0, 0.08, 0);
  const path = new THREE.CurvePath();
  const L = 1.55;
  const Z = 0.62;
  path.add(new THREE.LineCurve3(new THREE.Vector3(0, 0, -Z), new THREE.Vector3(L, 0, -Z)));
  path.add(new THREE.LineCurve3(new THREE.Vector3(L, 0, -Z), new THREE.Vector3(L, 0, Z)));
  path.add(new THREE.LineCurve3(new THREE.Vector3(L, 0, Z), new THREE.Vector3(0, 0, Z)));
  const bar = new THREE.Mesh(new THREE.TubeGeometry(path, 120, 0.05, 14, false), steelMat());
  pivot.add(bar);
  g.add(pivot);
  shadowed(g);
  g.userData = { pivot, bait };
  return g;
}

function buildPawn(mat) {
  const g = new THREE.Group();
  const prof = [[0.001, 0], [0.42, 0], [0.42, 0.08], [0.3, 0.16], [0.2, 0.5], [0.24, 0.72], [0.3, 0.8], [0.14, 0.92], [0.001, 0.92]];
  const body = new THREE.Mesh(new THREE.LatheGeometry(prof.map(([x, y]) => new THREE.Vector2(x, y)), 48), mat);
  g.add(body);
  const head = new THREE.Mesh(new THREE.SphereGeometry(0.27, 40, 20), mat);
  head.position.y = 1.13;
  g.add(head);
  shadowed(g);
  return g;
}

function tubeAlong(pts, r, mat) {
  const path = new THREE.CurvePath();
  for (let i = 0; i < pts.length - 1; i++) path.add(new THREE.LineCurve3(pts[i], pts[i + 1]));
  const geo = new THREE.TubeGeometry(path, 200, r, 16, false);
  const m = new THREE.Mesh(geo, mat);
  m.userData = { path, count: geo.index.count };
  m.castShadow = true;
  return m;
}

function buildChart() {
  const g = new THREE.Group();
  const axisMat = new THREE.MeshPhysicalMaterial({ color: 0x3a3a3a, roughness: 0.4 });
  g.add(tubeAlong([V(150, 1060), V(150, 1600), V(960, 1600)], 0.03, axisMat));
  const rev = tubeAlong([V(150, 1560), V(350, 1478), V(550, 1355), V(750, 1228), V(950, 1095)], 0.075, honeyMat());
  const cost = tubeAlong([V(150, 1580), V(350, 1528), V(550, 1425), V(750, 1312), V(950, 1192)], 0.075, redMat());
  const profit = tubeAlong([V(150, 1586, 0.05), V(950, 1582, 0.05)], 0.075, inkMat());
  g.add(rev, cost, profit);
  const tips = [rev, cost, profit].map((line, i) => {
    const tip = new THREE.Mesh(new THREE.SphereGeometry(0.15, 24, 12), [honeyMat(), redMat(), inkMat()][i]);
    tip.castShadow = true;
    g.add(tip);
    return tip;
  });
  // padlock for "profit atka"
  const lock = new THREE.Group();
  const lbody = new THREE.Mesh(new RoundedBoxGeometry(0.62, 0.5, 0.26, 3, 0.06), honeyMat());
  const shackle = new THREE.Mesh(new THREE.TorusGeometry(0.2, 0.06, 14, 32, Math.PI), inkMat());
  shackle.position.y = 0.25;
  const hole = new THREE.Mesh(new THREE.CircleGeometry(0.06, 20), new THREE.MeshBasicMaterial({ color: 0x131313 }));
  hole.position.set(0, -0.02, 0.135);
  lock.add(lbody, shackle, hole);
  shadowed(lock);
  g.add(lock);
  g.userData = { lines: [rev, cost, profit], tips, lock };
  return g;
}

function gearShape(rOut, rIn, teeth, hole) {
  const s = new THREE.Shape();
  const n = teeth * 4;
  for (let i = 0; i <= n; i++) {
    const a = (i / n) * Math.PI * 2;
    const r = i % 4 === 1 || i % 4 === 2 ? rOut : rIn;
    const x = r * Math.cos(a);
    const y = r * Math.sin(a);
    if (i === 0) s.moveTo(x, y);
    else s.lineTo(x, y);
  }
  const h = new THREE.Path();
  h.absarc(0, 0, hole, 0, Math.PI * 2, true);
  s.holes.push(h);
  return s;
}
function buildGear(rOut, teeth, mat) {
  const geo = new THREE.ExtrudeGeometry(gearShape(rOut, rOut - 0.2, teeth, rOut * 0.28), {
    depth: 0.32, bevelEnabled: true, bevelThickness: 0.04, bevelSize: 0.03, bevelSegments: 2, curveSegments: 8,
  });
  geo.translate(0, 0, -0.16);
  const m = new THREE.Mesh(geo, mat);
  const hub = new THREE.Mesh(new THREE.CylinderGeometry(rOut * 0.2, rOut * 0.2, 0.46, 24), steelMat());
  hub.rotation.x = Math.PI / 2;
  const g = new THREE.Group();
  g.add(m, hub);
  shadowed(g);
  return g;
}

function buildPodium() {
  const g = new THREE.Group();
  const steps = [[-1.05, 0.95, false], [0, 1.45, true], [1.05, 0.7, false]].map(([x, h, honey]) => {
    const b = new THREE.Mesh(new RoundedBoxGeometry(1.0, h, 1.0, 3, 0.06), honey ? honeyMat() : inkMat());
    b.geometry.translate(0, h / 2, 0);
    b.position.x = x;
    b.userData = { h };
    g.add(b);
    return b;
  });
  shadowed(g);
  g.userData = { steps };
  return g;
}

function buildConveyor() {
  const g = new THREE.Group();
  const belt = new THREE.Mesh(new RoundedBoxGeometry(5.4, 0.2, 1.1, 3, 0.08), inkMat());
  g.add(belt);
  for (const x of [-2.6, 2.6]) {
    const roller = new THREE.Mesh(new THREE.CylinderGeometry(0.16, 0.16, 1.16, 24), steelMat());
    roller.rotation.x = Math.PI / 2;
    roller.position.set(x, 0, 0);
    g.add(roller);
  }
  for (const x of [-2.2, 2.2]) {
    const leg = new THREE.Mesh(new THREE.CylinderGeometry(0.07, 0.07, 1.0, 12), steelMat());
    leg.position.set(x, -0.6, 0);
    g.add(leg);
  }
  // AI gate (arch)
  const gate = new THREE.Group();
  for (const x of [-0.75, 0.75]) {
    const p = new THREE.Mesh(new RoundedBoxGeometry(0.22, 1.5, 1.3, 3, 0.05), honeyMat());
    p.position.set(x, 0.75, 0);
    gate.add(p);
  }
  const beam = new THREE.Mesh(new RoundedBoxGeometry(1.75, 0.5, 1.3, 3, 0.06), honeyMat());
  beam.position.set(0, 1.62, 0);
  gate.add(beam);
  const label = new THREE.Mesh(
    new THREE.PlaneGeometry(0.62, 0.62),
    new THREE.MeshBasicMaterial({ map: texFrom(glyph('ai', '#131313', '#facc15')), transparent: true, depthWrite: false }),
  );
  label.position.set(0, 1.62, 0.655);
  gate.add(label);
  g.add(gate);
  const boxes = [];
  for (let i = 0; i < 9; i++) {
    const b = buildBox('hexlogo');
    b.scale.setScalar(0.36);
    boxes.push(b);
    g.add(b);
  }
  shadowed(g);
  label.castShadow = false;
  g.userData = { boxes, gate };
  return g;
}

function buildEndHex() {
  const g = new THREE.Group();
  const prism = new THREE.Mesh(new THREE.CylinderGeometry(0.85, 0.85, 0.4, 6), inkMat());
  prism.rotation.x = Math.PI / 2;
  prism.rotation.y = Math.PI / 6;
  g.add(prism);
  const m = new THREE.Mesh(
    new THREE.PlaneGeometry(0.98, 0.98),
    new THREE.MeshBasicMaterial({ map: texFrom(glyph('M', '#facc15', '#131313')), transparent: true, depthWrite: false }),
  );
  m.position.z = 0.205;
  g.add(m);
  shadowed(g);
  m.castShadow = false;
  return g;
}

// ---------- timing (video seconds; voice starts at 0.2 s) ----------
export const T = {
  snap: 2.08, hire1: 4.2, hire2: 6.07, rev: 6.77, cost: 8.45, profit: 12.04, atka: 13.74,
  system: 18.88, ai: 20.77, team: 22.98, judgment: 25.2, orders: 26.79, hireX: 30.94, end: 31.3,
};
export const PAWN_X = [610, 725, 840, 955];
export const PAWN_FEET = 1600;
export const GHOST = [660, 1640];

export async function createScene({ out }) {
  const glCanvas = document.createElement('canvas');
  glCanvas.width = W;
  glCanvas.height = H;
  const renderer = new THREE.WebGLRenderer({ canvas: glCanvas, alpha: true, antialias: true, preserveDrawingBuffer: true, premultipliedAlpha: true });
  renderer.setPixelRatio(1);
  renderer.setSize(W, H, false);
  renderer.setClearColor(0x000000, 0);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.NeutralToneMapping;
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
  Object.assign(key.shadow.camera, { left: -8, right: 8, top: 10, bottom: -10, near: 2, far: 40 });
  scene.add(key);
  scene.add(new THREE.HemisphereLight(0xfff8ea, 0x8a7a55, 0.7));
  const wallMat = new THREE.ShadowMaterial({ color: 0x3a2c08, opacity: 0.2 });
  const wall = new THREE.Mesh(new THREE.PlaneGeometry(30, 40), wallMat);
  wall.position.z = -1.7;
  wall.receiveShadow = true;
  scene.add(wall);

  const trap = buildTrap();
  const hirePile = new THREE.Group();
  const pile = [];
  const PILE = [[160, 1540, 3.3], [300, 1540, 3.42], [230, 1407, 3.54], [440, 1540, 4.9], [370, 1407, 5.02], [300, 1274, 5.14]];
  PILE.forEach(() => {
    const b = buildBox('box');
    b.scale.setScalar(0.62);
    pile.push(b);
    hirePile.add(b);
  });
  const pawns = PAWN_X.map((_, i) => buildPawn(i === 0 ? honeyMat() : inkMat()));
  const hireGroup = new THREE.Group();
  pawns.forEach((p) => hireGroup.add(p));
  const chart = buildChart();
  const gears = [buildGear(1.35, 16, inkMat()), buildGear(0.95, 11, honeyMat()), buildGear(0.66, 8, inkMat())];
  const gearGroup = new THREE.Group();
  gears.forEach((gr) => gearGroup.add(gr));
  const NODE = [['box', 220, 1200, false, 1.2], ['ai', 540, 1200, true, 1.55], ['chat', 860, 1035, false, 1.2], ['check', 860, 1365, false, 1.2]];
  const nodes = NODE.map(([k, , , y, s]) => buildTile(k, s, y));
  const nodeGroup = new THREE.Group();
  nodes.forEach((n) => nodeGroup.add(n));
  const edgeMat = new THREE.MeshPhysicalMaterial({ color: 0x2a2a2a, roughness: 0.4 });
  const EDGE = [[0, 1], [1, 2], [1, 3]];
  const edges = EDGE.map(([a, b]) => {
    const A = V(NODE[a][1], NODE[a][2], -0.3);
    const B = V(NODE[b][1], NODE[b][2], -0.3);
    const mid = A.clone().lerp(B, 0.5).add(new THREE.Vector3(0, 0, -0.2));
    const curve = new THREE.CatmullRomCurve3([A, mid, B]);
    const geo = new THREE.TubeGeometry(curve, 80, 0.045, 10, false);
    const m = new THREE.Mesh(geo, edgeMat);
    m.userData = { curve, count: geo.index.count };
    nodeGroup.add(m);
    return m;
  });
  const dotMat = new THREE.MeshBasicMaterial({ color: 0xffd23a });
  dotMat.toneMapped = false;
  const dots = [];
  EDGE.forEach((_, e) => {
    for (let k = 0; k < 3; k++) {
      const d = new THREE.Mesh(new THREE.SphereGeometry(0.09, 16, 8), dotMat);
      d.userData = { e, k };
      dots.push(d);
      nodeGroup.add(d);
    }
  });
  const podium = buildPodium();
  const team = [buildPawn(inkMat()), buildPawn(honeyMat()), buildPawn(inkMat())];
  const podGroup = new THREE.Group();
  podGroup.add(podium);
  team.forEach((p) => podGroup.add(p));
  const glowTex = texFrom(glowSprite());
  const spot = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, transparent: true, depthWrite: false, opacity: 0 }));
  podGroup.add(spot);
  const conveyor = buildConveyor();
  const crew = [buildPawn(inkMat()), buildPawn(honeyMat()), buildPawn(inkMat())];
  const ghostMat = new THREE.MeshPhysicalMaterial({ color: RED, transparent: true, opacity: 0.55, roughness: 0.4 });
  const ghost = buildPawn(ghostMat);
  const convGroup = new THREE.Group();
  convGroup.add(conveyor);
  crew.forEach((p) => convGroup.add(p));
  convGroup.add(ghost);
  const endHex = buildEndHex();

  const props = [trap, hirePile, hireGroup, chart, gearGroup, nodeGroup, podGroup, convGroup, endHex];
  props.forEach((p) => scene.add(p));
  props.forEach((p) => (p.visible = true));
  renderer.compile(scene, camera);
  renderer.render(scene, camera);
  props.forEach((p) => (p.visible = false));

  const drop = (t, t0, dur, from, to) => {
    const k = cubicIn(seg(t, t0, t0 + dur));
    const p = vlerp(from, to, k);
    if (t > t0 + dur) p.y += 0.14 * Math.exp(-9 * (t - t0 - dur)) * Math.abs(Math.sin(18 * (t - t0 - dur)));
    return p;
  };
  const popScale = (t, t0) => Math.max(0.0001, backOut(seg(t, t0, t0 + 0.42), 2.2));

  // ---------- hook: the trap ----------
  function trapAt(t) {
    const vis = t < 3.35;
    trap.visible = vis;
    if (!vis) return;
    const { pivot, bait } = trap.userData;
    const e = cubicIn(seg(t, 3.08, 3.3));
    trap.position.copy(V(540, 1360 + e * 400));
    trap.scale.setScalar(1.25 + 0.05 * seg(t, 0, 2.0));
    trap.rotation.set(0.42, -0.35 + 0.08 * Math.sin(t * 0.9), 0);
    // bar held open (lying on the left), trembles, then snaps onto the bait
    const shake = t < T.snap ? 0.03 * Math.sin(t * 40) * seg(t, 1.2, T.snap) : 0;
    const k = seg(t, T.snap - 0.03, T.snap + 0.06);
    let ang = lerp(Math.PI - 0.06, 0.62, k * k);
    if (t > T.snap + 0.06) ang = 0.62 + 0.12 * Math.exp(-14 * (t - T.snap - 0.06)) * Math.abs(Math.sin(30 * (t - T.snap - 0.06)));
    pivot.rotation.z = ang + shake;
    bait.position.y = 0.29 - (t > T.snap + 0.05 ? 0.06 : 0);
    bait.scale.set(0.42, t > T.snap + 0.05 ? 0.36 : 0.42, 0.42);
  }

  // ---------- hire: orders pile + people ----------
  function hireAt(t) {
    const vis = t >= 3.25 && t < 6.8;
    hirePile.visible = vis;
    hireGroup.visible = vis;
    if (!vis) return;
    const e = cubicIn(seg(t, 6.52, 6.78));
    pile.forEach((b, i) => {
      const [px, py, t0] = PILE[i];
      b.visible = t >= t0;
      b.position.copy(drop(t, t0, 0.3, V(px, py - 1400), V(px, py)));
      b.position.y -= e * 5;
      b.rotation.set(0.2, -0.5 + 0.06 * Math.sin(t + i), 0);
    });
    const times = [T.hire1, T.hire2, T.hire2 + 0.09, T.hire2 + 0.18];
    pawns.forEach((p, i) => {
      p.visible = t >= times[i];
      const s = popScale(t, times[i]) * 0.9;
      p.position.copy(V(PAWN_X[i], PAWN_FEET));
      p.position.y -= e * 5;
      p.scale.setScalar(s);
      p.rotation.set(0.1, 0, 0.06 * Math.sin(t * 3 + i) * seg(t, times[i], times[i] + 0.3));
    });
  }

  // ---------- costs chart ----------
  function chartAt(t) {
    const vis = t >= 6.6 && t < 14.8;
    chart.visible = vis;
    if (!vis) return;
    const { lines, tips, lock } = chart.userData;
    const ks = [cubicInOut(seg(t, T.rev, T.rev + 1.2)), cubicInOut(seg(t, T.cost, T.cost + 2.6)), cubicInOut(seg(t, T.profit, T.profit + 1.3))];
    lines.forEach((l, i) => {
      l.geometry.setDrawRange(0, Math.floor((ks[i] * l.userData.count) / 6) * 6);
      tips[i].visible = ks[i] > 0.01;
      tips[i].position.copy(l.userData.path.getPoint(Math.max(0.001, ks[i])));
    });
    const lk = backOut(seg(t, T.atka, T.atka + 0.4), 2.4);
    lock.visible = t >= T.atka;
    lock.position.copy(V(820, 1505, 0.4));
    lock.scale.setScalar(Math.max(0.0001, lk * 1.3));
    lock.rotation.set(0.1, -0.3, 0.12 * Math.sin((t - T.atka) * 18) * Math.exp(-4 * Math.max(0, t - T.atka)));
    const e = cubicIn(seg(t, 14.5, 14.75));
    chart.position.set(0, -e * 3, 0);
    chart.rotation.set(0, -0.12 + 0.06 * seg(t, 6.6, 14.6), 0);
  }

  // ---------- system gears ----------
  const GC = [[400, 1390, 1.35, 16], [693, 1146, 0.95, 11], [722, 1545, 0.66, 8]];
  function gearsAt(t) {
    const vis = t >= 16.05 && t < 19.8;
    gearGroup.visible = vis;
    if (!vis) return;
    const speed = 0.9 + 1.6 * seg(t, T.system, T.system + 0.4);
    const base = (t - 16) * speed;
    const e = cubicIn(seg(t, 19.5, 19.78));
    gears.forEach((gr, i) => {
      const [px, py, , teeth] = GC[i];
      const k = expoOut(seg(t, 16.15 + i * 0.12, 16.75 + i * 0.12));
      const from = V(px + (i === 0 ? -900 : 900), py + (i === 2 ? 500 : -500), 2);
      gr.position.copy(vlerp(from, V(px, py), k));
      gr.position.y -= e * 6;
      const dir = i === 1 ? -1 : 1;
      const ratio = 16 / teeth;
      gr.rotation.set(0.15, -0.2, dir * base * ratio * 0.5 + (1 - k) * 4 + (i === 1 ? 0.14 : 0));
    });
  }

  // ---------- AI workflow ----------
  function nodesAt(t) {
    const vis = t >= 19.6 && t < 22.6;
    nodeGroup.visible = vis;
    if (!vis) return;
    const e = cubicIn(seg(t, 22.3, 22.56));
    const tIn = [19.76, T.ai, 21.0, 21.15];
    nodes.forEach((n, i) => {
      const [, px, py] = NODE[i];
      n.visible = t >= tIn[i];
      n.position.copy(V(px, py));
      n.position.y += 0.05 * Math.sin(t * 1.8 + i) - e * 5;
      n.scale.setScalar(popScale(t, tIn[i]) * (i === 1 ? 1 + 0.04 * Math.sin(t * 6) * seg(t, 20.9, 21.2) : 1));
      n.rotation.set(0.12, (1 - seg(t, tIn[i], tIn[i] + 0.5)) * 2.4 - 0.15, 0);
    });
    const eIn = [20.25, 21.2, 21.3];
    edges.forEach((m, i) => {
      const k = cubicInOut(seg(t, eIn[i], eIn[i] + 0.45));
      m.geometry.setDrawRange(0, Math.floor((k * m.userData.count) / 6) * 6);
      m.position.y = -e * 5;
    });
    dots.forEach((d) => {
      const { e: ei, k } = d.userData;
      const start = eIn[ei] + 0.45;
      d.visible = t > start;
      const u = (((t - start) * 0.9 + k / 3) % 1 + 1) % 1;
      d.position.copy(edges[ei].userData.curve.getPoint(u));
      d.position.y -= e * 5;
    });
  }

  // ---------- team on the podium ----------
  const POD = V(540, 1650);
  function podiumAt(t) {
    const vis = t >= 22.4 && t < 26.3;
    podGroup.visible = vis;
    if (!vis) return;
    const rise = expoOut(seg(t, 22.5, 23.0));
    const e = cubicIn(seg(t, 25.98, 26.25));
    podGroup.position.set(POD.x, POD.y - (1 - rise) * 4 - e * 5, 0);
    podGroup.rotation.set(0.14, -0.3 + 0.1 * Math.sin(t * 0.7), 0);
    podGroup.scale.setScalar(1.15);
    const { steps } = podium.userData;
    team.forEach((p, i) => {
      const t0 = T.team + i * 0.15;
      p.visible = t >= t0;
      const top = steps[i].userData.h;
      const pos = drop(t, t0, 0.3, new THREE.Vector3(steps[i].position.x, top + 5, 0), new THREE.Vector3(steps[i].position.x, top, 0));
      p.position.copy(pos);
      p.scale.setScalar(0.85);
      p.rotation.set(0, 0.3, 0);
    });
    const L = seg(t, T.judgment, T.judgment + 0.35);
    spot.material.opacity = 0.9 * L;
    spot.position.set(0, 2.2, -0.6);
    spot.scale.setScalar(4.2 + 0.2 * Math.sin(t * 4));
  }

  // ---------- conveyor: more orders, same team ----------
  function conveyorAt(t) {
    const vis = t >= 26.1 && t < 31.45;
    convGroup.visible = vis;
    if (!vis) return;
    const e = cubicIn(seg(t, 31.15, 31.42));
    const a = expoOut(seg(t, 26.15, 26.7));
    conveyor.position.copy(V(540, 1330));
    conveyor.position.x += (1 - a) * 7;
    conveyor.rotation.set(0.28, -0.22, 0);
    conveyor.position.y -= e * 6;
    const { boxes } = conveyor.userData;
    const u = Math.max(0, t - 26.5);
    const dist = 0.9 * u + 0.32 * u * u;
    const span = 5.4;
    boxes.forEach((b, i) => {
      const x = ((dist + (i * span) / boxes.length) % span) - span / 2;
      const edge = Math.min(1, (span / 2 - Math.abs(x)) / 0.4);
      b.position.set(x, 0.1 + 0.22, 0);
      b.scale.setScalar(0.36 * Math.max(0.0001, edge) * seg(t, 26.6 + i * 0.05, 26.9 + i * 0.05));
      b.rotation.set(0, -0.3, 0);
    });
    crew.forEach((p, i) => {
      const t0 = 26.3 + i * 0.1;
      p.visible = t >= t0;
      p.position.copy(drop(t, t0, 0.28, V(260 + i * 130, 600), V(260 + i * 130, 1640)));
      p.position.y -= e * 6;
      p.scale.setScalar(0.95);
      p.rotation.set(0.1, 0.25, 0);
    });
    ghost.visible = t >= 29.9 && t < 31.3;
    if (ghost.visible) {
      ghost.position.copy(drop(t, 29.9, 0.3, V(GHOST[0], 600), V(GHOST[0], GHOST[1])));
      ghost.scale.setScalar(0.95 * (1 - cubicIn(seg(t, 31.0, 31.28))));
      ghost.rotation.set(0.1, 0.25, 0.25 * seg(t, 30.95, 31.25));
      ghost.traverse((o) => {
        if (o.isMesh) o.material.opacity = 0.55 * (1 - seg(t, 31.0, 31.28));
      });
    }
  }

  // ---------- end hexagon ----------
  function endAt(t) {
    const vis = t >= 31.35;
    endHex.visible = vis;
    if (!vis) return;
    endHex.position.copy(V(540, 470));
    endHex.scale.setScalar(Math.max(0.0001, backOut(seg(t, 31.45, 31.9), 2.2)) * 1.0);
    endHex.rotation.set(0.15 * Math.sin(t * 0.8), 0.45 * Math.sin((t - 31.4) * 1.1), 0.12 * Math.sin((t - 31.4) * 0.7));
  }

  // camera: tiny drift + a hard shake on the trap snap
  function cameraAt(t) {
    const u = t - T.snap;
    const sh = u > 0 ? Math.exp(-7 * u) : 0;
    camera.position.set(0.03 * Math.sin(t * 0.3) + 0.22 * sh * Math.sin(u * 55), 0.18 * sh * Math.sin(u * 47 + 1), CAM_Z - 0.6 * seg(t, 0, 2.0) * (t < 3.3 ? 1 : 0));
  }

  // [visible from, until, blur-in start, blur-in end, blur-out start, blur-out end]
  const WIN = [
    [0, 3.35, -1, -1, 3.08, 3.3],
    [3.25, 6.8, 3.28, 3.45, 6.52, 6.78],
    [6.6, 14.8, 6.7, 6.9, 14.5, 14.75],
    [16.05, 19.8, 16.15, 16.5, 19.5, 19.78],
    [19.6, 22.6, 19.7, 19.9, 22.3, 22.56],
    [22.4, 26.3, 22.5, 22.8, 25.98, 26.25],
    [26.1, 31.45, 26.15, 26.45, 31.15, 31.42],
    [31.35, 99, 31.45, 31.65, 98, 99],
  ];
  function canvasLook(t) {
    let blur = 0;
    let op = 0;
    WIN.forEach(([a, b, bi0, bi1, bo0, bo1]) => {
      if (t >= a && t < b) {
        const bIn = bi0 >= 0 && t < bi1 ? 12 * (1 - seg(t, bi0, bi1)) : 0;
        blur = Math.max(blur, bIn + 18 * seg(t, bo0, bo1));
        op = Math.max(op, 1 - seg(t, bo0 + (bo1 - bo0) * 0.3, bo1));
      }
    });
    return { blur, op };
  }

  const FAST = [[T.snap - 0.05, T.snap + 0.35], [3.05, 3.6], [4.15, 4.5], [4.85, 5.4], [6.0, 6.5], [6.5, 6.8], [13.7, 14.0], [14.45, 14.8], [16.1, 16.95],
    [19.45, 19.8], [19.74, 20.2], [20.7, 21.6], [22.3, 23.6], [25.95, 26.8], [29.88, 30.3], [30.95, 31.45], [31.4, 31.9]];
  const SHUTTER = 0.5 / 30;
  const SAMPLES = 6;
  const ctx = out.getContext('2d');

  function poseAll(t) {
    trapAt(t);
    hireAt(t);
    chartAt(t);
    gearsAt(t);
    nodesAt(t);
    podiumAt(t);
    conveyorAt(t);
    endAt(t);
    cameraAt(t);
  }
  const anyVisible = (t) => WIN.some(([a, b]) => t >= a && t < b);

  function renderAt(t) {
    ctx.globalCompositeOperation = 'source-over';
    ctx.globalAlpha = 1;
    ctx.clearRect(0, 0, W, H);
    // the trap scene sits on the dark wall: lighter shadows there
    wallMat.opacity = t < 3.3 ? 0.35 : 0.2;
    if (anyVisible(t)) {
      const fast = FAST.some(([a, b]) => t >= a && t <= b);
      const n = fast ? SAMPLES : 1;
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
    const look = canvasLook(t);
    out.style.filter = look.blur > 0.25 ? `blur(${look.blur.toFixed(2)}px)` : 'none';
    out.style.opacity = look.op.toFixed(3);
  }

  return { renderAt };
}
