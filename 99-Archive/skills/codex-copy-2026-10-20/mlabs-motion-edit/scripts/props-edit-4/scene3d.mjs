// 3D props for "Motion Edit of MLabs 4" (AI competitors), built on the shared kit.
import { V, seg, lerp, createStage, buildHexCell, buildPencil, buildPaper, buildBox, buildCoin } from './kit3d.mjs';

// hook: the AI bee team sits on honey cells, an empty seat waits for "aap"
export const SEATS = [[220, 960], [540, 960], [860, 960], [380, 1240], [700, 1240]];
export const EMPTY = [540, 1520];
export const POP = [-0.15, 0.3, 0.6, 0.9, 1.2];

export async function createScene({ out }) {
  const cues = [];
  SEATS.forEach(([x, y], i) => {
    cues.push({ obj: buildHexCell(null, 'honey', 0.82), t0: POP[i] - 0.05, t1: 4.7, enter: 'pop', ein: 0.4, focus: false, at: V(x, y + 20), rot: [0.1, -0.15, 0], wob: 0.4, float: 0.03, phase: i, exit: 'none' });
  });

  // "sirf content likhne ke liye nahi": a pencil writes on a card
  const paper = buildPaper(6);
  cues.push({ obj: paper, t0: 4.62, t1: 6.85, enter: 'pop', ein: 0.4, at: V(540, 1270), rot: [0.08, -0.18, 0.05], wob: 0.3, float: 0.02, eout: 0.24 });
  const pencil = buildPencil();
  cues.push({
    obj: pencil, t0: 4.72, t1: 6.85, enter: 'none', at: V(540, 1270), exit: 'none', focus: false,
    update: (t, o) => {
      // tip writes zigzag lines across the card, then the pencil is thrown off on "nahi"
      const u = Math.max(0, t - 4.75);
      const line = Math.min(4, Math.floor(u / 0.38));
      const f = (u % 0.38) / 0.38;
      const tipPx = [380 + 300 * f + 8 * Math.sin(f * 40), 1150 + line * 66 + 6 * Math.sin(f * 25)];
      const th = 0.55;
      const s = 0.9;
      const tip = V(tipPx[0], tipPx[1], 0.35);
      o.scale.setScalar(s);
      o.rotation.set(-0.35, 0.2, -th);
      o.position.set(tip.x + 2.33 * s * Math.sin(th), tip.y + 2.33 * s * Math.cos(th), tip.z + 0.8);
      const k = seg(t, 4.72, 4.95);
      o.position.y += (1 - k) * 6;
      const e = seg(t, 6.38, 6.75);
      o.position.x += e * e * 9;
      o.position.y += e * 4;
      o.rotation.z -= e * 3;
    },
  });

  // "competitor ke paas bhi wahi resources": same box + coin on both sides
  [270, 810].forEach((x, i) => {
    cues.push({ obj: buildBox(), t0: 13.55 + i * 0.2, t1: 15.72, enter: 'drop', ein: 0.5, at: V(x, 1290), scale: 1.25, rot: [0.18, x < 540 ? 0.35 : -0.35, 0], float: 0, wob: 0.3, eout: 0.24, focus: i === 0 });
    cues.push({ obj: buildCoin(), t0: 14.46 + i * 0.12, t1: 15.72, enter: 'pop', ein: 0.4, at: V(x, 1000), scale: 1.7, rot: [0.15, 0, 0], spin: 1.6, phase: i * 2, eout: 0.24, focus: false });
  });

  const stage = await createStage({ out, cues });
  return { renderAt: stage.renderAt };
}
