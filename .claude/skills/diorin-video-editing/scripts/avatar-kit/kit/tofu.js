/* TOFU helpers on top of KathaKit.Katha (seek-safe tweens only) */
(function () {
  window.Tofu = function (tl, K) {
    const T = {};
    // hard cut: shot visible from t0 to t1, its .z wrapper pushes in (or punches) over the window
    T.shot = (sel, t0, t1, o = {}) => {
      tl.set(sel, { opacity: 1 }, t0);
      if (t1 != null) tl.set(sel, { opacity: 0 }, t1);
      const z = document.querySelector(sel + ' .z');
      if (z) {
        const s0 = o.s0 ?? 1.0, s1 = o.s1 ?? 1.08;
        tl.fromTo(z, { scale: o.punch ? s0 + 0.12 : s0, transformOrigin: o.origin || '50% 50%' }, { scale: s1, duration: (t1 ?? t0 + 4) - t0, ease: o.punch ? 'power2.out' : 'none', immediateRender: false }, t0);
      }
    };
    T.flash = (t, a = 0.6, d = 0.14) => tl.fromTo('#flash', { opacity: a }, { opacity: 0, duration: d, ease: 'power2.out', immediateRender: false }, t);
    T.shine = (sel, t, d = 0.9) => {
      tl.fromTo(sel, { xPercent: 0, opacity: 0 }, { xPercent: 330, opacity: 1, duration: d, ease: 'power2.inOut', immediateRender: false }, t);
      tl.to(sel, { opacity: 0, duration: 0.2 }, t + d - 0.2);
    };
    T.words = (sel, times, kind = 'slam') => times.forEach((t, i) => K.in(`${sel} > span:nth-child(${i + 1})`, t, kind));
    T.end = (t) => {
      tl.fromTo('#end', { opacity: 0 }, { opacity: 1, duration: 0.25, immediateRender: false }, t);
      K.card('#end .ek', t + 0.05, -2);
      K.in('#end .w', t + 0.45, 'up');
      K.in('#end .ln', t + 0.75, 'up');
      K.in('#end .pr', t + 1.0, 'fade');
    };
    return T;
  };
})();
