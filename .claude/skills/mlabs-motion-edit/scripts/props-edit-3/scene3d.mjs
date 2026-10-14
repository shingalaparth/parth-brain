// Three.js world for "Motion Edit of MLabs 3" (the profit leak).
// One glass pipe carries revenue (₹ coins) from a funnel to a small PROFIT stack. Five joints leak.
// Every frame is a pure function of HyperFrames time t (no clocks, no Math.random).
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
import { coinFace, glowSprite } from './textures.mjs';

const W = 1080;
const H = 1920;
const FOV = 30;
const CAM_Z = 20;
const PX = H / (2 * CAM_Z * Math.tan((FOV / 2) * Math.PI / 180)); // px per world unit at z = 0 for the default camera
const HONEY = 0xfacc15;
const RED = 0xff5a4e;

// ---------- math ----------
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const seg = (t, a, b) => clamp((t - a) / (b - a));
const lerp = (a, b, k) => a + (b - a) * k;
const smooth = (x) => x * x * (3 - 2 * x);
const expoOut = (x) => (x >= 1 ? 1 : 1 - Math.pow(2, -10 * x));
const cubicIn = (x) => x * x * x;
const cubicInOut = (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2);
const quadInOut = (x) => (x < 0.5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2);
const backOut = (x, s = 1.70158) => 1 + (s + 1) * Math.pow(x - 1, 3) + s * Math.pow(x - 1, 2);
const fract = (x) => x - Math.floor(x);
const hash = (i, s = 0) => fract(Math.sin((i + 1) * 12.9898 + (s + 1) * 78.233) * 43758.5453);
const wx = (px) => (px - W / 2) / PX;
const wy = (py) => (H / 2 - py) / PX;

// ---------- timing (video seconds; the voice starts at 0.2 s) ----------
export const T = {
  boom: 0.6,                                  // "3X"
  open: [3.56, 4.66, 5.68, 6.74, 8.72],       // joint k starts to leak: High CAC / Low ROAS / Heavy discounts / Returns / Team
  leakWord: 11.04,                            // "leak"
  alagIn: 11.95, alagOut: 14.1,               // three brands, three different leaks
  revUp: 16.3, boostA: 17.4,                  // revenue up, then costs up
  gateIn: 21.0, gateOut: 25.8,
  floodA: 28.45, floodB: 28.95,
};
const PAT_A = [1, 0, 0, 1, 0];
const PAT_B = [0, 1, 1, 0, 1];
const PAT_C = [0, 0, 1, 1, 0];

// ---------- layout (system-local units; y = 0 is the funnel neck, down is negative) ----------
const R = 0.36;
const LEN = 3.6;
const JY = [-0.5, -1.1, -1.7, -2.3, -2.9];
const COLLAR_R = R + 0.1;
const NOZZLE_X = -(COLLAR_R + 0.3);
const FUN_TOP = 0.95;
const STACK_BASE = -4.35;
const STACK_H = 0.55;
const STACK_TOP = STACK_BASE + STACK_H;
const TILT = 0.22;
const PA1 = { x: wx(330), y: wy(720), s: 1 };
const PA2 = { x: wx(190), y: wy(860), s: 0.62 };
const PB = { x: wx(540), y: wy(860), s: 0.62 };
const PC = { x: wx(890), y: wy(860), s: 0.62 };

function leakVis(id, k, t) {
  if (id === 'A') {
    if (t < T.open[k]) return 0;
    if (t >= T.alagIn && t < T.alagOut) return PAT_A[k] ? 1 : 0;
    if (t >= T.boostA && t < 20.6) return 1 + 0.6 * smooth(seg(t, T.boostA, T.boostA + 0.9));
    if (t >= 20.6) return 1.2;
    return 1;
  }
  const pat = id === 'B' ? PAT_B : PAT_C;
  const t0 = T.alagIn + 0.18 + (id === 'C' ? 0.12 : 0) + k * 0.05;
  return pat[k] && t >= t0 && t < T.alagOut ? 1 : 0;
}

function leakFrac(id, k, t) {
  if (id === 'A') {
    if (t >= T.alagIn && t < T.alagOut) return PAT_A[k] * 0.3;
    if (t >= T.boostA) return 0.28 + 0.14 * smooth(seg(t, T.boostA, T.boostA + 0.9));
    return 0.28;
  }
  return (id === 'B' ? PAT_B : PAT_C)[k] * 0.3;
}

// ---------- textures ----------
function texFrom(canvasEl) {
  const tex = new THREE.CanvasTexture(canvasEl);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  return tex;
}

function stackTexture() {
  const c = document.createElement('canvas');
  c.width = 128;
  c.height = 128;
  const x = c.getContext('2d');
  const g = x.createLinearGradient(0, 0, 128, 0);
  g.addColorStop(0, '#b8860b');
  g.addColorStop(0.35, '#f7d65a');
  g.addColorStop(0.62, '#e8b92e');
  g.addColorStop(1, '#9a6f08');
  x.fillStyle = g;
  x.fillRect(0, 0, 128, 128);
  x.fillStyle = 'rgba(90,60,0,0.35)';
  for (let i = 0; i < 128; i += 4) x.fillRect(i, 0, 1.5, 128);
  x.fillStyle = 'rgba(60,40,0,0.85)';
  x.fillRect(0, 118, 128, 10);
  x.fillStyle = 'rgba(255,245,190,0.55)';
  x.fillRect(0, 0, 128, 6);
  const tex = new THREE.CanvasTexture(c);
  tex.wrapS = THREE.RepeatWrapping;
  tex.wrapT = THREE.RepeatWrapping;
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 8;
  return tex;
}

// ---------- coins (one instanced mesh for every coin in the scene) ----------
class CoinSwarm {
  constructor(scene, cap) {
    this.cap = cap;
    const geo = new THREE.CylinderGeometry(0.5, 0.5, 0.14, 32, 1);
    geo.rotateX(Math.PI / 2); // face toward +z (the camera)
    const mat = new THREE.MeshStandardMaterial({ map: texFrom(coinFace()), metalness: 0.7, roughness: 0.32, emissive: 0x2a1d00, emissiveIntensity: 0.6 });
    this.mesh = new THREE.InstancedMesh(geo, mat, cap);
    this.mesh.frustumCulled = false;
    this.mesh.count = 0;
    scene.add(this.mesh);
    this.n = 0;
    this.d = new THREE.Object3D();
  }

  begin() {
    this.n = 0;
  }

  add(pos, rx, ry, rz, size) {
    if (this.n >= this.cap || size <= 0.002) return;
    const d = this.d;
    d.position.copy(pos);
    d.rotation.set(rx, ry, rz);
    d.scale.setScalar(size);
    d.updateMatrix();
    this.mesh.setMatrixAt(this.n++, d.matrix);
  }

  end() {
    this.mesh.count = this.n;
    this.mesh.instanceMatrix.needsUpdate = true;
  }
}

// ---------- one pipe system: funnel, glass pipe, five joints, pedestal + coin stack ----------
function buildSystem(id, glowTex) {
  const group = new THREE.Group();
  group.rotation.x = TILT;
  const honey = new THREE.MeshPhysicalMaterial({ color: HONEY, roughness: 0.26, metalness: 0.1, clearcoat: 1, clearcoatRoughness: 0.1 });
  const honeyDS = honey.clone();
  honeyDS.side = THREE.DoubleSide;
  const dark = new THREE.MeshPhysicalMaterial({ color: 0x1d1d1d, roughness: 0.35, metalness: 0.6, clearcoat: 0.7, clearcoatRoughness: 0.2 });
  const steel = new THREE.MeshStandardMaterial({ color: 0xa8adb6, metalness: 1, roughness: 0.28 });

  // funnel (outer honey, darker amber inside)
  const prof = [];
  for (let i = 0; i <= 14; i++) {
    const u = i / 14;
    prof.push(new THREE.Vector2(R + (1.0 - R) * Math.pow(u, 1.7), u * FUN_TOP));
  }
  const funnelGeo = new THREE.LatheGeometry(prof, 56);
  group.add(new THREE.Mesh(funnelGeo, honey));
  group.add(new THREE.Mesh(funnelGeo, new THREE.MeshStandardMaterial({ color: 0x6b4d00, roughness: 0.5, metalness: 0.4, side: THREE.BackSide })));
  const rim = new THREE.Mesh(new THREE.TorusGeometry(1.0, 0.07, 16, 72), honey);
  rim.rotation.x = Math.PI / 2;
  rim.position.y = FUN_TOP;
  group.add(rim);

  // glass pipe + highlight strips
  const glass = new THREE.Mesh(
    new THREE.CylinderGeometry(R, R, LEN, 48, 1, true),
    new THREE.MeshPhysicalMaterial({ color: 0xd9ecff, roughness: 0.04, metalness: 0, transparent: true, opacity: 0.2, side: THREE.DoubleSide, depthWrite: false, clearcoat: 1, envMapIntensity: 1.4 }),
  );
  glass.position.y = -LEN / 2;
  group.add(glass);
  const stripMat = new THREE.MeshBasicMaterial({ color: 0xffffff, transparent: true, opacity: 0.5, depthWrite: false, side: THREE.DoubleSide });
  for (const [th, len] of [[-0.95, 0.2], [0.6, 0.08]]) {
    const strip = new THREE.Mesh(new THREE.CylinderGeometry(R * 1.004, R * 1.004, LEN, 6, 1, true, th, len), stripMat);
    strip.position.y = -LEN / 2;
    group.add(strip);
  }
  for (const y of [0, -LEN]) {
    const c = new THREE.Mesh(new THREE.CylinderGeometry(R + 0.07, R + 0.07, 0.14, 40, 1, true), honeyDS);
    c.position.y = y;
    group.add(c);
    const fl = new THREE.Mesh(new THREE.TorusGeometry(R + 0.07, 0.03, 10, 48), honey);
    fl.rotation.x = Math.PI / 2;
    fl.position.y = y - 0.07;
    group.add(fl);
  }

  // joints (hollow collars: the glass pipe and its coins stay visible through them)
  const joints = JY.map((jy) => {
    const jg = new THREE.Group();
    jg.position.y = jy;
    group.add(jg);
    jg.add(new THREE.Mesh(new THREE.CylinderGeometry(COLLAR_R, COLLAR_R, 0.26, 40, 1, true), honeyDS));
    for (const dy of [-0.13, 0.13]) {
      const flange = new THREE.Mesh(new THREE.TorusGeometry(COLLAR_R, 0.035, 10, 56), honey);
      flange.rotation.x = Math.PI / 2;
      flange.position.y = dy;
      jg.add(flange);
    }
    for (const dy of [-0.06, 0.06]) {
      const ring = new THREE.Mesh(new THREE.TorusGeometry(COLLAR_R + 0.004, 0.014, 8, 56), dark);
      ring.rotation.x = Math.PI / 2;
      ring.position.y = dy;
      jg.add(ring);
    }
    for (let b = 0; b < 8; b++) {
      const a = (b / 8) * Math.PI * 2 + 0.2;
      const bolt = new THREE.Mesh(new THREE.SphereGeometry(0.032, 12, 8), dark);
      bolt.position.set(Math.sin(a) * (COLLAR_R + 0.005), b % 2 ? 0.07 : -0.07, Math.cos(a) * (COLLAR_R + 0.005));
      jg.add(bolt);
    }
    const ledMat = new THREE.MeshStandardMaterial({ color: 0x3a1a18, emissive: RED, emissiveIntensity: 0, roughness: 0.4 });
    const led = new THREE.Mesh(new THREE.TorusGeometry(COLLAR_R + 0.012, 0.03, 10, 56), ledMat);
    led.rotation.x = Math.PI / 2;
    jg.add(led);
    const nozzle = new THREE.Mesh(new THREE.CylinderGeometry(0.085, 0.11, 0.26, 24), steel);
    nozzle.rotation.z = Math.PI / 2;
    nozzle.position.x = -(COLLAR_R + 0.1);
    jg.add(nozzle);
    const mouthMat = new THREE.MeshStandardMaterial({ color: 0x3a1a18, emissive: RED, emissiveIntensity: 0, roughness: 0.4 });
    const mouth = new THREE.Mesh(new THREE.TorusGeometry(0.1, 0.03, 10, 28), mouthMat);
    mouth.rotation.y = Math.PI / 2;
    mouth.position.x = -(COLLAR_R + 0.24);
    jg.add(mouth);
    const glow = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, color: RED, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 0 }));
    glow.scale.set(1.6, 1.6, 1);
    glow.position.x = NOZZLE_X - 0.1;
    jg.add(glow);
    return { ledMat, mouthMat, glow };
  });

  // pedestal + coin stack (PROFIT)
  const pedestal = new THREE.Mesh(new THREE.CylinderGeometry(1.05, 1.15, 0.5, 56), dark);
  pedestal.position.y = STACK_BASE - 0.25;
  group.add(pedestal);
  const pRing = new THREE.Mesh(new THREE.TorusGeometry(1.05, 0.04, 12, 64), honey);
  pRing.rotation.x = Math.PI / 2;
  pRing.position.y = STACK_BASE;
  group.add(pRing);
  const sideTex = stackTexture();
  const sideGeo = new THREE.CylinderGeometry(0.62, 0.62, 1, 56, 1, true);
  sideGeo.translate(0, 0.5, 0);
  const stackSide = new THREE.Mesh(sideGeo, new THREE.MeshStandardMaterial({ map: sideTex, metalness: 0.85, roughness: 0.3 }));
  stackSide.position.y = STACK_BASE;
  group.add(stackSide);
  const stackTop = new THREE.Mesh(new THREE.CircleGeometry(0.62, 56), new THREE.MeshStandardMaterial({ map: texFrom(coinFace()), metalness: 0.8, roughness: 0.3 }));
  stackTop.rotation.x = -Math.PI / 2;
  group.add(stackTop);
  const setStack = (h) => {
    stackSide.scale.y = h;
    stackTop.position.y = STACK_BASE + h + 0.002;
    sideTex.repeat.set(1, Math.max(1, h / 0.1));
  };
  setStack(STACK_H);

  // soft yellow halo behind the pipe
  const halo = new THREE.Sprite(new THREE.SpriteMaterial({ map: glowTex, color: HONEY, transparent: true, depthWrite: false, blending: THREE.AdditiveBlending, opacity: 0.16 }));
  halo.scale.set(7.5, 7.5, 1);
  halo.position.set(0, -1.9, -1.2);
  group.add(halo);

  // audit scanner ring (system A only uses it)
  const gate = new THREE.Group();
  const gRing = new THREE.Mesh(new THREE.TorusGeometry(R + 0.34, 0.035, 12, 72), new THREE.MeshBasicMaterial({ color: 0xffe066, toneMapped: false }));
  gRing.rotation.x = Math.PI / 2;
  const gDisc = new THREE.Mesh(
    new THREE.RingGeometry(R + 0.04, R + 0.34, 72),
    new THREE.MeshBasicMaterial({ color: HONEY, transparent: true, opacity: 0.28, side: THREE.DoubleSide, depthWrite: false, blending: THREE.AdditiveBlending, toneMapped: false }),
  );
  gDisc.rotation.x = -Math.PI / 2;
  gate.add(gRing, gDisc);
  gate.visible = false;
  group.add(gate);

  return { id, group, joints, setStack, gate };
}

export async function createScene({ out, anchorEls }) {
  const glCanvas = document.createElement('canvas');
  glCanvas.width = W;
  glCanvas.height = H;
  const renderer = new THREE.WebGLRenderer({ canvas: glCanvas, alpha: true, antialias: true, preserveDrawingBuffer: true, premultipliedAlpha: true });
  renderer.setPixelRatio(1);
  renderer.setSize(W, H, false);
  renderer.setClearColor(0x000000, 0);
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.NeutralToneMapping;

  const scene = new THREE.Scene();
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), 0.04).texture;
  scene.environmentIntensity = 0.85;
  const camera = new THREE.PerspectiveCamera(FOV, W / H, 0.1, 100);
  camera.position.set(0, 0, CAM_Z);
  const key = new THREE.DirectionalLight(0xfff1d6, 2.3);
  key.position.set(-3.5, 5, 10);
  scene.add(key);
  const rimLight = new THREE.DirectionalLight(0xbcd2ff, 1.6);
  rimLight.position.set(5, 3, -6);
  scene.add(rimLight);
  scene.add(new THREE.HemisphereLight(0xfff2d0, 0x1a1408, 0.55));

  const glowTex = texFrom(glowSprite());
  const sysA = buildSystem('A', glowTex);
  const sysB = buildSystem('B', glowTex);
  const sysC = buildSystem('C', glowTex);
  const systems = [sysA, sysB, sysC];
  systems.forEach((s) => scene.add(s.group));
  const swarm = new CoinSwarm(scene, 760);

  // floating dust (parallax during the dive)
  const dustPos = new Float32Array(90 * 3);
  for (let i = 0; i < 90; i++) {
    dustPos[i * 3] = (hash(i, 40) - 0.5) * 9;
    dustPos[i * 3 + 1] = (hash(i, 41) - 0.5) * 14 - 1;
    dustPos[i * 3 + 2] = -5 + hash(i, 42) * 8;
  }
  const dustGeo = new THREE.BufferGeometry();
  dustGeo.setAttribute('position', new THREE.BufferAttribute(dustPos, 3));
  const dust = new THREE.Points(dustGeo, new THREE.PointsMaterial({ color: 0xfff0b0, size: 0.05, sizeAttenuation: true, transparent: true, opacity: 0.55, depthWrite: false }));
  dust.frustumCulled = false;
  scene.add(dust);

  // warm-up: compile every program once so the first captured frame is not blank
  sysA.gate.visible = true;
  swarm.begin();
  swarm.add(new THREE.Vector3(0, 0, 0), 0, 0, 0, 0.3);
  swarm.end();
  renderer.compile(scene, camera);
  renderer.render(scene, camera);
  sysA.gate.visible = false;

  const tmp = new THREE.Vector3();
  const place = (s, p, scale) => {
    s.group.position.set(p.x, p.y, 0);
    s.group.scale.setScalar(scale);
    s.group.visible = scale > 0.01;
    s.group.updateMatrixWorld(true);
  };

  // ---------- camera ----------
  place(sysA, PA1, 1);
  const focusCam = (local, sx, sy, cz) => {
    const v = sysA.group.localToWorld(new THREE.Vector3(local[0], local[1], 0));
    const ppu = (PX * CAM_Z) / cz;
    return { x: v.x - (sx - W / 2) / ppu, y: v.y + (sy - H / 2) / ppu, z: cz };
  };
  const KEYS = [
    [0.0, focusCam([0, 0.45], 540, 1010, 11.4), (u) => u],
    [0.35, focusCam([0, 0.45], 540, 1010, 11.0), cubicInOut],
    [1.35, focusCam([0, -3.7], 540, 1090, 12.8), quadInOut],
    [3.0, focusCam([0, -3.7], 540, 1090, 12.2), cubicInOut],
    [3.95, { x: 0, y: 0, z: 20 }, quadInOut],
    [16.0, { x: 0, y: 0, z: 20 }, quadInOut],
    [20.6, { x: 0, y: 0, z: 19.0 }, quadInOut],
    [28.9, { x: 0, y: 0, z: 18.4 }, quadInOut],
  ];
  const SHAKES = [[T.boom, 0.28], [T.leakWord, 0.18], [19.62, 0.3]];
  const camAt = (t) => {
    let i = 0;
    while (i < KEYS.length - 2 && t > KEYS[i + 1][0]) i++;
    const [t0, a] = KEYS[i];
    const [t1, b, ease] = KEYS[i + 1];
    const u = ease(seg(t, t0, t1));
    const c = { x: lerp(a.x, b.x, u), y: lerp(a.y, b.y, u), z: lerp(a.z, b.z, u) };
    c.x += 0.03 * Math.sin(t * 0.37);
    c.y += 0.025 * Math.sin(t * 0.51 + 1);
    for (const [ts, amp] of SHAKES) {
      const d = t - ts;
      if (d > 0 && d < 1.2) {
        c.x += amp * Math.exp(-9 * d) * Math.sin(d * 52);
        c.y += amp * 0.7 * Math.exp(-9 * d) * Math.sin(d * 47 + 1);
      }
    }
    return c;
  };

  // ---------- coin emitters ----------
  const emit = (s, lx, ly, lz, rx, ry, rz, size) => {
    tmp.set(lx, ly, lz).applyMatrix4(s.group.matrixWorld);
    swarm.add(tmp, rx, ry, rz, size * s.group.scale.x);
  };
  const keep = (id, t) => (y) => {
    let d = 1;
    for (let k = 0; k < 5; k++) if (y < JY[k]) d *= 1 - leakFrac(id, k, t);
    return d;
  };

  function flowCoins(s, t, active, speed) {
    const count = 64;
    const Lf = LEN + 0.2;
    const thin = keep(s.id, t);
    for (let i = 0; i < count && i < active; i++) {
      const phi = (i + 0.37 * hash(i, 1)) / count;
      const y = -fract((t * speed) / Lf + phi) * Lf;
      if (hash(i, 4) > thin(y)) continue;
      emit(s, (hash(i, 2) - 0.5) * 0.26, y, (hash(i, 3) - 0.5) * 0.22, 0.3 * Math.sin(t * 3 + i), 0.9 * Math.sin(t * 2 + i * 1.7), t * 2 + i, 0.3);
    }
  }

  function rainCoins(s, t, active) {
    const count = 30;
    const top = 6.2;
    const bottom = FUN_TOP - 0.15;
    const span = top - bottom;
    for (let i = 0; i < count && i < active; i++) {
      const phi = (i + hash(i, 5)) / count;
      const y = top - fract((t * 3.6) / span + phi) * span;
      emit(s, (hash(i, 6) - 0.5) * 1.5, y, (hash(i, 7) - 0.5) * 0.5, t * 2.5 + i, t * 1.7 + i * 2, t * 1.3 + i, 0.3);
    }
  }

  function burstCoins(s, t) {
    const a0 = t - T.boom;
    if (a0 < 0 || a0 > 1.2) return;
    for (let i = 0; i < 22; i++) {
      const age = a0 - hash(i, 8) * 0.12;
      if (age < 0) continue;
      const ang = (i / 22) * Math.PI * 2 + hash(i, 9);
      const vx = Math.cos(ang) * (0.8 + 1.8 * hash(i, 10));
      const vy = 3.4 + 2.8 * hash(i, 11);
      const sc = 0.32 * (1 - smooth(seg(age, 0.6, 1.0)));
      emit(s, vx * age, FUN_TOP + vy * age - 4.5 * 2 * age * age, Math.sin(ang) * 0.9 * age, age * 7 + i, age * 5, age * 6 + i, sc);
    }
  }

  function jetCoins(s, t) {
    const P = 1.5;
    for (let k = 0; k < 5; k++) {
      for (let pool = 0; pool < 2; pool++) {
        const M = pool === 0 ? 16 : 10;
        for (let m = 0; m < M; m++) {
          const base = (pool === 0 ? 0 : 0.037) + (m * P) / M + k * 0.11;
          const n = Math.floor((t - base) / P);
          const tl = base + n * P;
          const age = t - tl;
          const st = leakVis(s.id, k, tl);
          if (st <= 0.001) continue;
          if (pool === 1 && st < 1.15) continue;
          const sid = m * 7 + n * 13 + k * 101 + pool * 997;
          const r1 = hash(sid, 20);
          const r2 = hash(sid, 21);
          const r3 = hash(sid, 22);
          const r4 = hash(sid, 23);
          const sp = Math.min(st, 1.6);
          const vx = -(0.55 + 0.8 * r1) * (0.85 + 0.35 * sp);
          const vy = 0.15 + 0.75 * r2;
          const x = NOZZLE_X + vx * age;
          const y = JY[k] + vy * age - 0.5 * 8.2 * age * age;
          const size = (0.22 + 0.08 * r4) * (0.9 + 0.2 * sp) * smooth(seg(age, 0, 0.07));
          emit(s, x, y, (r3 - 0.5) * 0.9 * age, age * (5 + 6 * r1) + m, age * (4 + 5 * r2), age * (6 + 5 * r3), size);
        }
      }
    }
  }

  // ---------- pose everything for time ts ----------
  const poseCamera = (ts) => {
    const c = camAt(ts);
    camera.position.set(c.x, c.y, c.z);
    camera.updateMatrixWorld(true);
  };
  const placeAll = (ts) => {
    const k1 = cubicInOut(seg(ts, 11.8, 12.3));
    const k2 = cubicInOut(seg(ts, 13.95, 14.45));
    const k = k1 * (1 - k2);
    place(sysA, { x: lerp(PA1.x, PA2.x, k), y: lerp(PA1.y, PA2.y, k) }, lerp(1, PA2.s, k));
    const out2 = 1 - cubicIn(seg(ts, 13.95, 14.3));
    // scale around the middle of the system so the pop-in does not slide vertically
    const placeMid = (s, p, scale) => place(s, { x: p.x, y: p.y + (scale - p.s) * 1.95 }, scale);
    placeMid(sysB, PB, PB.s * backOut(seg(ts, 12.0, 12.42)) * out2);
    placeMid(sysC, PC, PC.s * backOut(seg(ts, 12.12, 12.54)) * out2);
  };
  const lights = (s, ts) => {
    s.joints.forEach((j, k) => {
      const vis = leakVis(s.id, k, ts);
      const flash = s.id === 'A' && ts >= T.open[k] ? 5 * Math.exp(-(ts - T.open[k]) * 9) : 0;
      const on = vis > 0 ? Math.min(vis, 1.4) : 0;
      const e = on > 0 ? 1.1 * on + flash + 0.15 * Math.sin(ts * 9 + k) : 0;
      j.ledMat.emissiveIntensity = e;
      j.mouthMat.emissiveIntensity = e;
      j.glow.material.opacity = clamp(0.5 * on + flash * 0.12, 0, 1);
    });
  };
  const GATE_KEYS = [[21.0, 0.45], [22.5, -0.8], [23.2, -1.7], [24.28, -2.6], [25.7, -3.5]];
  const gateY = (t) => {
    if (t <= GATE_KEYS[0][0]) return GATE_KEYS[0][1];
    for (let i = 0; i < GATE_KEYS.length - 1; i++) {
      const [t0, y0] = GATE_KEYS[i];
      const [t1, y1] = GATE_KEYS[i + 1];
      if (t <= t1) return lerp(y0, y1, cubicInOut(seg(t, t0, t1)));
    }
    return GATE_KEYS[GATE_KEYS.length - 1][1];
  };

  const rainActive = (ts) => Math.round(lerp(7, 20, smooth(seg(ts, T.boom, T.boom + 0.5))) + 10 * smooth(seg(ts, T.revUp, T.revUp + 0.7)));
  const flowActive = (ts) => Math.round(lerp(18, 44, smooth(seg(ts, T.boom, T.boom + 0.5))) + 16 * smooth(seg(ts, T.revUp, T.revUp + 0.7)));

  function poseAll(ts) {
    poseCamera(ts);
    placeAll(ts);
    sysA.setStack(STACK_H);
    sysB.setStack(STACK_H);
    sysC.setStack(STACK_H);
    systems.forEach((s) => lights(s, ts));
    const gy = gateY(ts);
    sysA.gate.visible = ts >= T.gateIn - 0.05 && ts < T.gateOut + 0.05;
    sysA.gate.position.y = gy;
    sysA.gate.scale.setScalar(1 + 0.05 * Math.sin(ts * 9));
    dust.position.y = (ts * 0.06) % 14;
    swarm.begin();
    emitAll(ts);
    swarm.end();
  }
  function emitAll(ts) {
    if (sysA.group.visible) {
      rainCoins(sysA, ts, rainActive(ts));
      burstCoins(sysA, ts);
      flowCoins(sysA, ts, flowActive(ts), 3.3);
      jetCoins(sysA, ts);
    }
    for (const s of [sysB, sysC]) {
      if (!s.group.visible) continue;
      rainCoins(s, ts, 8);
      flowCoins(s, ts, 20, 3.3);
      jetCoins(s, ts);
    }
  }

  // ---------- accumulation windows [from, to, shutter in frames] ----------
  const FAST = [
    [0.0, 0.5, 0.6], [0.33, 1.45, 1.0], [0.55, 1.4, 0.7], [2.95, 4.05, 0.8],
    ...T.open.map((o) => [o - 0.05, o + 0.5, 0.6]),
    [10.95, 11.7, 0.6], [11.78, 12.6, 0.8], [13.9, 14.6, 0.8], [16.3, 18.3, 0.6], [19.55, 20.0, 0.7], [28.3, 29.0, 0.7],
  ];
  const SAMPLES = 6;
  const ctx = out.getContext('2d');

  // ---------- DOM anchors (labels that stick to 3D points) ----------
  const proj = (s, local) => {
    tmp.set(local[0], local[1], local[2] || 0).applyMatrix4(s.group.matrixWorld).project(camera);
    return [(tmp.x * 0.5 + 0.5) * W, (1 - (tmp.y * 0.5 + 0.5)) * H];
  };
  const HOPS = [[26.93, 0], [27.2, 3], [27.45, 1], [27.7, 4], [27.95, 2]];
  function updateAnchors(t) {
    poseCamera(t);
    placeAll(t);
    const set = (name, p) => {
      const el = anchorEls[name];
      if (!el) return;
      el.style.setProperty('--px', `${p[0].toFixed(1)}px`);
      el.style.setProperty('--py', `${p[1].toFixed(1)}px`);
    };
    const J = JY.map((jy) => proj(sysA, [COLLAR_R + 0.04, jy, 0]));
    JY.forEach((jy, k) => {
      set(`j${k + 1}`, J[k]);
      set(`n${k + 1}`, proj(sysA, [NOZZLE_X - 0.15, jy, 0]));
    });
    set('z1', proj(sysA, [COLLAR_R + 0.04, (JY[0] + JY[1]) / 2, 0]));
    set('z2', J[2]);
    set('z3', proj(sysA, [COLLAR_R + 0.04, (JY[3] + JY[4]) / 2, 0]));
    set('stk', proj(sysA, [0.75, STACK_TOP, 0]));
    set('fun', proj(sysA, [1.1, 0.7, 0]));
    set('gate', proj(sysA, [R + 0.4, gateY(t), 0]));
    // reticle hops joint to joint, then lands on the third joint
    let from = J[HOPS[0][1]];
    let to = J[HOPS[0][1]];
    let u = 1;
    for (let i = 0; i < HOPS.length; i++) {
      if (t >= HOPS[i][0]) {
        from = J[HOPS[i][1]];
        to = i + 1 < HOPS.length ? J[HOPS[i + 1][1]] : J[HOPS[i][1]];
        u = i + 1 < HOPS.length ? cubicInOut(seg(t, HOPS[i][0] + 0.12, HOPS[i + 1][0])) : 1;
      }
    }
    set('ret', [lerp(from[0], to[0], u) + 6, lerp(from[1], to[1], u)]);
  }

  function renderAt(t) {
    ctx.globalCompositeOperation = 'source-over';
    ctx.globalAlpha = 1;
    ctx.clearRect(0, 0, W, H);
    if (t < T.floodB + 0.05) {
      const win = FAST.find(([a, b]) => t >= a && t <= b);
      const n = win ? SAMPLES : 1;
      if (n > 1) {
        ctx.globalCompositeOperation = 'lighter';
        ctx.globalAlpha = 1 / n;
      }
      const shutter = win ? win[2] / 30 : 0;
      for (let i = 0; i < n; i++) {
        const ts = n > 1 ? t - shutter / 2 + (shutter * i) / (n - 1) : t;
        poseAll(ts);
        renderer.render(scene, camera);
        ctx.drawImage(glCanvas, 0, 0);
      }
      ctx.globalCompositeOperation = 'source-over';
      ctx.globalAlpha = 1;
    }
    updateAnchors(t);
    const blur = 14 * smooth(seg(t, T.floodA, T.floodB));
    out.style.filter = blur > 0.25 ? `blur(${blur.toFixed(2)}px)` : 'none';
    out.style.opacity = t < T.floodB ? '1' : '0';
  }

  return { renderAt };
}
