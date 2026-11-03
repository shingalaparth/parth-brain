// 3D props for "Motion Edit of MLabs 9" (Surat doctors: OPD interruptions), built on the shared kit.
import { V, seg, lerp, clamp, cubicInOut, rr, createStage, buildPhone, buildClock, buildCalendar, buildTile } from './kit3d.mjs';

const INK = '#131313';
const Y = '#FACC15';
const RED = '#ff5a4e';

// light "incoming call" screen
function callScreen(ctx, t, W, H) {
  ctx.fillStyle = '#fbf8f0';
  ctx.fillRect(0, 0, W, H);
  ctx.fillStyle = INK;
  ctx.font = '700 26px Montserrat';
  ctx.textBaseline = 'middle';
  ctx.fillText('9:41', 40, 42);
  ctx.textAlign = 'center';
  ctx.font = '600 30px Montserrat';
  ctx.fillStyle = '#8b8270';
  ctx.fillText('Incoming call…', W / 2, 200);
  // pulsing rings
  for (let i = 0; i < 3; i++) {
    const u = (t * 0.9 + i / 3) % 1;
    ctx.strokeStyle = `rgba(250,204,21,${(1 - u) * 0.9})`;
    ctx.lineWidth = 10;
    ctx.beginPath();
    ctx.arc(W / 2, 440, 110 + u * 150, 0, Math.PI * 2);
    ctx.stroke();
  }
  ctx.fillStyle = Y;
  ctx.beginPath();
  ctx.arc(W / 2, 440, 110, 0, Math.PI * 2);
  ctx.fill();
  ctx.strokeStyle = INK;
  ctx.lineWidth = 8;
  ctx.stroke();
  ctx.fillStyle = INK;
  ctx.font = '800 110px Montserrat';
  ctx.fillText('R', W / 2, 448);
  ctx.font = '800 58px Montserrat';
  ctx.fillText('Reception', W / 2, 650);
  ctx.font = '600 32px Montserrat';
  ctx.fillStyle = '#8b8270';
  ctx.fillText('OPD desk', W / 2, 710);
  // buttons
  const b = 1 + 0.06 * Math.sin(t * 12);
  [[W / 2 - 150, RED], [W / 2 + 150, '#2f9e5b']].forEach(([x, c], i) => {
    ctx.save();
    ctx.translate(x, 1050);
    ctx.scale(i ? b : 1, i ? b : 1);
    ctx.fillStyle = c;
    ctx.beginPath();
    ctx.arc(0, 0, 70, 0, Math.PI * 2);
    ctx.fill();
    ctx.strokeStyle = '#ffffff';
    ctx.lineWidth = 12;
    ctx.lineCap = 'round';
    ctx.beginPath();
    ctx.arc(0, i ? -4 : 6, 34, i ? Math.PI * 0.15 : Math.PI * 1.15, i ? Math.PI * 0.85 : Math.PI * 1.85);
    ctx.stroke();
    ctx.restore();
  });
  ctx.textAlign = 'left';
}

// slot grid: two bookings collide on "confuse"
function slots(ctx, t, W, H) {
  ctx.fillStyle = INK;
  ctx.font = '800 34px Montserrat';
  ctx.textBaseline = 'top';
  ctx.fillText('OPD SLOTS', 30, 18);
  const times = ['10:00', '10:30', '11:00', '11:30', '12:00', '12:30'];
  const clash = seg(t, 15.5, 15.9);
  times.forEach((tm, i) => {
    const c = i % 2;
    const r = Math.floor(i / 2);
    const x = 30 + c * 240;
    const y = 80 + r * 104;
    ctx.fillStyle = '#efe9db';
    rr(ctx, x, y, 220, 88, 16);
    ctx.fill();
    ctx.fillStyle = '#7d766a';
    ctx.font = '700 26px Montserrat';
    ctx.fillText(tm, x + 16, y + 12);
    if ([0, 3, 4].includes(i)) {
      ctx.fillStyle = Y;
      rr(ctx, x + 110, y + 14, 96, 60, 12);
      ctx.fill();
    }
    if (i === 2) {
      ctx.fillStyle = RED;
      rr(ctx, x + 96 - 20 * clash, y + 10, 110, 34, 10);
      ctx.fill();
      ctx.globalAlpha = clash;
      rr(ctx, x + 96 + 10 * clash, y + 44, 110, 34, 10);
      ctx.fill();
      ctx.globalAlpha = 1;
      if (clash > 0.5) {
        ctx.fillStyle = '#ffffff';
        ctx.font = '800 30px Montserrat';
        ctx.fillText('!', x + 140, y + 26);
      }
    }
  });
}

const PK = [[0, 540, 1300, 0.78], [4.0, 540, 1300, 0.78], [4.5, 850, 1560, 0.42], [8.5, 850, 1560, 0.42]];
function keyed(t, keys) {
  if (t <= keys[0][0]) return keys[0].slice(1);
  for (let i = 0; i < keys.length - 1; i++) {
    const a = keys[i];
    const b = keys[i + 1];
    if (t <= b[0]) {
      const k = cubicInOut(seg(t, a[0], b[0]));
      return a.slice(1).map((v, j) => lerp(v, b[j + 1], k));
    }
  }
  return keys[keys.length - 1].slice(1);
}

export async function createScene({ out }) {
  const cues = [];
  const phone = buildPhone(callScreen);
  cues.push({
    obj: phone, t0: 0, t1: 8.7, enter: 'none', focus: false, at: V(540, 1300), eout: 0.22,
    update: (t, o, { e }) => {
      const [x, y, s] = keyed(t, PK);
      o.position.copy(V(x, y));
      o.position.y -= e * e * 6;
      o.scale.setScalar(s);
      // vibrate in bursts (ringing)
      const ring = Math.sin(t * 2 * Math.PI * 1.25) > 0 ? 1 : 0.15;
      const j = 0.05 * ring;
      o.position.x += j * Math.sin(t * 95);
      o.rotation.set(0.05, -0.12 + 0.03 * Math.sin(t * 0.8), 0.06 * ring * Math.sin(t * 80));
      phone.userData.paint(t);
    },
  });
  // replies late / slots confuse
  const clock = buildClock();
  cues.push({ obj: clock, t0: 13.66, t1: 15.12, enter: 'pop', ein: 0.4, at: V(540, 1250), scale: 1.6, rot: [0.08, -0.2, 0.05], eout: 0.22, update: (t) => clock.userData.set((t - 13.66) * 1.6) });
  const cal = buildCalendar(slots);
  cues.push({ obj: cal, t0: 15.1, t1: 16.58, enter: 'fly', ein: 0.45, from: V(540, 2300, 3), spinIn: 1.2, at: V(540, 1260), scale: 1.25, rot: [0.08, -0.18, 0], eout: 0.22, update: (t) => cal.userData.paint(t) });

  const stage = await createStage({ out, cues });
  return { renderAt: stage.renderAt };
}
