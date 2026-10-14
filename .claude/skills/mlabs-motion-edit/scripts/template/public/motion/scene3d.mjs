// Three.js props for "Motion Edit of MLabs 1" (D2C infrastructure reel).
// Every frame is a pure function of HyperFrames time: sceneAt(t) poses the props,
// renderAt(t) renders (with sub-frame accumulation on fast beats) into the output canvas.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { cardFace, glyph } from './textures.mjs';

const W = 1080;
const H = 1920;
const FOV = 30;
const CAM_Z = 20;
const PX = H / (2 * CAM_Z * Math.tan((FOV / 2) * Math.PI / 180)); // pixels per world unit at z = 0
const INK = 0x121212;
const HONEY = 0xfacc15;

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
function buildBox() {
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
    new THREE.MeshBasicMaterial({ map: texFrom(glyph('hexlogo', '#131313', '#f2bf2a')), transparent: true, depthWrite: false }),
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

// ---------- timing (video seconds; voiceover starts at 0.2 s) ----------
const LIST_T = [16.16, 16.84, 17.5, 18.3, 19.1, 20.1];
const COLLAPSE = 21.98;
const REBUILD = 26.98;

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
  Object.assign(key.shadow.camera, { left: -8, right: 8, top: 10, bottom: -10, near: 2, far: 40 });
  scene.add(key);
  scene.add(new THREE.HemisphereLight(0xfff8ea, 0x8a7a55, 0.7));
  const wall = new THREE.Mesh(new THREE.PlaneGeometry(30, 40), new THREE.ShadowMaterial({ color: 0x3a2c08, opacity: 0.2 }));
  wall.position.z = -1.7;
  wall.receiveShadow = true;
  scene.add(wall);

  // S1 boxes + Shopify tile
  const boxA = buildBox();
  const boxB = buildBox();
  const boxC = buildBox();
  const shop = buildTile('shopify', 1.55, true);
  const s1 = new THREE.Group();
  s1.add(boxA, boxB, boxC, shop);
  // S2 falling sales chart
  const arrow = buildArrow();
  // S4 props
  const meta = buildTile('meta', 1.9, false);
  const card = buildCard();
  const ord = [buildBox(), buildBox(), buildBox()];
  const orders = new THREE.Group();
  ord.forEach((o) => orders.add(o));
  const qmark = buildQuestion();
  // S5 / S9 single product box
  const hero = buildBox();
  // S6 infrastructure blocks
  const blocks = buildBlocks();
  // S7/S8/S10 system tiles
  const kinds = [['ads', false], ['tracking', false], ['automation', true], ['fulfilment', false], ['data', false], ['retention', true]];
  const tiles = kinds.map(([k, y]) => buildTile(k, 1.3, y));
  const tileGroup = new THREE.Group();
  tiles.forEach((t) => tileGroup.add(t));
  // S9 rocket, S10 hive core + connectors
  const rocket = buildRocket();
  const core = buildHexCore();
  const links = [];
  const linkGroup = new THREE.Group();
  for (let i = 0; i < 6; i++) {
    const l = new THREE.Mesh(new THREE.CylinderGeometry(0.035, 0.035, 1, 12), inkMat());
    l.geometry.translate(0, 0.5, 0);
    links.push(l);
    linkGroup.add(l);
  }
  const props = [s1, arrow, meta, card, orders, qmark, hero, blocks, tileGroup, rocket, core, linkGroup];
  props.forEach((p) => scene.add(p));
  props.forEach((p) => (p.visible = true));
  renderer.compile(scene, camera);
  renderer.render(scene, camera);
  props.forEach((p) => (p.visible = false));

  const BOX_TILT = (t, k = 0) => [0.22, -0.55 + 0.08 * Math.sin(t * 0.9 + k), 0.02 * Math.sin(t * 1.3 + k)];
  const drop = (t, t0, dur, from, to) => {
    const k = cubicIn(seg(t, t0, t0 + dur));
    const p = vlerp(from, to, k);
    if (t > t0 + dur) p.y += 0.16 * Math.exp(-9 * (t - t0 - dur)) * Math.abs(Math.sin(18 * (t - t0 - dur)));
    return p;
  };

  function s1At(t) {
    const vis = t >= 0.1 && t < 3.4;
    s1.visible = vis;
    if (!vis) return;
    const e = cubicIn(seg(t, 3.1, 3.38));
    // box A lands centre, then slides left when inventory arrives
    const a = drop(t, 0.22, 0.34, V(540, -250), V(540, 1300));
    const slide = expoOut(seg(t, 1.06, 1.42));
    boxA.position.copy(vlerp(a, V(410, 1395), slide));
    boxA.rotation.set(...BOX_TILT(t, 0));
    boxB.visible = t >= 1.1;
    boxB.position.copy(drop(t, 1.1, 0.32, V(690, -250), V(680, 1395)));
    boxB.rotation.set(...BOX_TILT(t, 1));
    boxC.visible = t >= 1.24;
    boxC.position.copy(drop(t, 1.24, 0.34, V(545, -300), V(548, 1178)));
    boxC.rotation.set(...BOX_TILT(t, 2));
    const k = backOut(seg(t, 2.02, 2.45), 2.0);
    shop.visible = t >= 2.0;
    shop.position.copy(V(800, 1560, 1.2));
    shop.scale.setScalar(Math.max(0.0001, k));
    shop.rotation.set(0.15, -0.35 + (1 - k) * 1.2, 0.12);
    s1.position.set(0, -e * 3, 0);
  }

  function arrowAt(t) {
    const vis = t >= 3.25 && t < 4.65;
    arrow.visible = vis;
    if (!vis) return;
    const { tube, head, bars, indexCount } = arrow.userData;
    bars.forEach((b, i) => b.scale.set(1, Math.max(0.0001, expoOut(seg(t, 3.3 + i * 0.08, 3.75 + i * 0.08))), 1));
    const k = cubicInOut(seg(t, 3.44, 4.02));
    const n = Math.floor((k * indexCount) / 6) * 6;
    tube.geometry.setDrawRange(0, n);
    head.visible = k > 0.96;
    head.scale.setScalar(Math.max(0.0001, backOut(seg(t, 3.98, 4.2), 2)));
    const e = cubicIn(seg(t, 4.4, 4.62));
    arrow.position.set(0, -e * 2, 0);
  }

  function s4At(t) {
    meta.visible = t >= 5.82 && t < 7.8;
    if (meta.visible) {
      const k = backOut(seg(t, 5.88, 6.32), 1.6);
      const e = cubicIn(seg(t, 7.55, 7.78));
      meta.position.copy(vlerp(V(540, 2300), V(540, 1320), k));
      meta.position.y += 0.06 * Math.sin(t * 1.7) - e * 3;
      meta.rotation.set(0.2, lerp(2.4, -0.25, k) + 0.12 * Math.sin(t * 1.1), lerp(-0.6, 0.12, k));
    }
    card.visible = t >= 7.62 && t < 9.02;
    if (card.visible) {
      const a = expoOut(seg(t, 7.68, 8.22));
      const e = cubicIn(seg(t, 8.8, 9.0));
      const p = vlerp(V(1300, 2250), V(560, 1330), a);
      p.y -= e * 5;
      p.y += 0.05 * Math.sin(t * 1.8);
      card.position.copy(p);
      card.scale.setScalar(1.12);
      card.rotation.set(lerp(-0.75, -0.3, a), lerp(0.7, 0.2, a) + 0.05 * Math.sin(t * 1.5), lerp(1.0, 0.4, a));
    }
    orders.visible = t >= 8.9 && t < 11.42;
    if (orders.visible) {
      const e = cubicIn(seg(t, 11.18, 11.4));
      const spots = [[V(420, 1420), 8.95], [V(670, 1420), 9.35], [V(548, 1203), 9.75]];
      ord.forEach((o, i) => {
        const [to, t0] = spots[i];
        o.visible = t >= t0;
        const p = drop(t, t0, 0.32, to.clone().setY(to.y + 9), to);
        // the pile wobbles while "kaise manage karein" is said
        const wob = 0.07 * Math.sin((t - 10.2) * 11 + i) * seg(t, 10.2, 10.5) * (1 - seg(t, 11.0, 11.2));
        o.position.copy(p);
        o.rotation.set(...BOX_TILT(t, i));
        o.rotation.z += wob;
      });
      orders.position.set(0, -e * 4, 0);
    }
    qmark.visible = t >= 11.3 && t < 12.2;
    if (qmark.visible) {
      const a = expoOut(seg(t, 11.36, 11.86));
      const e = cubicIn(seg(t, 11.96, 12.18));
      const p = vlerp(V(1400, 1250), V(540, 1350), a);
      p.x -= e * 5;
      qmark.position.copy(p);
      qmark.scale.setScalar(1.45);
      qmark.rotation.set(0.05, lerp(-5.2, 0, a), 0.08 * Math.sin(t * 1.1));
    }
  }

  function heroAt(t) {
    const inS5 = t >= 11.95 && t < 13.9;
    const inS9 = t >= 22.8 && t < 24.52;
    hero.visible = inS5 || inS9;
    if (!hero.visible) return;
    const t0 = inS5 ? 12.0 : 22.88;
    const tOut = inS5 ? 13.62 : 24.3;
    const p = drop(t, t0, 0.34, V(540, -300), V(540, 1330));
    const e = cubicIn(seg(t, tOut, tOut + 0.22));
    p.y -= e * 4;
    p.y += 0.05 * Math.sin(t * 1.6);
    hero.position.copy(p);
    hero.scale.setScalar(1.35);
    hero.rotation.set(0.24, -0.6 + (t - t0) * 0.35, 0.02 * Math.sin(t * 1.3));
  }

  const BASE = V(540, 1640);
  function blocksAt(t) {
    const vis = t >= 13.85 && t < 16.2;
    blocks.visible = vis;
    if (!vis) return;
    const e = cubicIn(seg(t, 15.95, 16.18));
    blocks.position.set(BASE.x, BASE.y - e * 3, 0);
    blocks.rotation.set(0.18, -0.45 + 0.12 * Math.sin(t * 0.8), 0);
    blocks.scale.setScalar(1.25);
    blocks.userData.cubes.forEach((c) => {
      const t0 = 14.22 + c.userData.order * 0.085;
      c.visible = t >= t0;
      const k = cubicIn(seg(t, t0, t0 + 0.26));
      let y = lerp(c.userData.y + 6, c.userData.y, k);
      if (t > t0 + 0.26) y += 0.08 * Math.exp(-10 * (t - t0 - 0.26)) * Math.abs(Math.sin(20 * (t - t0 - 0.26)));
      c.position.set(c.userData.x, y, 0);
    });
  }

  const RC = V(540, 1250);
  const HC = V(540, 1365);
  function ringSlot(i, t) {
    const tt = Math.min(t, COLLAPSE);
    const ang = (i * Math.PI) / 3 + 0.35 * (tt - 16.1) + 0.5;
    return { ang, p: new THREE.Vector3(2.25 * Math.cos(ang), -0.7 * Math.sin(ang), 1.1 * Math.sin(ang)).add(RC) };
  }
  function tilesAt(t) {
    const inList = t >= 16.05 && t < 22.85;
    const inBuild = t >= REBUILD - 0.05 && t < 29.0;
    tileGroup.visible = inList || inBuild;
    if (!tileGroup.visible) return;
    tiles.forEach((tile, i) => {
      if (inList) {
        const ti = LIST_T[i];
        tile.visible = t >= ti - 0.06;
        const { ang, p } = ringSlot(i, t);
        const k = expoOut(seg(t, ti - 0.06, ti + 0.42));
        const start = p.clone().sub(RC).multiplyScalar(3).add(RC).add(new THREE.Vector3(0, 0, 6));
        const pos = vlerp(start, p, k);
        let rx = 0.12;
        let ry = (1 - k) * Math.PI * 1.4 + 0.28 * Math.cos(ang);
        let rz = 0.14 * Math.sin(ang * 1.3);
        if (t > COLLAPSE) {
          const u = Math.max(0, t - COLLAPSE - i * 0.035);
          const r = lcg(31 + i * 7);
          pos.x += (r() - 0.5) * 3 * u;
          pos.y += (1.2 + r()) * u - 9 * u * u;
          pos.z += (r() - 0.2) * 2 * u;
          rx += (r() - 0.5) * 9 * u;
          ry += (r() - 0.5) * 7 * u;
          rz += (r() - 0.5) * 8 * u;
        }
        tile.position.copy(pos);
        tile.rotation.set(rx, ry, rz);
        tile.scale.setScalar(1);
      } else {
        tile.visible = true;
        const a = (i * Math.PI) / 3 + Math.PI / 6;
        const target = new THREE.Vector3(1.72 * Math.cos(a), 1.72 * Math.sin(a), 0).add(HC);
        const t0 = REBUILD + i * 0.06;
        const k = expoOut(seg(t, t0, t0 + 0.5));
        const start = new THREE.Vector3(wx(540 + (i - 2.5) * 160), wy(2400), 1.5);
        const pos = vlerp(start, target, k);
        pos.y += 0.05 * Math.sin(t * 1.6 + i);
        const e = cubicIn(seg(t, 28.76, 28.98));
        tile.position.copy(pos.sub(HC).multiplyScalar(1 + e * 0.5).add(HC));
        tile.rotation.set(0.1 * Math.sin(t + i), (1 - k) * Math.PI * 1.5 + 0.12 * Math.sin(t * 0.9 + i), 0.05 * Math.sin(t * 1.2 + i));
        tile.scale.setScalar(0.92);
      }
    });
  }

  function rocketAt(t) {
    const vis = t >= 24.4 && t < 25.8;
    rocket.visible = vis;
    if (!vis) return;
    const a = expoOut(seg(t, 24.45, 24.92));
    const p = vlerp(V(120, 2100), V(470, 1330), a);
    const stall = cubicInOut(seg(t, 24.95, 25.32));
    const fall = cubicIn(seg(t, 25.05, 25.62));
    p.x += fall * 1.2;
    p.y -= fall * 5.5;
    p.y += 0.05 * Math.sin(t * 3);
    rocket.position.copy(p);
    rocket.scale.setScalar(1.15);
    rocket.rotation.set(0.32, -0.5 + t * 0.35, lerp(-Math.PI / 4, -Math.PI * 0.86, stall) + 0.04 * Math.sin(t * 1.7));
    const sput = t < 24.95 ? 1 : (Math.sin(t * 60) > 0.2 ? 0.6 : 0.15) * (1 - seg(t, 24.95, 25.2));
    const fl = (1 + 0.14 * Math.sin(t * 47) + 0.08 * Math.sin(t * 31)) * sput;
    rocket.userData.flame.scale.set(1, Math.max(0.0001, fl), 1);
  }

  function coreAt(t) {
    const vis = t >= 27.2 && t < 29.0;
    core.visible = vis;
    linkGroup.visible = vis;
    if (!vis) return;
    const k = backOut(seg(t, 27.28, 27.68), 2.2);
    const e = cubicIn(seg(t, 28.76, 28.98));
    core.position.copy(HC);
    core.scale.setScalar(Math.max(0.0001, k * 1.05 * (1 - e * 0.3)));
    core.rotation.set(0.12 * Math.sin(t * 0.9), 0.2 * Math.sin(t * 0.7), 0);
    links.forEach((l, i) => {
      const a = (i * Math.PI) / 3 + Math.PI / 6;
      const len = 1.72 * expoOut(seg(t, 27.62 + i * 0.03, 28.0 + i * 0.03));
      l.position.set(HC.x, HC.y, -0.25);
      l.rotation.set(0, 0, a - Math.PI / 2);
      l.scale.set(1, Math.max(0.0001, len * (1 + e * 0.5)), 1);
    });
  }

  // ---------- focus-pull blur + canvas opacity ----------
  // [visible from, until, blur-in start, blur-in end, blur-out start, blur-out end]
  const WIN = [
    [0.1, 3.4, 0.22, 0.5, 3.1, 3.38],
    [3.25, 4.65, 3.3, 3.5, 4.4, 4.62],
    [5.82, 7.8, 5.88, 6.1, 7.55, 7.78],
    [7.62, 9.02, 7.68, 7.95, 8.8, 9.0],
    [8.9, 11.42, 8.95, 9.05, 11.18, 11.4],
    [11.3, 12.2, 11.36, 11.6, 11.96, 12.18],
    [11.95, 13.9, 12.0, 12.15, 13.62, 13.86],
    [13.85, 16.2, 14.2, 14.3, 15.95, 16.18],
    [16.05, 22.85, 16.1, 16.3, 22.55, 22.82],
    [22.8, 24.52, 22.88, 23.0, 24.3, 24.5],
    [24.4, 25.8, 24.45, 24.65, 25.5, 25.75],
    [26.9, 29.0, 26.98, 27.2, 28.76, 28.98],
  ];
  function canvasLook(t) {
    let blur = 0;
    let op = 0;
    WIN.forEach(([a, b, bi0, bi1, bo0, bo1]) => {
      if (t >= a && t < b) {
        blur = Math.max(blur, (t < bi1 ? 12 * (1 - seg(t, bi0, bi1)) : 0) + 18 * seg(t, bo0, bo1));
        op = Math.max(op, 1 - seg(t, bo0 + (bo1 - bo0) * 0.3, bo1));
      }
    });
    return { blur, op };
  }

  const FAST = [[0.2, 0.62], [1.05, 1.62], [2.0, 2.45], [3.08, 3.4], [4.38, 4.65], [5.86, 6.32], [7.52, 8.25], [8.78, 10.15], [11.15, 11.88], [11.94, 12.4],
    [13.6, 13.9], [14.2, 15.5], [15.93, 16.2], ...LIST_T.map((x) => [x - 0.08, x + 0.42]), [21.98, 22.85], [22.86, 23.3], [24.28, 25.78], [26.96, 27.7], [28.74, 29.0]];
  const SHUTTER = 0.5 / 30;
  const SAMPLES = 6;
  const ctx = out.getContext('2d');

  function poseAll(t) {
    s1At(t);
    arrowAt(t);
    s4At(t);
    heroAt(t);
    blocksAt(t);
    tilesAt(t);
    rocketAt(t);
    coreAt(t);
    camera.position.set(0.03 * Math.sin(t * 0.3), 0, CAM_Z);
  }
  const anyVisible = (t) => WIN.some(([a, b]) => t >= a && t < b);

  function renderAt(t) {
    ctx.globalCompositeOperation = 'source-over';
    ctx.globalAlpha = 1;
    ctx.clearRect(0, 0, W, H);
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
