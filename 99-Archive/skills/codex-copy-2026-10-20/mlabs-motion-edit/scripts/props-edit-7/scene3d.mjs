// 3D props for "Motion Edit of MLabs 7" (Surat café, local ad angle), built on the shared kit.
import { V, createStage, buildCup, buildPin } from './kit3d.mjs';

export async function createScene({ out, areas }) {
  const cues = [];
  const cup = buildCup();
  const steam = (t) => cup.userData.steam(t);
  // hook: the café cup lands on the map (already falling on frame 0)
  cues.push({ obj: cup, t0: -0.62, t1: 4.68, enter: 'drop', ein: 0.5, dropH: 8, focus: false, at: V(540, 1290), scale: 1.2, rot: [0.28, -0.3, 0], wob: 0.4, float: 0.03, eout: 0.24, update: steam });
  // end card
  cues.push({ obj: cup, t0: 21.8, t1: 30.5, enter: 'pop', ein: 0.5, at: V(540, 1290), scale: 1.25, rot: [0.28, -0.3, 0], wob: 0.4, float: 0.04, exit: 'none', update: steam });

  // Vesu, Adajan, Pal, Piplode
  const ORDER = [['VESU', 13.5], ['ADAJAN', 14.28], ['PAL', 15.06], ['PIPLODE', 15.6]];
  ORDER.forEach(([name, t0], i) => {
    const [x, y] = areas[name];
    cues.push({ obj: buildPin(i % 2 ? 'ink' : 'honey'), t0, t1: 16.3, enter: 'drop', ein: 0.45, dropH: 7, at: V(x, y, 0.2), scale: 0.72, rot: [0.15, -0.3, 0], spin: 0.6, wob: 0.2, float: 0, eout: 0.22, exit: 'shrink', focus: i === 0 });
  });
  // "aap unke paas hain": one café pin at Vesu
  const [vx, vy] = areas.VESU;
  cues.push({ obj: buildPin('honey'), t0: 18.6, t1: 21.72, enter: 'drop', ein: 0.45, dropH: 7, at: V(vx, vy, 0.2), scale: 0.85, rot: [0.15, -0.3, 0], spin: 0.5, wob: 0.2, float: 0, eout: 0.22, exit: 'shrink' });

  const stage = await createStage({ out, cues });
  return { renderAt: stage.renderAt };
}
