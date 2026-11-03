// Three.js props for the MlabsGrowth "Brand before ads" reel.
// Every frame is a pure function of HyperFrames time: sceneAt(t) poses the props,
// renderAt(t) renders (with sub-frame accumulation on fast beats) into the output canvas.
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { cardFace, glyph, coinFace, glowSprite } from './textures.mjs';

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
function goldMat() {
  return new THREE.MeshStandardMaterial({ color: 0xe0aa2e, metalness: 1, roughness: 0.28 });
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

const LENS_R = 1.13;
function buildMagnifier() {
  const g = new THREE.Group();
  const rim = new THREE.Mesh(new THREE.TorusGeometry(1.25, 0.12, 32, 120), inkMat());
  g.add(rim);
  const inner = new THREE.Mesh(new THREE.TorusGeometry(1.13, 0.028, 12, 120), honeyMat());
  g.add(inner);
  const handle = new THREE.Group();
  handle.rotation.z = Math.PI / 4 + Math.PI; // points down-right
  const collar = new THREE.Mesh(new THREE.CylinderGeometry(0.19, 0.19, 0.32, 40), honeyMat());
  collar.position.y = 1.55;
  const grip = new THREE.Mesh(new THREE.CylinderGeometry(0.15, 0.17, 1.9, 40), inkMat());
  grip.position.y = 2.65;
  const cap = new THREE.Mesh(new THREE.SphereGeometry(0.17, 32, 16), inkMat());
  cap.position.y = 3.6;
  handle.add(collar, grip, cap);
  g.add(handle);
  const glassMesh = new THREE.Mesh(
    new THREE.CircleGeometry(1.14, 96),
    new THREE.MeshPhysicalMaterial({ color: 0xfff6d0, transparent: true, opacity: 0.1, roughness: 0.04, clearcoat: 1, depthWrite: false }),
  );
  g.add(glassMesh);
  const gleam = new THREE.Mesh(new THREE.TorusGeometry(0.92, 0.03, 8, 64, Math.PI * 0.38), new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.7 }));
  gleam.rotation.z = Math.PI * 0.55;
  g.add(gleam);
  shadowed(g);
  glassMesh.castShadow = false;
  gleam.castShadow = false;
  return g;
}

function buildBubble(w, h, mat, tail) {
  const geo = new THREE.ExtrudeGeometry(roundedRectShape(w, h, 0.42, tail), {
    depth: 0.28, bevelEnabled: true, bevelThickness: 0.12, bevelSize: 0.1, bevelSegments: 8, curveSegments: 24,
  });
  geo.translate(0, 0, -0.14);
  return new THREE.Mesh(geo, mat);
}

function buildBubbles() {
  const g = new THREE.Group();
  const yellow = new THREE.Group();
  yellow.add(buildBubble(2.5, 1.55, honeyMat(), 'left'));
  for (const [y, len] of [[0.22, 1.5], [-0.22, 1.0]]) {
    const bar = new THREE.Mesh(new THREE.CapsuleGeometry(0.09, len, 8, 16), inkMat());
    bar.rotation.z = Math.PI / 2;
    bar.position.set(-0.75 + len / 2 + 0.08, y, 0.3);
    yellow.add(bar);
  }
  const ink = new THREE.Group();
  ink.add(buildBubble(2.2, 1.35, inkMat(), 'right'));
  const dots = [];
  for (let i = 0; i < 3; i++) {
    const d = new THREE.Mesh(new THREE.SphereGeometry(0.15, 32, 16), new THREE.MeshPhysicalMaterial({ color: 0xffffff, roughness: 0.25, clearcoat: 1 }));
    d.position.set(-0.5 + i * 0.5, 0, 0.32);
    ink.add(d);
    dots.push(d);
  }
  ink.userData.dots = dots;
  g.add(yellow, ink);
  g.userData = { yellow, ink };
  shadowed(g);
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

function buildBulb(glowTex) {
  const g = new THREE.Group();
  const glassProf = [[0.001, 1.6], [0.45, 1.55], [0.8, 1.3], [0.95, 0.9], [0.93, 0.48], [0.78, 0.12], [0.55, -0.22], [0.44, -0.52], [0.43, -0.72]];
  const glassMat = new THREE.MeshPhysicalMaterial({
    color: 0xffffff, transparent: true, opacity: 0.24, roughness: 0.04, clearcoat: 1, side: THREE.DoubleSide, depthWrite: false,
    emissive: 0xffd54a, emissiveIntensity: 0,
  });
  const glass = new THREE.Mesh(new THREE.LatheGeometry(glassProf.map(([x, y]) => new THREE.Vector2(x, y)), 72), glassMat);
  g.add(glass);
  const baseProf = [[0.43, -0.7]];
  for (let i = 0; i < 6; i++) {
    baseProf.push([0.47, -0.76 - i * 0.11], [0.43, -0.81 - i * 0.11]);
  }
  baseProf.push([0.38, -1.42], [0.18, -1.55], [0.001, -1.58]);
  const base = new THREE.Mesh(
    new THREE.LatheGeometry(baseProf.map(([x, y]) => new THREE.Vector2(x, y)), 64),
    new THREE.MeshStandardMaterial({ color: 0x2b2b2b, metalness: 0.85, roughness: 0.32 }),
  );
  g.add(base);
  const collar = new THREE.Mesh(new THREE.TorusGeometry(0.45, 0.05, 16, 64), honeyMat());
  collar.rotation.x = Math.PI / 2;
  collar.position.y = -0.72;
  g.add(collar);
  const filMat = new THREE.MeshBasicMaterial({ color: 0x6a6a6a });
  const curve = new THREE.CatmullRomCurve3([
    new THREE.Vector3(-0.22, -0.5, 0), new THREE.Vector3(-0.24, 0.35, 0), new THREE.Vector3(-0.12, 0.55, 0.02),
    new THREE.Vector3(0, 0.38, 0), new THREE.Vector3(0.12, 0.55, -0.02), new THREE.Vector3(0.24, 0.35, 0), new THREE.Vector3(0.22, -0.5, 0),
  ]);
  const fil = new THREE.Mesh(new THREE.TubeGeometry(curve, 96, 0.022, 10, false), filMat);
  fil.material.toneMapped = false;
  g.add(fil);
  const glow = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, transparent: true, depthWrite: false, opacity: 0 }));
  glow.scale.set(6.5, 6.5, 1);
  glow.position.y = 0.6;
  g.add(glow);
  shadowed(g);
  glass.castShadow = false;
  fil.castShadow = false;
  g.userData = { glassMat, filMat, glow };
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

function buildCoin(faceMat, sideMat) {
  const m = new THREE.Mesh(new THREE.CylinderGeometry(0.5, 0.5, 0.1, 64, 1), [sideMat, faceMat, faceMat]);
  m.castShadow = true;
  return m;
}

function buildSeesaw() {
  const g = new THREE.Group();
  const cone = new THREE.Mesh(new THREE.ConeGeometry(0.72, 1.3, 72), inkMat());
  g.add(cone);
  const plank = new THREE.Group();
  const board = new THREE.Mesh(new RoundedBoxGeometry(5.3, 0.09, 0.55, 3, 0.04), inkMat());
  board.position.y = 0.045;
  plank.add(board);
  const big = new THREE.Mesh(new THREE.SphereGeometry(0.78, 64, 32), inkMat());
  const small = new THREE.Mesh(new THREE.SphereGeometry(0.22, 48, 24), honeyMat());
  plank.add(big, small);
  g.add(plank);
  g.userData = { cone, plank, big, small };
  shadowed(g);
  return g;
}

// ---------- scene ----------
export async function createScene({ out, lens, lensInner, bulbGlow }) {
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

  const rocket = buildRocket();
  const mag = buildMagnifier();
  const bubbles = buildBubbles();
  const card = buildCard();
  const tileKinds = [['instagram', true], ['facebook', false], ['youtube', false], ['shopify', true], ['google', false], ['whatsapp', false]];
  const tiles = tileKinds.map(([k, y]) => buildTile(k, 1.4, y));
  const tileGroup = new THREE.Group();
  tiles.forEach((t) => tileGroup.add(t));
  const glowTex = texFrom(glowSprite());
  const bulb = buildBulb(glowTex);
  const qmark = buildQuestion();
  const meta = buildTile('meta', 1.6, false);
  const gads = buildTile('gads', 1.6, true);
  const adTiles = new THREE.Group();
  adTiles.add(meta, gads);
  const coinFaceMat = new THREE.MeshStandardMaterial({ map: texFrom(coinFace()), metalness: 0.75, roughness: 0.3 });
  const coinSide = goldMat();
  const coins = [];
  const coinGroup = new THREE.Group();
  const rnd = lcg(20261013);
  for (let i = 0; i < 13; i++) {
    const c = buildCoin(coinFaceMat, coinSide);
    c.userData = {
      x: lerp(-2.4, 2.4, ((i * 7) % 13) / 12) + (rnd() - 0.5) * 0.5,
      z: lerp(-0.6, 1.4, rnd()),
      t0: 24.92 + i * 0.1 + rnd() * 0.06,
      vy: -1.2 - rnd() * 1.6,
      sx: (rnd() - 0.5) * 9,
      sy: (rnd() - 0.5) * 7,
      sz: (rnd() - 0.5) * 4,
      r0: rnd() * 6.28,
    };
    coins.push(c);
    coinGroup.add(c);
  }
  const seesaw = buildSeesaw();

  const props = [rocket, mag, bubbles, card, tileGroup, bulb, qmark, adTiles, coinGroup, seesaw];
  props.forEach((p) => scene.add(p));

  // warm-up: compile every material once so the first captured frame is not blank
  props.forEach((p) => (p.visible = true));
  renderer.compile(scene, camera);
  renderer.render(scene, camera);
  props.forEach((p) => (p.visible = false));

  // ---------- per-prop state ----------
  function rocketAt(t) {
    const vis = t >= 0 && t < 2.4;
    rocket.visible = vis;
    if (!vis) return;
    const a = expoOut(seg(t, 0.12, 0.95));
    const p = vlerp(V(-300, 2200), V(470, 1235), a);
    p.y += 0.06 * Math.sin(t * 2.3);
    const e = cubicIn(seg(t, 1.9, 2.32));
    p.x += e * 7;
    p.y += e * 7;
    rocket.position.copy(p);
    rocket.scale.setScalar(1.18);
    rocket.rotation.set(0.32, -0.55 + t * 0.35, -Math.PI / 4 + 0.05 * Math.sin(t * 1.7) + (1 - a) * 0.25);
    const fl = 1 + 0.14 * Math.sin(t * 47) + 0.08 * Math.sin(t * 31);
    rocket.userData.flame.scale.set(1, fl, 1);
  }

  function magPose(t) {
    const a = expoOut(seg(t, 2.2, 2.9));
    const b = cubicInOut(seg(t, 2.9, 3.98));
    let p = vlerp(V(1420, 1580), V(780, 815), a);
    p = vlerp(p, V(440, 822), b);
    const e = cubicIn(seg(t, 3.98, 4.28));
    p.x -= e * 3.5;
    p.y -= e * 5;
    const rz = -0.12 + 0.05 * Math.sin(t * 2.1) + (1 - a) * 0.9;
    return { p, rz, s: 1.0 };
  }
  function magAt(t) {
    const vis = t >= 2.1 && t < 4.35;
    mag.visible = vis;
    if (!vis) return;
    const { p, rz, s } = magPose(t);
    mag.position.copy(p);
    mag.rotation.set(0, 0, rz);
    mag.scale.setScalar(s);
  }

  function bubblesAt(t) {
    const vis = t >= 4.2 && t < 6.98;
    bubbles.visible = vis;
    if (!vis) return;
    const { yellow, ink } = bubbles.userData;
    const e = cubicIn(seg(t, 6.62, 6.95));
    const sy = backOut(seg(t, 4.36, 4.9), 2.4);
    yellow.position.copy(V(395, 1370));
    yellow.position.y += 0.08 * Math.sin(t * 1.6) - e * 1.2;
    yellow.scale.setScalar(Math.max(0.0001, sy * (1 + e * 0.15)));
    yellow.rotation.set(-0.12, 0.28, 0.1 + 0.04 * Math.sin(t * 1.3) - (1 - sy) * 0.6);
    const si = backOut(seg(t, 4.62, 5.15), 2.4);
    ink.position.copy(V(705, 1130));
    ink.position.y += 0.08 * Math.sin(t * 1.4 + 1.2) - e * 1.2;
    ink.scale.setScalar(Math.max(0.0001, si * (1 + e * 0.15)));
    ink.rotation.set(-0.1, -0.3, -0.08 + 0.04 * Math.sin(t * 1.2) + (1 - si) * 0.6);
    ink.userData.dots.forEach((d, i) => {
      d.position.y = 0.12 * Math.max(0, Math.sin(t * 7 - i * 0.9));
    });
  }

  function cardAt(t) {
    const vis = t >= 6.8 && t < 8.12;
    card.visible = vis;
    if (!vis) return;
    const a = expoOut(seg(t, 6.85, 7.45));
    const p = vlerp(V(1300, 2250), V(590, 1330), a);
    const e = cubicIn(seg(t, 7.82, 8.1));
    p.y -= e * 6;
    p.y += 0.05 * Math.sin(t * 1.8);
    card.position.copy(p);
    card.scale.setScalar(1.08);
    card.rotation.set(lerp(-0.75, -0.3, a), lerp(0.7, 0.2, a) + 0.05 * Math.sin(t * 1.5), lerp(1.0, 0.4, a));
  }

  const RING_C = V(540, 1190);
  function tilesAt(t) {
    const vis = t >= 7.95 && t < 9.4;
    tileGroup.visible = vis;
    if (!vis) return;
    const e = cubicIn(seg(t, 9.06, 9.34));
    tiles.forEach((tile, i) => {
      const ang = (i * Math.PI) / 3 + 0.55 * (t - 8.0) + 0.3;
      const ring = new THREE.Vector3(2.25 * Math.cos(ang), -0.7 * Math.sin(ang), 1.1 * Math.sin(ang));
      const k = expoOut(seg(t, 7.98 + i * 0.045, 8.6 + i * 0.045));
      const start = ring.clone().multiplyScalar(3.4).add(new THREE.Vector3(0, 0, 3));
      const p = vlerp(start, ring, k).multiplyScalar(1 + e * 1.4).add(RING_C);
      tile.position.copy(p);
      tile.rotation.set(0.12, (1 - k) * Math.PI * 1.3 + 0.28 * Math.cos(ang), 0.14 * Math.sin(ang * 1.3));
      tile.scale.setScalar(1 - e * 0.3);
    });
  }

  function bulbLevel(t) {
    if (t < 9.8) return 0;
    if (t < 9.85) return 0.7;
    if (t < 9.92) return 0.05;
    if (t < 9.97) return 0.9;
    if (t < 10.03) return 0.25;
    return clamp(0.85 + (t - 10.03) * 1.5, 0, 1);
  }
  function bulbAt(t) {
    const vis = t >= 9.15 && t < 11.15;
    bulb.visible = vis;
    if (!vis) return;
    const a = backOut(seg(t, 9.2, 9.82), 1.25);
    const p = vlerp(V(540, 2400), V(540, 1290), a);
    const e = cubicIn(seg(t, 10.86, 11.12));
    p.y -= e * 5;
    p.y += 0.06 * Math.sin(t * 1.9);
    bulb.position.copy(p);
    const u = Math.max(0, t - 9.2);
    bulb.rotation.set(0.05, 0.4 + t * 0.3, 0.3 * Math.exp(-3.5 * u) * Math.sin(8 * u));
    bulb.scale.setScalar(1.12);
    const L = bulbLevel(t);
    const { glassMat, filMat, glow } = bulb.userData;
    glassMat.emissiveIntensity = 0.55 * L;
    glassMat.opacity = 0.24 + 0.18 * L;
    filMat.color.setRGB(lerp(0.42, 1.0, L), lerp(0.42, 0.95, L), lerp(0.42, 0.62, L));
    glow.material.opacity = 0.95 * L;
    glow.scale.setScalar(6.2 + 0.25 * Math.sin(t * 5));
  }

  function qmarkAt(t) {
    const vis = t >= 21.6 && t < 23.45;
    qmark.visible = vis;
    if (!vis) return;
    const a = expoOut(seg(t, 21.74, 22.5));
    const p = vlerp(V(1400, 1150), V(540, 1250), a);
    const e = cubicIn(seg(t, 23.05, 23.38));
    p.x -= e * 5;
    p.y += 0.06 * Math.sin(t * 1.7);
    qmark.position.copy(p);
    qmark.scale.setScalar(1.45);
    qmark.rotation.set(0.05, lerp(-5.2, 0, a) + 0.35 * Math.sin((t - 22.5) * 1.6) * seg(t, 22.3, 22.8), 0.08 * Math.sin(t * 1.1));
  }

  function adTilesAt(t) {
    const vis = t >= 23.1 && t < 25.1;
    adTiles.visible = vis;
    if (!vis) return;
    const e = seg(t, 24.78, 25.05);
    const am = backOut(seg(t, 23.18, 23.62), 1.5);
    meta.position.copy(vlerp(V(330, 2350), V(430, 1440), am));
    meta.position.y += 0.05 * Math.sin(t * 1.6) - e * 2;
    meta.rotation.set(0.28, -0.3, lerp(-1.3, 0.24, am));
    const ag = backOut(seg(t, 23.3, 23.74), 1.5);
    gads.position.copy(vlerp(V(820, 2400), V(655, 1270, 0.4), ag));
    gads.position.y += 0.05 * Math.sin(t * 1.4 + 1) - e * 2;
    gads.rotation.set(0.24, 0.32, lerp(1.1, -0.22, ag));
  }

  function coinsAt(t) {
    const vis = t >= 24.85 && t < 26.9;
    coinGroup.visible = vis;
    if (!vis) return;
    coins.forEach((c) => {
      const d = c.userData;
      const u = t - d.t0;
      c.visible = u >= 0;
      if (u < 0) return;
      c.position.set(d.x, 6.3 + d.vy * u - 4.6 * u * u, d.z);
      c.rotation.set(Math.PI / 2 + d.r0 + d.sx * u, d.sy * u, d.sz * u);
      c.scale.setScalar(1.15);
    });
  }

  const PIVOT = V(540, 1330);
  function seesawAt(t) {
    const vis = t >= 26.7 && t < 30.55;
    seesaw.visible = vis;
    if (!vis) return;
    const { cone, plank, big, small } = seesaw.userData;
    seesaw.position.copy(PIVOT);
    const ac = expoOut(seg(t, 26.75, 27.15));
    cone.position.set(0, lerp(-7, -0.68, ac), 0);
    const pd = seg(t, 26.88, 27.12);
    const pBounce = t > 27.12 ? 0.05 * Math.exp(-9 * (t - 27.12)) * Math.abs(Math.sin(20 * (t - 27.12))) : 0;
    plank.position.set(0, lerp(6, 0, cubicIn(pd)) + pBounce, 0);
    let theta;
    const T1 = 27.45;
    const T2 = 27.9;
    const th1 = -0.17;
    const th2 = 0.13;
    const phase1 = (tt) => th1 + (0 - th1) * damp(tt - T1, 7, 14);
    if (t < T1) theta = 0;
    else if (t < T2) theta = phase1(t);
    else {
      const from = phase1(T2);
      theta = th2 + (from - th2) * damp(t - T2, 4.2, 9);
    }
    plank.rotation.z = theta;
    const bigRest = 0.09 + 0.78;
    const bd = seg(t, 27.2, 27.45);
    const bigBounce = t > T1 ? 0.18 * Math.exp(-8 * (t - T1)) * Math.abs(Math.sin(16 * (t - T1))) : 0;
    big.position.set(0.95, bigRest + lerp(7, 0, cubicIn(bd)) + bigBounce, 0);
    big.visible = t >= 27.2;
    const smallRest = 0.09 + 0.22;
    const sd = seg(t, 27.62, 27.9);
    const smallBounce = t > T2 ? 0.22 * Math.exp(-7 * (t - T2)) * Math.abs(Math.sin(18 * (t - T2))) : 0;
    small.position.set(-2.38, smallRest + lerp(7, 0, cubicIn(sd)) + smallBounce, 0);
    small.visible = t >= 27.62;
    const e = seg(t, 30.15, 30.5);
    seesaw.scale.setScalar(1 + e * 0.06);
  }

  // ---------- blur (focus pulls) + canvas opacity ----------
  const BLURS = [
    (t) => (t < 0.6 ? 16 * (1 - seg(t, 0.12, 0.6)) : 0) + 20 * seg(t, 1.9, 2.25),
    (t) => (t >= 2.1 && t < 4.35 ? 14 * (1 - seg(t, 2.2, 2.6)) + 18 * seg(t, 3.98, 4.25) : 0),
    (t) => (t >= 4.2 && t < 6.98 ? 18 * seg(t, 6.62, 6.92) : 0),
    (t) => (t >= 6.8 && t < 8.12 ? 14 * (1 - seg(t, 6.85, 7.2)) + 18 * seg(t, 7.82, 8.08) : 0),
    (t) => (t >= 7.95 && t < 9.4 ? 12 * (1 - seg(t, 7.98, 8.35)) + 18 * seg(t, 9.06, 9.32) : 0),
    (t) => (t >= 9.15 && t < 11.15 ? 12 * (1 - seg(t, 9.2, 9.55)) + 18 * seg(t, 10.86, 11.1) : 0),
    (t) => (t >= 21.6 && t < 23.45 ? 14 * (1 - seg(t, 21.74, 22.1)) + 18 * seg(t, 23.05, 23.35) : 0),
    (t) => (t >= 23.1 && t < 25.1 ? 10 * (1 - seg(t, 23.18, 23.45)) + 18 * seg(t, 24.78, 25.03) : 0),
    (t) => (t >= 24.85 && t < 26.9 ? 16 * seg(t, 26.6, 26.88) : 0),
    (t) => (t >= 26.7 && t < 30.55 ? 10 * (1 - seg(t, 26.75, 26.98)) + 20 * seg(t, 30.15, 30.45) : 0),
  ];
  const WINDOWS = [[0, 2.4], [2.1, 4.35], [4.2, 6.98], [6.8, 8.12], [7.95, 9.4], [9.15, 11.15], [21.6, 23.45], [23.1, 25.1], [24.85, 26.9], [26.7, 30.55]];
  const FADES = [[1.95, 2.35], [4.0, 4.33], [6.65, 6.96], [7.84, 8.1], [9.08, 9.38], [10.88, 11.13], [23.08, 23.42], [24.8, 25.08], [26.62, 26.88], [30.2, 30.5]];
  function canvasLook(t) {
    let blur = 0;
    let op = 0;
    WINDOWS.forEach(([a, b], i) => {
      if (t >= a && t < b) {
        blur = Math.max(blur, BLURS[i](t));
        op = Math.max(op, 1 - seg(t, FADES[i][0], FADES[i][1]));
      }
    });
    return { blur, op };
  }

  // fast beats get sub-frame accumulation (a real shutter smear)
  const FAST = [[0.1, 0.75], [1.88, 2.4], [2.18, 2.75], [3.96, 4.35], [4.36, 4.95], [6.84, 7.4], [7.8, 8.12], [7.98, 8.7], [9.06, 9.4], [9.2, 9.65], [10.86, 11.15],
    [21.72, 22.45], [23.05, 23.45], [23.18, 23.76], [24.92, 26.9], [26.74, 27.2], [27.2, 27.5], [27.6, 27.95], [27.9, 28.3]];
  const SHUTTER = 0.5 / 30;
  const SAMPLES = 6;
  const ctx = out.getContext('2d');

  function poseAll(t) {
    rocketAt(t);
    magAt(t);
    bubblesAt(t);
    cardAt(t);
    tilesAt(t);
    bulbAt(t);
    qmarkAt(t);
    adTilesAt(t);
    coinsAt(t);
    seesawAt(t);
    camera.position.set(0.03 * Math.sin(t * 0.3), 0, CAM_Z - 0.7 * cubicInOut(seg(t, 26.9, 30.4)));
  }

  function anyVisible(t) {
    return WINDOWS.some(([a, b]) => t >= a && t < b);
  }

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

    // magnifier lens: DOM copy of the S2 text, magnified inside the lens circle
    if (t >= 2.1 && t < 4.35) {
      const { p, s } = magPose(t);
      const cx = W / 2 + p.x * PX;
      const cy = H / 2 - p.y * PX;
      const r = LENS_R * s * PX;
      lens.style.display = 'block';
      lens.style.clipPath = `circle(${r.toFixed(1)}px at ${cx.toFixed(1)}px ${cy.toFixed(1)}px)`;
      lens.style.filter = out.style.filter;
      lens.style.opacity = out.style.opacity;
      lensInner.style.transformOrigin = `${cx.toFixed(1)}px ${cy.toFixed(1)}px`;
      lensInner.style.transform = 'scale(1.3)';
    } else {
      lens.style.display = 'none';
    }
    // warm room glow while the bulb is on
    bulbGlow.style.opacity = (t >= 9.15 && t < 11.15 ? 0.85 * bulbLevel(t) * (1 - seg(t, 10.86, 11.12)) : 0).toFixed(3);
  }

  return { renderAt };
}
