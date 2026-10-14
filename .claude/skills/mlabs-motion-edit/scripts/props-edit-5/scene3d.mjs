// 3D props for "Motion Edit of MLabs 5" (AI assistant in your pocket), built on the shared kit.
// The hero is one phone whose screen is a live chat painted per frame (pure function of t).
import { V, seg, lerp, clamp, cubicInOut, backOut, rr, createStage, buildPhone, buildTile, buildClock } from './kit3d.mjs';

const INK = '#131313';
const Y = '#FACC15';

// phone path: [t, x, y, scale, rotY]
const PK = [
  [0, 540, 1430, 0.95, -0.1], [0.7, 540, 1345, 0.95, -0.12], [3.25, 540, 1335, 0.95, -0.06], [3.42, 540, 1470, 0.95, -0.06], [3.7, 540, 1330, 0.95, -0.08],
  [4.05, 540, 1330, 0.95, -0.08], [4.5, 540, 1300, 1.13, 0], [8.3, 540, 1300, 1.13, 0], [8.75, 540, 1190, 0.6, -0.12], [13.0, 540, 1190, 0.6, -0.12],
];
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

// ---------- chat screen ----------
const MSGS = [
  { t: 0.7, who: 'ai', text: 'Namaste! Business ke baare mein kuch bhi poochho.', typing: 0 },
  { t: 4.3, who: 'me', text: 'Is month sales kitni hui?' },
  { t: 5.05, who: 'ai', card: 'sales', typing: 4.62 },
  { t: 5.75, who: 'me', text: 'Best-selling product kaunsa hai?' },
  { t: 6.55, who: 'ai', card: 'product', typing: 6.12 },
  { t: 7.15, who: 'me', text: 'Profit kahan leak ho raha hai?' },
  { t: 7.95, who: 'ai', card: 'leak', typing: 7.55 },
  { t: 12.35, who: 'ai', card: 'ready', typing: 11.9 },
];
function wrap(ctx, text, maxW) {
  const words = text.split(' ');
  const lines = [];
  let cur = '';
  words.forEach((w) => {
    const test = cur ? `${cur} ${w}` : w;
    if (ctx.measureText(test).width > maxW && cur) {
      lines.push(cur);
      cur = w;
    } else cur = test;
  });
  if (cur) lines.push(cur);
  return lines;
}
const CARD_H = { sales: 250, product: 210, leak: 250, ready: 150 };

function makePainter(queen) {
  return (ctx, t, W, H) => {
    ctx.fillStyle = '#fbf8f0';
    ctx.fillRect(0, 0, W, H);
    // faint honeycomb
    ctx.strokeStyle = 'rgba(180,140,0,0.08)';
    ctx.lineWidth = 2;
    for (let y = 200; y < H; y += 90) {
      for (let x = (y / 90) % 2 ? 0 : 52; x < W; x += 104) {
        ctx.beginPath();
        for (let i = 0; i < 6; i++) {
          const a = Math.PI / 6 + (i * Math.PI) / 3;
          ctx.lineTo(x + 30 * Math.cos(a), y + 30 * Math.sin(a));
        }
        ctx.closePath();
        ctx.stroke();
      }
    }
    // messages (bottom-anchored list that scrolls up)
    ctx.font = '600 36px Montserrat';
    const top = 200;
    const viewBottom = 1150;
    const items = [];
    MSGS.forEach((m) => {
      if (m.typing !== undefined && t >= m.typing && t < m.t) items.push({ typingDots: true, who: 'ai', h: 96, a: seg(t, m.typing, m.typing + 0.2) });
      if (t >= m.t) {
        let h;
        let lines = null;
        if (m.text) {
          lines = wrap(ctx, m.text, 380);
          h = 40 + lines.length * 46;
        } else h = CARD_H[m.card];
        items.push({ ...m, lines, h, a: clamp((t - m.t) / 0.3) });
      }
    });
    const gap = 22;
    let total = 0;
    items.forEach((it) => (total += (it.h + gap) * backOut(Math.min(1, it.a * 1.4), 1.2)));
    let y = Math.min(top + 20, viewBottom - total);
    items.forEach((it) => {
      const k = backOut(it.a, 1.8);
      const hh = it.h;
      const me = it.who === 'me';
      ctx.save();
      const bw = it.typingDots ? 150 : it.lines ? Math.max(...it.lines.map((l) => ctx.measureText(l).width)) + 56 : 440;
      const bx = me ? W - 36 - bw : 104;
      ctx.translate(me ? bx + bw : bx, y + hh);
      ctx.scale(Math.max(0.01, k), Math.max(0.01, k));
      ctx.translate(-(me ? bx + bw : bx), -(y + hh));
      ctx.globalAlpha = clamp(it.a * 2);
      if (!me) {
        // assistant avatar
        ctx.save();
        ctx.beginPath();
        ctx.arc(62, y + hh - 30, 30, 0, Math.PI * 2);
        ctx.fillStyle = Y;
        ctx.fill();
        ctx.clip();
        ctx.drawImage(queen, 62 - 34, y + hh - 30 - 30, 68, 58);
        ctx.restore();
      }
      ctx.shadowColor = 'rgba(60,45,0,0.14)';
      ctx.shadowBlur = 18;
      ctx.shadowOffsetY = 6;
      ctx.fillStyle = me ? INK : '#ffffff';
      rr(ctx, bx, y, bw, hh, 30);
      ctx.fill();
      ctx.shadowColor = 'transparent';
      if (it.typingDots) {
        for (let i = 0; i < 3; i++) {
          const b = Math.max(0, Math.sin(t * 10 - i * 0.9));
          ctx.fillStyle = '#9b9384';
          ctx.beginPath();
          ctx.arc(bx + 40 + i * 35, y + 52 - b * 10, 10, 0, Math.PI * 2);
          ctx.fill();
        }
      } else if (it.lines) {
        ctx.fillStyle = me ? '#ffffff' : INK;
        ctx.textBaseline = 'top';
        it.lines.forEach((l, i) => ctx.fillText(l, bx + 28, y + 22 + i * 46));
      } else {
        drawCard(ctx, it.card, bx, y, bw, hh, t - it.t);
      }
      ctx.restore();
      y += (hh + gap) * backOut(Math.min(1, it.a * 1.4), 1.2);
    });
    // header
    ctx.fillStyle = '#ffffff';
    ctx.fillRect(0, 0, W, 186);
    ctx.fillStyle = 'rgba(0,0,0,0.06)';
    ctx.fillRect(0, 186, W, 3);
    ctx.fillStyle = INK;
    ctx.font = '700 26px Montserrat';
    ctx.textBaseline = 'middle';
    ctx.fillText('9:41', 40, 42);
    ctx.fillRect(W - 92, 32, 46, 20);
    ctx.save();
    ctx.beginPath();
    ctx.arc(84, 122, 42, 0, Math.PI * 2);
    ctx.fillStyle = Y;
    ctx.fill();
    ctx.clip();
    ctx.drawImage(queen, 84 - 46, 122 - 40, 92, 79);
    ctx.restore();
    ctx.fillStyle = INK;
    ctx.font = '800 36px Montserrat';
    ctx.fillText('AI Assistant', 146, 108);
    ctx.font = '600 24px Montserrat';
    ctx.fillStyle = '#2f9e5b';
    ctx.beginPath();
    ctx.arc(154, 146, 7, 0, Math.PI * 2);
    ctx.fill();
    ctx.fillStyle = '#7d766a';
    ctx.fillText('online · your business data', 170, 147);
    // input bar
    ctx.fillStyle = '#ffffff';
    rr(ctx, 30, 1180, W - 60, 84, 42);
    ctx.fill();
    ctx.fillStyle = '#a39b8c';
    ctx.font = '600 28px Montserrat';
    ctx.fillText('Kuch bhi poochho…', 66, 1223);
    ctx.fillStyle = Y;
    ctx.beginPath();
    ctx.arc(W - 78, 1222, 30, 0, Math.PI * 2);
    ctx.fill();
  };
}

function drawCard(ctx, kind, x, y, w, h, age) {
  ctx.textBaseline = 'top';
  ctx.fillStyle = '#7d766a';
  ctx.font = '700 24px Montserrat';
  const title = { sales: 'SALES · THIS MONTH', product: 'BEST-SELLER', leak: 'PROFIT LEAKS', ready: 'CONNECTED DATA' }[kind];
  ctx.fillText(title, x + 28, y + 24);
  if (kind === 'sales') {
    const hs = [60, 85, 70, 110, 95, 140];
    hs.forEach((v, i) => {
      const k = backOut(clamp((age - i * 0.06) / 0.35), 1.6);
      ctx.fillStyle = i === hs.length - 1 ? INK : Y;
      rr(ctx, x + 32 + i * 66, y + 220 - v * k, 46, Math.max(1, v * k), 10);
      ctx.fill();
    });
    ctx.fillStyle = '#2f9e5b';
    ctx.font = '800 34px Montserrat';
    ctx.fillText('▲', x + w - 70, y + 60);
  } else if (kind === 'product') {
    ctx.fillStyle = Y;
    rr(ctx, x + 28, y + 70, 110, 110, 20);
    ctx.fill();
    ctx.strokeStyle = INK;
    ctx.lineWidth = 6;
    ctx.strokeRect(x + 58, y + 100, 50, 50);
    ctx.fillStyle = INK;
    ctx.font = '800 34px Montserrat';
    ctx.fillText('Top seller', x + 160, y + 78);
    ctx.fillStyle = '#f0b400';
    ctx.font = '800 32px Montserrat';
    const stars = Math.round(clamp(age / 0.5) * 5);
    ctx.fillText('★★★★★'.slice(0, stars), x + 160, y + 128);
  } else if (kind === 'leak') {
    for (let i = 0; i < 3; i++) {
      const k = clamp((age - i * 0.1) / 0.3);
      ctx.fillStyle = '#e9e3d6';
      rr(ctx, x + 28, y + 76 + i * 56, 160, 26, 13);
      ctx.fill();
      ctx.fillStyle = i === 1 ? '#ff5a4e' : '#d8cfbd';
      rr(ctx, x + 210, y + 76 + i * 56, (i === 1 ? 190 : 110 - i * 20) * k, 26, 13);
      ctx.fill();
    }
    if (age > 0.35) {
      ctx.fillStyle = '#ff5a4e';
      ctx.font = '800 30px Montserrat';
      ctx.fillText('⚠', x + w - 56, y + 20);
    }
  } else if (kind === 'ready') {
    ctx.fillStyle = INK;
    ctx.font = '800 38px Montserrat';
    ctx.fillText('Answer ready ✓', x + 28, y + 70);
  }
}

export async function createScene({ out, queen }) {
  const phone = buildPhone(makePainter(queen));
  const cues = [];
  const phoneUpd = (t, o) => {
    const [x, y, s, ry] = keyed(t, PK);
    const p = V(x, y);
    o.position.copy(p);
    o.position.y += 0.05 * Math.sin(t * 1.4);
    o.scale.setScalar(s);
    o.rotation.set(0.04 + 0.02 * Math.sin(t * 0.9), ry + 0.04 * Math.sin(t * 0.7), 0.01 * Math.sin(t * 1.1));
    if (t > 13.0) {
      const e = seg(t, 13.0, 13.3);
      o.position.y -= e * e * 9;
    }
    phone.userData.paint(t);
  };
  cues.push({ obj: phone, t0: 0, t1: 13.3, enter: 'none', exit: 'none', focus: false, fadeOut: false, blurOut: false, at: V(540, 1330), update: phoneUpd });
  // back into the pocket
  cues.push({
    obj: phone, t0: 19.9, t1: 21.15, enter: 'none', exit: 'none', focus: false, fadeOut: false, blurOut: false, at: V(540, 1330),
    update: (t, o) => {
      const k = seg(t, 19.95, 20.32);
      const y = lerp(-300, 1340, k * k);
      o.position.copy(V(540, y));
      if (t > 20.32) o.position.y -= 0.25 * Math.exp(-(t - 20.32) * 9) * Math.abs(Math.sin((t - 20.32) * 20));
      o.scale.setScalar(0.95);
      o.rotation.set(0.04, -0.08 + (1 - k) * 0.6, (1 - k) * 0.3);
      phone.userData.paint(t);
    },
  });

  // connected data: six tiles around the small phone
  const SRC = [['shopify', 205, 860, true], ['meta', 875, 860, false], ['excel', 150, 1200, false], ['whatsapp', 930, 1200, true], ['data', 215, 1540, true], ['gads', 865, 1540, false]];
  SRC.forEach(([kind, x, y, yel], i) => {
    cues.push({ obj: buildTile(kind, 1.05, yel), t0: 9.35 + i * 0.12, t1: 12.08, enter: 'pop', ein: 0.4, at: V(x, y), rot: [0.1, x < 540 ? 0.35 : -0.35, 0], phase: i, eout: 0.22 });
  });
  const watch = buildClock();
  cues.push({ obj: watch, t0: 12.05, t1: 13.15, enter: 'pop', ein: 0.35, at: V(835, 760), scale: 0.75, rot: [0.05, -0.25, 0.08], eout: 0.2, update: (t) => watch.userData.set((t - 12.05) * 2.2) });

  // No Excel hunting / no dashboards / no waiting
  const ROWS = [['excel', 13.3, 760], ['dash', 14.46, 1060], ['clock', 16.2, 1360]];
  ROWS.forEach(([kind, t0, y], i) => {
    cues.push({ obj: buildTile(kind, 1.1, i === 1), t0, t1: 17.58, enter: 'pop', ein: 0.4, at: V(200, y), rot: [0.1, 0.35, 0], phase: i, exit: 'left', eout: 0.24 });
  });

  // your business data
  const data = buildTile('data', 1.5, true);
  cues.push({
    obj: data, t0: 17.66, t1: 20.05, enter: 'pop', ein: 0.4, at: (t) => V(lerp(540, 300, cubicInOut(seg(t, 18.75, 19.1))), 1180), scale: 1.25, rot: [0.1, 0.3, 0], exit: 'shrink', eout: 0.22,
  });

  const stage = await createStage({ out, cues });
  return { renderAt: stage.renderAt };
}
