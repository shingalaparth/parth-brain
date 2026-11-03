// 3D props for "Motion Edit of MLabs 8" (Surat D2C: traffic vs orders), built on the shared kit.
import { V, seg, clamp, backOut, rr, createStage, buildTile, buildFunnel, buildBox, buildPhone, buildTruck, buildHexCell } from './kit3d.mjs';

const INK = '#131313';
const Y = '#FACC15';

// simple product page; a "right product" tick lands at 7.6
function storeScreen(ctx, t, W, H) {
  ctx.fillStyle = '#fbf8f0';
  ctx.fillRect(0, 0, W, H);
  ctx.fillStyle = '#ffffff';
  ctx.fillRect(0, 0, W, 170);
  ctx.fillStyle = INK;
  ctx.font = '700 26px Montserrat';
  ctx.textBaseline = 'middle';
  ctx.fillText('9:41', 40, 42);
  ctx.font = '800 38px Montserrat';
  ctx.fillText('your-store', 40, 118);
  ctx.lineWidth = 7;
  ctx.strokeStyle = INK;
  ctx.beginPath();
  ctx.moveTo(W - 120, 100); ctx.lineTo(W - 104, 100); ctx.lineTo(W - 92, 140); ctx.lineTo(W - 52, 140); ctx.lineTo(W - 44, 110); ctx.lineTo(W - 100, 110);
  ctx.stroke();
  // product grid: four products, one gets picked
  const pick = seg(t, 7.5, 7.8);
  [[40, 210], [330, 210], [40, 610], [330, 610]].forEach(([x, y], i) => {
    const sel = i === 1;
    ctx.fillStyle = '#ffffff';
    rr(ctx, x, y, 250, 360, 26);
    ctx.fill();
    if (sel && pick > 0) {
      ctx.lineWidth = 10 * pick;
      ctx.strokeStyle = INK;
      ctx.stroke();
    }
    ctx.fillStyle = i % 2 ? Y : '#efe6cf';
    rr(ctx, x + 20, y + 20, 210, 200, 18);
    ctx.fill();
    ctx.strokeStyle = INK;
    ctx.lineWidth = 7;
    ctx.strokeRect(x + 85, y + 80, 80, 80);
    ctx.fillStyle = '#d9d0bd';
    rr(ctx, x + 20, y + 245, 170, 22, 11);
    ctx.fill();
    rr(ctx, x + 20, y + 285, 110, 22, 11);
    ctx.fill();
    if (sel && pick > 0) {
      const k = backOut(pick, 2.4);
      ctx.save();
      ctx.translate(x + 220, y + 30);
      ctx.scale(k, k);
      ctx.fillStyle = Y;
      ctx.beginPath();
      ctx.arc(0, 0, 40, 0, Math.PI * 2);
      ctx.fill();
      ctx.lineWidth = 7;
      ctx.strokeStyle = INK;
      ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(-17, 1); ctx.lineTo(-5, 14); ctx.lineTo(18, -12);
      ctx.stroke();
      ctx.restore();
    }
  });
  // add to cart
  ctx.fillStyle = INK;
  rr(ctx, 40, 1040, W - 80, 110, 55);
  ctx.fill();
  ctx.fillStyle = Y;
  ctx.font = '800 40px Montserrat';
  ctx.textAlign = 'center';
  ctx.fillText('Add to cart', W / 2, 1097);
  ctx.textAlign = 'left';
}

export const STEPS = [[200, 1180], [540, 1180], [880, 1180]];

export async function createScene({ out }) {
  const cues = [];
  // hook: Meta sends traffic into the funnel, one lonely order drops out
  cues.push({ obj: buildTile('meta', 1.4, false), t0: 0, t1: 6.72, enter: 'none', focus: false, at: V(205, 870), scale: 0.95, rot: [0.1, 0.4, -0.08], eout: 0.22 });
  cues.push({ obj: buildFunnel(), t0: 0, t1: 6.72, enter: 'none', focus: false, at: V(560, 1215), scale: 0.72, rot: [0.42, 0, 0], wob: 0.3, float: 0.02, eout: 0.22 });
  cues.push({ obj: buildBox(), t0: 5.45, t1: 6.72, enter: 'drop', ein: 0.5, dropH: 1.6, at: V(560, 1560), scale: 0.75, rot: [0.2, -0.4, 0], eout: 0.22, focus: false });
  // store page
  const phone = buildPhone(storeScreen);
  cues.push({ obj: phone, t0: 6.8, t1: 11.18, at: V(540, 1290), scale: 0.72, from: V(540, 2400, 2), spinIn: 1.4, rot: [0.04, -0.1, 0], wob: 0.4, float: 0.04, eout: 0.24, update: (t) => phone.userData.paint(t) });
  // COD + delivery
  const truck = buildTruck();
  cues.push({
    obj: truck, t0: 11.2, t1: 14.72, at: V(560, 1380), from: V(-560, 1380), spinIn: 0, ein: 0.7, scale: 1.05, rot: [0.1, -0.5, 0], wob: 0.3, float: 0.02, exit: 'right', eout: 0.32,
    update: (t, o) => {
      const dist = o.position.x - V(560, 1380).x;
      truck.userData.wheels.forEach((w) => (w.rotation.z = -dist / (0.36 * 1.05)));
    },
  });
  // ek problem pakdo, solve karo, phir scale karo
  [['target', 33.28], ['check', 34.26], ['bolt', 35.06]].forEach(([kind, t0], i) => {
    const [x, y] = STEPS[i];
    cues.push({ obj: buildHexCell(kind, i === 2 ? 'ink' : 'honey', 0.72), t0, t1: 35.82, enter: 'fly', from: V(x, y - 700, 4), spinIn: Math.PI * 2, ein: 0.42, at: V(x, y), rot: [0.1, -0.15, 0], wob: 0.4, float: 0.03, phase: i, exit: 'shrink', eout: 0.24, focus: i === 0 });
  });

  const stage = await createStage({ out, cues });
  return { renderAt: stage.renderAt };
}
