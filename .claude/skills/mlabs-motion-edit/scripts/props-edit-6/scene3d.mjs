// 3D props for "Motion Edit of MLabs 6" (D2C infrastructure gaps), built on the shared kit (kit3d.mjs).
import { THREE, V, seg, lerp, cubicInOut, PX, createStage, buildBox, buildTile, buildCoin, buildBag, buildTruck, buildQuestion, buildHexCell } from './kit3d.mjs';

// honeycomb: D2C core + six systems (flat-top cells, neighbours at 30° + 60°·k)
const C = [540, 1260];
const R = 0.9;
const D = 290;
const ANG = [90, 30, -30, 270, 210, 150];
export const COMB = {
  rPx: R * PX,
  slots: ANG.map((a) => [C[0] + D * Math.cos((a * Math.PI) / 180), C[1] - D * Math.sin((a * Math.PI) / 180)]),
};
const LIST = [16.12, 16.76, 17.44, 18.28, 18.98, 19.9];
const KINDS = ['ads', 'tracking', 'automation', 'fulfilment', 'data', 'retention'];

export async function createScene({ out }) {
  const cues = [];
  const ROT = [0.18, -0.25, 0];

  // hook: product box floats from frame 0, inventory drops under it
  const hero = buildBox();
  cues.push({
    obj: hero, t0: 0, t1: 4.62, enter: 'none', focus: false, at: V(540, 1072), rot: ROT, float: 0, wob: 0, eout: 0.22,
    update: (t, o) => {
      const k = cubicInOut(seg(t, 1.2, 1.55));
      o.position.y += (1 - k) * (0.5 + 0.12 * Math.sin(t * 2.2));
      o.rotation.y += (1 - k) * (Math.sin(t * 1.6) * 0.9 + 0.6);
      if (t > 3.94) o.rotation.z += 0.07 * Math.sin((t - 3.94) * 28) * Math.exp(-(t - 3.94) * 4);
    },
  });
  const STACK = [[268, 1500], [540, 1500], [812, 1500], [404, 1286], [676, 1286]];
  STACK.forEach(([x, y], i) => {
    const t0 = 1.0 + i * 0.07;
    cues.push({
      obj: buildBox(), t0, t1: 4.62, enter: 'drop', ein: 0.5, at: V(x, y), rot: ROT, float: 0, wob: 0, eout: 0.22, focus: false,
      update: (t, o) => {
        if (t > 3.94) o.rotation.z += 0.05 * Math.sin((t - 3.94) * 26 + i) * Math.exp(-(t - 3.94) * 4);
      },
    });
  });

  // questions: Meta tile, budget coin, orders bag, delivery truck
  cues.push({ obj: buildTile('meta', 1.4, false), t0: 4.6, t1: 6.2, at: V(540, 1270), scale: 1.9, from: V(540, 2300, 3), spinIn: 2.6, rot: [0.12, -0.3, 0.05], eout: 0.24 });
  cues.push({ obj: buildCoin(), t0: 6.16, t1: 7.42, enter: 'pop', ein: 0.4, at: V(540, 1260), scale: 2.6, rot: [0.15, 0, 0], spin: 2.4, eout: 0.22 });
  cues.push({ obj: buildBag(), t0: 7.36, t1: 8.66, enter: 'drop', ein: 0.5, at: V(540, 1300), scale: 1.35, rot: [0.12, -0.35, 0], eout: 0.22 });
  const truck = buildTruck();
  cues.push({
    obj: truck, t0: 8.6, t1: 11.42, at: V(560, 1360), from: V(-560, 1360), spinIn: 0, ein: 0.7, scale: 1.1, rot: [0.1, -0.5, 0], wob: 0.3, float: 0.03, exit: 'right', eout: 0.32,
    update: (t, o) => {
      const dist = o.position.x - V(560, 1360).x;
      truck.userData.wheels.forEach((w) => (w.rotation.z = -dist / (0.36 * 1.1)));
      o.position.y += 0.03 * Math.abs(Math.sin(t * 9));
    },
  });
  cues.push({ obj: buildQuestion(), t0: 11.48, t1: 13.12, at: V(540, 1330), scale: 1.55, spinIn: 4, rot: [0.05, 0, 0], eout: 0.22 });

  // honeycomb
  const core = buildHexCell('txt:D2C', 'ink', R);
  const pulse = (t, i) => (t > 20.7 && t < 23 ? 1 + 0.06 * Math.max(0, Math.sin((t - 20.7) * 7 - i * 0.7)) * (1 - seg(t, 22.5, 23)) : 1);
  cues.push({ obj: core, t0: 13.3, t1: 28.6, enter: 'pop', ein: 0.45, at: V(C[0], C[1]), rot: [0.08, -0.12, 0], wob: 0.4, float: 0.03, exit: 'shrink', eout: 0.3, update: (t, o) => o.scale.multiplyScalar(pulse(t, -1)) });
  KINDS.forEach((kind, i) => {
    const cell = buildHexCell(kind, 'honey', R);
    const [x, y] = COMB.slots[i];
    const gap = i === 1 || i === 5;
    const base = { obj: cell, at: V(x, y), rot: [0.08, -0.12, 0], wob: 0.4, float: 0.03, phase: i, update: (t, o) => o.scale.multiplyScalar(pulse(t, i)) };
    cues.push({ ...base, t0: LIST[i] - 0.06, t1: gap ? 23.62 : 28.6, from: V(x, y - 700, 4), ein: 0.42, spinIn: Math.PI * 2, exit: 'shrink', eout: 0.3 });
    if (gap) cues.push({ ...base, t0: i === 1 ? 26.4 : 26.52, t1: 28.6, enter: 'drop', ein: 0.45, dropH: 7, exit: 'shrink', eout: 0.3 });
  });

  const stage = await createStage({ out, cues, shakes: [[3.94, 0.22, 0.55]] });
  return { renderAt: stage.renderAt };
}
