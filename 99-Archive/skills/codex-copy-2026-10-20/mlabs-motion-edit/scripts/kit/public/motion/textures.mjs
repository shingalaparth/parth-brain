// Canvas-drawn textures for the 3D props (card face, platform glyphs, coin face, glow).
// Everything is drawn once at build time from local fonts — no network, no randomness.

const INK = '#131313';
const HONEY = '#FACC15';

function canvas(w, h) {
  const c = document.createElement('canvas');
  c.width = w;
  c.height = h;
  return [c, c.getContext('2d')];
}

function roundRect(ctx, x, y, w, h, r) {
  ctx.beginPath();
  ctx.moveTo(x + r, y);
  ctx.arcTo(x + w, y, x + w, y + h, r);
  ctx.arcTo(x + w, y + h, x, y + h, r);
  ctx.arcTo(x, y + h, x, y, r);
  ctx.arcTo(x, y, x + w, y, r);
  ctx.closePath();
}

function hexPath(ctx, cx, cy, r, rot = Math.PI / 6) {
  ctx.beginPath();
  for (let i = 0; i < 6; i++) {
    const a = rot + (i * Math.PI) / 3;
    const x = cx + r * Math.cos(a);
    const y = cy + r * Math.sin(a);
    if (i === 0) ctx.moveTo(x, y);
    else ctx.lineTo(x, y);
  }
  ctx.closePath();
}

export function cardFace() {
  const [c, ctx] = canvas(1024, 648);
  const g = ctx.createLinearGradient(0, 0, 1024, 648);
  g.addColorStop(0, '#242424');
  g.addColorStop(0.55, '#121212');
  g.addColorStop(1, '#070707');
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, 1024, 648);
  // fine engraved diagonal lines
  ctx.save();
  ctx.strokeStyle = 'rgba(255,255,255,0.045)';
  ctx.lineWidth = 2;
  for (let x = -700; x < 1100; x += 9) {
    ctx.beginPath();
    ctx.moveTo(x, 648);
    ctx.lineTo(x + 380, 0);
    ctx.stroke();
  }
  ctx.restore();
  // honey sheen
  const sh = ctx.createRadialGradient(900, 40, 10, 900, 40, 520);
  sh.addColorStop(0, 'rgba(250,204,21,0.22)');
  sh.addColorStop(1, 'rgba(250,204,21,0)');
  ctx.fillStyle = sh;
  ctx.fillRect(0, 0, 1024, 648);
  // wordmark
  ctx.textBaseline = 'alphabetic';
  ctx.font = '800 58px Manrope';
  ctx.fillStyle = HONEY;
  ctx.fillText('Mlabs', 80, 128);
  const mw = ctx.measureText('Mlabs').width;
  ctx.fillStyle = '#ffffff';
  ctx.fillText('Growth', 80 + mw, 128);
  // emblem
  ctx.lineWidth = 9;
  ctx.strokeStyle = HONEY;
  hexPath(ctx, 920, 100, 46);
  ctx.stroke();
  hexPath(ctx, 920, 100, 22);
  ctx.fillStyle = HONEY;
  ctx.fill();
  // chip
  const cg = ctx.createLinearGradient(80, 220, 230, 330);
  cg.addColorStop(0, '#f7dc7c');
  cg.addColorStop(0.5, '#d9a92e');
  cg.addColorStop(1, '#a8781a');
  roundRect(ctx, 80, 215, 150, 112, 18);
  ctx.fillStyle = cg;
  ctx.fill();
  ctx.strokeStyle = 'rgba(80,50,0,0.55)';
  ctx.lineWidth = 3;
  ctx.beginPath();
  ctx.moveTo(80, 271); ctx.lineTo(230, 271);
  ctx.moveTo(130, 215); ctx.lineTo(130, 327);
  ctx.moveTo(180, 215); ctx.lineTo(180, 327);
  ctx.stroke();
  // contactless
  ctx.strokeStyle = 'rgba(255,255,255,0.75)';
  ctx.lineWidth = 7;
  ctx.lineCap = 'round';
  for (let i = 0; i < 3; i++) {
    ctx.beginPath();
    ctx.arc(268, 271, 22 + i * 20, -0.7, 0.7);
    ctx.stroke();
  }
  // number + labels
  ctx.fillStyle = '#e9e9e9';
  ctx.font = '600 62px Montserrat';
  ctx.fillText('4000  1234  5678  2026', 80, 452);
  ctx.font = '700 30px Montserrat';
  ctx.fillStyle = '#a9a9a9';
  ctx.fillText('BRAND BUDGET', 80, 560);
  ctx.font = '800 40px Montserrat';
  ctx.fillStyle = HONEY;
  ctx.textAlign = 'right';
  ctx.fillText('GOLD', 944, 562);
  return c;
}

// Platform glyphs: drawn in `fg` on a transparent square, `bg` used for cut-outs.
export function glyph(kind, fg = '#ffffff', bg = INK) {
  const S = 512;
  const [c, ctx] = canvas(S, S);
  ctx.fillStyle = fg;
  ctx.strokeStyle = fg;
  ctx.lineCap = 'round';
  ctx.lineJoin = 'round';
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  const k = S / 256;
  ctx.scale(k, k);
  switch (kind) {
    case 'instagram': {
      ctx.lineWidth = 17;
      roundRect(ctx, 52, 52, 152, 152, 46);
      ctx.stroke();
      ctx.beginPath();
      ctx.arc(128, 128, 37, 0, Math.PI * 2);
      ctx.stroke();
      ctx.beginPath();
      ctx.arc(170, 86, 10, 0, Math.PI * 2);
      ctx.fill();
      break;
    }
    case 'facebook': {
      ctx.font = '800 196px Montserrat';
      ctx.fillText('f', 136, 142);
      break;
    }
    case 'youtube': {
      roundRect(ctx, 34, 70, 188, 124, 38);
      ctx.fill();
      ctx.fillStyle = bg;
      ctx.beginPath();
      ctx.moveTo(108, 100);
      ctx.lineTo(166, 132);
      ctx.lineTo(108, 164);
      ctx.closePath();
      ctx.fill();
      break;
    }
    case 'google': {
      ctx.font = '800 176px Montserrat';
      ctx.fillText('G', 130, 136);
      break;
    }
    case 'whatsapp': {
      ctx.lineWidth = 15;
      ctx.beginPath();
      ctx.arc(130, 124, 72, 0.15 * Math.PI, 0.62 * Math.PI, true);
      ctx.lineTo(56, 204);
      ctx.closePath();
      ctx.stroke();
      // handset
      ctx.save();
      ctx.translate(130, 124);
      ctx.rotate(-Math.PI / 4);
      ctx.lineWidth = 15;
      ctx.beginPath();
      ctx.arc(0, 0, 34, 0.25 * Math.PI, 0.75 * Math.PI);
      ctx.stroke();
      roundRect(ctx, -40, 12, 20, 26, 8);
      ctx.fill();
      roundRect(ctx, 20, 12, 20, 26, 8);
      ctx.fill();
      ctx.restore();
      break;
    }
    case 'shopify': {
      ctx.lineWidth = 14;
      ctx.beginPath();
      ctx.arc(128, 98, 34, Math.PI, 0);
      ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(66, 96);
      ctx.lineTo(190, 96);
      ctx.lineTo(202, 214);
      ctx.lineTo(54, 214);
      ctx.closePath();
      ctx.fill();
      ctx.fillStyle = bg;
      ctx.font = '800 92px Montserrat';
      ctx.fillText('S', 128, 160);
      break;
    }
    case 'meta': {
      ctx.lineWidth = 20;
      ctx.beginPath();
      for (let i = 0; i <= 120; i++) {
        const a = (i / 120) * Math.PI * 2;
        const d = 1 + Math.sin(a) ** 2;
        const x = 128 + (78 * Math.cos(a)) / d;
        const y = 100 + (78 * Math.sin(a) * Math.cos(a)) / d * 1.25;
        if (i === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      }
      ctx.stroke();
      ctx.font = '700 50px Montserrat';
      ctx.fillText('Meta', 128, 196);
      break;
    }
    case 'gads': {
      ctx.lineWidth = 34;
      ctx.beginPath();
      ctx.moveTo(122, 52);
      ctx.lineTo(176, 146);
      ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(122, 52);
      ctx.lineTo(96, 98);
      ctx.stroke();
      ctx.beginPath();
      ctx.arc(76, 136, 19, 0, Math.PI * 2);
      ctx.fill();
      ctx.font = '600 33px Montserrat';
      ctx.fillText('Google Ads', 128, 204);
      break;
    }
    case 'ads': {
      ctx.beginPath();
      ctx.moveTo(78, 104);
      ctx.lineTo(158, 62);
      ctx.lineTo(158, 194);
      ctx.lineTo(78, 152);
      ctx.closePath();
      ctx.fill();
      roundRect(ctx, 46, 100, 30, 56, 8);
      ctx.fill();
      roundRect(ctx, 82, 150, 22, 46, 6);
      ctx.fill();
      ctx.lineWidth = 13;
      for (const r of [26, 50]) {
        ctx.beginPath();
        ctx.arc(170, 128, r, -0.6, 0.6);
        ctx.stroke();
      }
      break;
    }
    case 'tracking': {
      ctx.lineWidth = 15;
      ctx.beginPath();
      ctx.arc(128, 128, 80, 0, Math.PI * 2);
      ctx.stroke();
      ctx.beginPath();
      ctx.arc(128, 128, 46, 0, Math.PI * 2);
      ctx.stroke();
      ctx.beginPath();
      ctx.arc(128, 128, 15, 0, Math.PI * 2);
      ctx.fill();
      ctx.lineWidth = 12;
      ctx.beginPath();
      ctx.moveTo(128, 22); ctx.lineTo(128, 56);
      ctx.moveTo(128, 200); ctx.lineTo(128, 234);
      ctx.moveTo(22, 128); ctx.lineTo(56, 128);
      ctx.moveTo(200, 128); ctx.lineTo(234, 128);
      ctx.stroke();
      break;
    }
    case 'automation': {
      ctx.beginPath();
      const teeth = 9;
      for (let i = 0; i < teeth * 4; i++) {
        const a = (i / (teeth * 4)) * Math.PI * 2;
        const r = (i % 4 === 0 || i % 4 === 1) ? 92 : 70;
        const x = 128 + r * Math.cos(a);
        const y = 128 + r * Math.sin(a);
        if (i === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      }
      ctx.closePath();
      ctx.fill();
      ctx.fillStyle = bg;
      ctx.beginPath();
      ctx.arc(128, 128, 30, 0, Math.PI * 2);
      ctx.fill();
      break;
    }
    case 'fulfilment': {
      roundRect(ctx, 30, 78, 120, 92, 8);
      ctx.fill();
      ctx.beginPath();
      ctx.moveTo(156, 100);
      ctx.lineTo(196, 100);
      ctx.lineTo(226, 136);
      ctx.lineTo(226, 170);
      ctx.lineTo(156, 170);
      ctx.closePath();
      ctx.fill();
      ctx.fillStyle = bg;
      roundRect(ctx, 168, 110, 30, 24, 4);
      ctx.fill();
      for (const x of [74, 190]) {
        ctx.fillStyle = fg;
        ctx.beginPath();
        ctx.arc(x, 182, 24, 0, Math.PI * 2);
        ctx.fill();
        ctx.fillStyle = bg;
        ctx.beginPath();
        ctx.arc(x, 182, 9, 0, Math.PI * 2);
        ctx.fill();
      }
      break;
    }
    case 'data': {
      ctx.lineWidth = 14;
      const rx = 74;
      const ry = 24;
      ctx.beginPath();
      ctx.ellipse(128, 64, rx, ry, 0, 0, Math.PI * 2);
      ctx.stroke();
      for (const y of [64, 122]) {
        ctx.beginPath();
        ctx.ellipse(128, y + 58, rx, ry, 0, 0, Math.PI);
        ctx.stroke();
      }
      ctx.beginPath();
      ctx.moveTo(128 - rx, 64); ctx.lineTo(128 - rx, 180);
      ctx.moveTo(128 + rx, 64); ctx.lineTo(128 + rx, 180);
      ctx.stroke();
      break;
    }
    case 'retention': {
      ctx.lineWidth = 17;
      const head = (x, y, ang) => {
        ctx.beginPath();
        ctx.moveTo(x + 30 * Math.cos(ang), y + 30 * Math.sin(ang));
        ctx.lineTo(x + 22 * Math.cos(ang + 2.3), y + 22 * Math.sin(ang + 2.3));
        ctx.lineTo(x + 22 * Math.cos(ang - 2.3), y + 22 * Math.sin(ang - 2.3));
        ctx.closePath();
        ctx.fill();
      };
      ctx.beginPath();
      ctx.arc(128, 128, 72, Math.PI * 1.08, Math.PI * 1.85);
      ctx.stroke();
      head(128 + 72 * Math.cos(Math.PI * 1.88), 128 + 72 * Math.sin(Math.PI * 1.88), Math.PI * 1.88 + Math.PI / 2);
      ctx.beginPath();
      ctx.arc(128, 128, 72, Math.PI * 0.08, Math.PI * 0.85);
      ctx.stroke();
      head(128 + 72 * Math.cos(Math.PI * 0.88), 128 + 72 * Math.sin(Math.PI * 0.88), Math.PI * 0.88 + Math.PI / 2);
      break;
    }
    case 'M': {
      ctx.font = '800 150px Manrope';
      ctx.fillText('M', 128, 136);
      break;
    }
    case 'hexlogo': {
      ctx.lineWidth = 16;
      hexPath(ctx, 128, 128, 84);
      ctx.stroke();
      hexPath(ctx, 128, 128, 40);
      ctx.fill();
      break;
    }
    case 'box': {
      ctx.beginPath();
      ctx.moveTo(128, 40); ctx.lineTo(208, 82); ctx.lineTo(208, 176); ctx.lineTo(128, 218); ctx.lineTo(48, 176); ctx.lineTo(48, 82);
      ctx.closePath();
      ctx.lineWidth = 15;
      ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(48, 82); ctx.lineTo(128, 124); ctx.lineTo(208, 82);
      ctx.moveTo(128, 124); ctx.lineTo(128, 218);
      ctx.moveTo(88, 61); ctx.lineTo(168, 103);
      ctx.stroke();
      break;
    }
    case 'ai': {
      ctx.lineWidth = 14;
      roundRect(ctx, 60, 60, 136, 136, 22);
      ctx.stroke();
      for (let i = 0; i < 3; i++) {
        const o = 92 + i * 36;
        ctx.beginPath();
        ctx.moveTo(o, 30); ctx.lineTo(o, 56); ctx.moveTo(o, 200); ctx.lineTo(o, 226);
        ctx.moveTo(30, o); ctx.lineTo(56, o); ctx.moveTo(200, o); ctx.lineTo(226, o);
        ctx.stroke();
      }
      ctx.font = '800 64px Montserrat';
      ctx.fillText('AI', 128, 132);
      break;
    }
    case 'chat': {
      roundRect(ctx, 34, 52, 188, 124, 30);
      ctx.fill();
      ctx.beginPath();
      ctx.moveTo(70, 170); ctx.lineTo(58, 214); ctx.lineTo(112, 172);
      ctx.closePath();
      ctx.fill();
      ctx.fillStyle = bg;
      for (let i = 0; i < 3; i++) {
        ctx.beginPath();
        ctx.arc(88 + i * 40, 114, 13, 0, Math.PI * 2);
        ctx.fill();
      }
      break;
    }
    case 'check': {
      ctx.lineWidth = 30;
      ctx.beginPath();
      ctx.moveTo(58, 134); ctx.lineTo(108, 184); ctx.lineTo(204, 78);
      ctx.stroke();
      break;
    }
    case 'cart': {
      ctx.lineWidth = 15;
      ctx.beginPath();
      ctx.moveTo(30, 58); ctx.lineTo(62, 58); ctx.lineTo(88, 164); ctx.lineTo(196, 164); ctx.lineTo(220, 86); ctx.lineTo(74, 86);
      ctx.stroke();
      for (const x of [100, 180]) {
        ctx.beginPath();
        ctx.arc(x, 198, 15, 0, Math.PI * 2);
        ctx.fill();
      }
      break;
    }
    case 'bag': {
      roundRect(ctx, 52, 86, 152, 134, 18);
      ctx.fill();
      ctx.lineWidth = 13;
      ctx.beginPath();
      ctx.arc(128, 90, 40, Math.PI, 0);
      ctx.stroke();
      break;
    }
    case 'clock': {
      ctx.lineWidth = 16;
      ctx.beginPath();
      ctx.arc(128, 134, 84, 0, Math.PI * 2);
      ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(128, 134); ctx.lineTo(128, 82); ctx.moveTo(128, 134); ctx.lineTo(166, 152);
      ctx.stroke();
      roundRect(ctx, 106, 22, 44, 22, 6);
      ctx.fill();
      break;
    }
    case 'calendar': {
      ctx.lineWidth = 14;
      roundRect(ctx, 38, 58, 180, 160, 20);
      ctx.stroke();
      ctx.fillRect(38, 58, 180, 44);
      for (const x of [84, 172]) {
        roundRect(ctx, x - 9, 34, 18, 46, 8);
        ctx.fill();
      }
      for (let r = 0; r < 2; r++) for (let c = 0; c < 3; c++) {
        roundRect(ctx, 66 + c * 46, 122 + r * 44, 30, 28, 6);
        ctx.fill();
      }
      break;
    }
    case 'pin': {
      ctx.beginPath();
      ctx.arc(128, 104, 70, Math.PI * 0.8, Math.PI * 0.2);
      ctx.lineTo(128, 232);
      ctx.closePath();
      ctx.fill();
      ctx.fillStyle = bg;
      ctx.beginPath();
      ctx.arc(128, 104, 28, 0, Math.PI * 2);
      ctx.fill();
      break;
    }
    case 'cup': {
      roundRect(ctx, 56, 92, 120, 120, 26);
      ctx.fill();
      ctx.lineWidth = 16;
      ctx.beginPath();
      ctx.arc(184, 146, 28, -Math.PI / 2, Math.PI / 2);
      ctx.stroke();
      ctx.lineWidth = 10;
      for (const x of [88, 116, 144]) {
        ctx.beginPath();
        ctx.moveTo(x, 74); ctx.bezierCurveTo(x - 14, 58, x + 14, 46, x, 28);
        ctx.stroke();
      }
      break;
    }
    case 'web': {
      ctx.lineWidth = 14;
      roundRect(ctx, 30, 48, 196, 160, 18);
      ctx.stroke();
      ctx.fillRect(30, 48, 196, 36);
      ctx.fillStyle = bg;
      for (const x of [52, 74, 96]) {
        ctx.beginPath();
        ctx.arc(x, 66, 7, 0, Math.PI * 2);
        ctx.fill();
      }
      ctx.fillStyle = fg;
      roundRect(ctx, 52, 104, 70, 80, 10);
      ctx.fill();
      roundRect(ctx, 136, 108, 70, 14, 7);
      ctx.fill();
      roundRect(ctx, 136, 136, 52, 14, 7);
      ctx.fill();
      roundRect(ctx, 136, 164, 62, 22, 11);
      ctx.fill();
      break;
    }
    case 'target': {
      ctx.lineWidth = 16;
      for (const r of [88, 56]) {
        ctx.beginPath();
        ctx.arc(128, 128, r, 0, Math.PI * 2);
        ctx.stroke();
      }
      ctx.beginPath();
      ctx.arc(128, 128, 22, 0, Math.PI * 2);
      ctx.fill();
      break;
    }
    case 'excel': {
      ctx.lineWidth = 10;
      roundRect(ctx, 40, 40, 176, 176, 18);
      ctx.stroke();
      ctx.beginPath();
      for (const y of [84, 128, 172]) { ctx.moveTo(40, y); ctx.lineTo(216, y); }
      for (const x of [98, 156]) { ctx.moveTo(x, 40); ctx.lineTo(x, 216); }
      ctx.stroke();
      break;
    }
    case 'dash': {
      ctx.lineWidth = 12;
      roundRect(ctx, 30, 44, 196, 168, 18);
      ctx.stroke();
      roundRect(ctx, 52, 132, 26, 58, 5); ctx.fill();
      roundRect(ctx, 90, 104, 26, 86, 5); ctx.fill();
      roundRect(ctx, 128, 120, 26, 70, 5); ctx.fill();
      ctx.beginPath();
      ctx.arc(190, 96, 26, 0, Math.PI * 2);
      ctx.stroke();
      break;
    }
    case 'plus': {
      roundRect(ctx, 102, 40, 52, 176, 14);
      ctx.fill();
      roundRect(ctx, 40, 102, 176, 52, 14);
      ctx.fill();
      break;
    }
    case 'phone': {
      ctx.lineWidth = 14;
      roundRect(ctx, 78, 26, 100, 204, 22);
      ctx.stroke();
      roundRect(ctx, 110, 196, 36, 10, 5);
      ctx.fill();
      break;
    }
    case 'star': {
      ctx.beginPath();
      for (let i = 0; i < 10; i++) {
        const a = -Math.PI / 2 + (i * Math.PI) / 5;
        const r = i % 2 ? 40 : 96;
        ctx.lineTo(128 + r * Math.cos(a), 134 + r * Math.sin(a));
      }
      ctx.closePath();
      ctx.fill();
      break;
    }
    case 'user': {
      ctx.beginPath();
      ctx.arc(128, 90, 46, 0, Math.PI * 2);
      ctx.fill();
      ctx.beginPath();
      ctx.arc(128, 230, 86, Math.PI, 0);
      ctx.fill();
      break;
    }
    case 'bolt': {
      ctx.beginPath();
      ctx.moveTo(150, 24); ctx.lineTo(62, 144); ctx.lineTo(122, 144); ctx.lineTo(102, 232); ctx.lineTo(196, 104); ctx.lineTo(134, 104);
      ctx.closePath();
      ctx.fill();
      break;
    }
    default:
      if (kind.startsWith('txt:')) {
        const text = kind.slice(4);
        ctx.font = `800 ${text.length > 3 ? 70 : 96}px Montserrat`;
        ctx.fillText(text, 128, 134);
      }
      break;
  }
  return c;
}

export function coinFace() {
  const S = 512;
  const [c, ctx] = canvas(S, S);
  const g = ctx.createRadialGradient(200, 180, 20, 256, 256, 260);
  g.addColorStop(0, '#fff0a8');
  g.addColorStop(0.45, '#f2c443');
  g.addColorStop(1, '#b8860b');
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, S, S);
  ctx.lineWidth = 16;
  ctx.strokeStyle = 'rgba(120,80,0,0.55)';
  ctx.beginPath();
  ctx.arc(256, 256, 206, 0, Math.PI * 2);
  ctx.stroke();
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  ctx.font = '800 300px Montserrat';
  ctx.fillStyle = 'rgba(255,248,210,0.9)';
  ctx.fillText('₹', 250, 262);
  ctx.fillStyle = '#9b6c0c';
  ctx.fillText('₹', 258, 270);
  return c;
}

export function glowSprite() {
  const S = 256;
  const [c, ctx] = canvas(S, S);
  const g = ctx.createRadialGradient(128, 128, 0, 128, 128, 128);
  g.addColorStop(0, 'rgba(255,236,140,1)');
  g.addColorStop(0.25, 'rgba(250,204,21,0.65)');
  g.addColorStop(0.6, 'rgba(250,204,21,0.18)');
  g.addColorStop(1, 'rgba(250,204,21,0)');
  ctx.fillStyle = g;
  ctx.fillRect(0, 0, S, S);
  return c;
}
