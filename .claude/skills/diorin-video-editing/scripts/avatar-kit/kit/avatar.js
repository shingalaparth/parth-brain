/* Avatar creatives helpers on top of Katha + Tofu (seek-safe tweens only). */
(function () {
  window.Avatar = function (tl, K, T) {
    const A = {};
    // caption chunk: enters whole at t0 (rise + fade), is gone at t1 (the next chunk replaces it)
    A.cap = (sel, t0, t1, hook = false) => {
      tl.set(sel, { opacity: 1 }, t0);
      tl.fromTo(sel + ' .l', { y: hook ? 0 : 22, scale: hook ? 1.18 : 0.94, opacity: 0 }, { y: 0, scale: 1, opacity: 1, duration: hook ? 0.24 : 0.2, ease: 'power3.out', immediateRender: false }, t0);
      if (t1 != null) tl.set(sel, { opacity: 0 }, t1);
    };
    A.offer = (sel, t0, t1) => {
      tl.set(sel, { opacity: 1 }, t0);
      tl.fromTo(sel + ' .bx', { scale: 1.5, rotation: -5, opacity: 0 }, { scale: 1, rotation: -2, opacity: 1, duration: 0.3, ease: 'back.out(1.6)', immediateRender: false }, t0);
      tl.fromTo(sel + ' .sm', { opacity: 0, y: 18 }, { opacity: 1, y: 0, duration: 0.25, ease: 'power2.out', immediateRender: false }, t0 + 0.18);
      if (t1 != null) tl.set(sel, { opacity: 0 }, t1);
    };
    // cut to a shot: visible t0..t1, slow push (or punch) on its .z, optional flash on the cut
    A.shot = (sel, t0, t1, o = {}) => {
      T.shot(sel, t0, t1, o);
      if (o.flash) T.flash(t0, o.flash);
    };
    return A;
  };
})();
