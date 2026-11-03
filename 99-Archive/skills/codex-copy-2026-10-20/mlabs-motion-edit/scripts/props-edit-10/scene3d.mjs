// 3D props for "Motion Edit of MLabs 10" (Surat: ₹5 lakh service free for the first 2 D2C brands), built on the shared kit.
import { V, seg, lerp, backOut, cubicOut, createStage, buildGift, buildCoinBurst, buildHexCell, buildTile, buildBag, buildBulb, buildPin } from './kit3d.mjs';

const OPEN = 2.95;

export async function createScene({ out }) {
  const cues = [];
  // hook: the gift bounces from frame 0 and bursts open on "5 lakh"
  const gift = buildGift();
  const burst = buildCoinBurst(80, 11, { vx: 16, vy0: 6, vy1: 12.5 });
  cues.push({
    obj: gift, t0: 0, t1: 5.46, enter: 'none', focus: false, at: V(540, 1430), scale: 1.12, rot: [0.32, -0.55, 0], wob: 0.5, float: 0, exit: 'none',
    update: (t, o) => {
      // hop before the burst, settle after
      const hop = t < OPEN ? Math.abs(Math.sin(t * 5.2)) * 0.25 * (1 - seg(t, 2.4, OPEN)) : 0;
      o.position.y += hop;
      const k = seg(t, OPEN, OPEN + 0.35);
      const { lid, glow } = gift.userData;
      lid.position.y = gift.userData.top + 0.9 * backOut(k, 1.4) + (t > OPEN ? 0.08 * Math.sin((t - OPEN) * 3) : 0);
      lid.position.x = -1.9 * cubicOut(k);
      lid.rotation.z = 0.9 * cubicOut(k);
      glow.material.opacity = 0.95 * seg(t, OPEN, OPEN + 0.2) * (0.75 + 0.25 * Math.sin(t * 6));
      if (t > 4.26) o.rotation.z += 0.06 * Math.sin((t - 4.26) * 30) * Math.exp(-(t - 4.26) * 5);
    },
  });
  cues.push({ obj: burst, t0: OPEN - 0.02, t1: 5.46, enter: 'none', exit: 'none', focus: false, fadeOut: false, blurOut: false, ghost: true, at: V(0, 0), rot: [0, 0, 0], wob: 0, float: 0, scale: 1, update: (t, o) => { o.position.set(0, 0, 0); o.rotation.set(0, 0, 0); burst.userData.at(t, OPEN, V(540, 1180, 0.6)); } });
  // pehle 2: two seats
  [[175, 1.0], [905, 1.16]].forEach(([x, t0], i) => {
    cues.push({ obj: buildHexCell(`txt:${i + 1}`, 'ink', 0.7), t0, t1: 5.46, enter: 'pop', ein: 0.4, at: V(x, 1330), rot: [0.1, x < 540 ? 0.3 : -0.3, 0], wob: 0.4, float: 0.03, phase: i, exit: 'none', focus: false });
  });

  // agency -> Meta ads -> orders?
  cues.push({ obj: buildTile('meta', 1.4, false), t0: 7.26, t1: 9.02, at: V(540, 1290), scale: 1.7, from: V(540, 2300, 3), spinIn: 2.6, rot: [0.12, -0.3, 0.05], eout: 0.22 });
  cues.push({ obj: buildBag(), t0: 9.04, t1: 11.05, enter: 'drop', ein: 0.5, at: V(540, 1330), scale: 1.3, rot: [0.12, -0.35, 0], eout: 0.22 });
  // phir samajh aaya
  const bulb = buildBulb();
  cues.push({ obj: bulb, t0: 15.9, t1: 17.2, enter: 'fly', ein: 0.45, from: V(540, 2300, 3), spinIn: 3, at: V(540, 1250), scale: 1.35, rot: [0.05, 0, 0], eout: 0.22, update: (t) => bulb.userData.light(seg(t, 16.5, 16.62) * (t < 16.62 ? (Math.sin(t * 90) > 0 ? 1 : 0.2) : 1)) });
  // Surat: problem -> solution
  cues.push({ obj: buildPin('honey'), t0: 30.6, t1: 32.3, enter: 'drop', ein: 0.45, dropH: 7, at: V(540, 1400, 0.2), scale: 0.95, rot: [0.15, -0.3, 0], spin: 0.6, wob: 0.2, float: 0, exit: 'shrink', eout: 0.24 });
  cues.push({ obj: buildHexCell('txt:?', 'red', 0.95), t0: 32.3, t1: 35.56, enter: 'fly', from: V(280, 600, 4), spinIn: Math.PI * 2, ein: 0.42, at: V(280, 1250), rot: [0.1, 0.2, 0], wob: 0.4, float: 0.03, exit: 'shrink', eout: 0.24 });
  cues.push({ obj: buildHexCell('check', 'honey', 0.95), t0: 34.2, t1: 35.56, enter: 'fly', from: V(800, 600, 4), spinIn: Math.PI * 2, ein: 0.42, at: V(800, 1250), rot: [0.1, -0.2, 0], wob: 0.4, float: 0.03, phase: 2, exit: 'shrink', eout: 0.24 });

  const stage = await createStage({ out, cues });
  return { renderAt: stage.renderAt };
}
