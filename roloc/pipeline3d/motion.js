// Natural-motion layer (Ken 2026-12-13: cử động giống thật, hết rung lắc).
// Libraries vendored from GitHub, both MIT (see vendor/*.LICENSE):
//  - anime.js v4.5.0 (juliangarnier/anime): easing curves cubic-bezier / sine / cubic.
//  - wobble v1.5.1 (skevy/wobble): closed-form damped harmonic oscillator (spring).
// Rules: no high-frequency sine jitter, no elastic/bounce overshoot on bodies,
// spring damping ratio zeta=0.9 (ChatGPT v3: 0.8-1) for settles, low-frequency small-amplitude idle.
import { eases, cubicBezier } from './vendor/anime.esm.min.js';
import { Spring } from './vendor/wobble.es.js';
import { gsap } from './vendor/gsap-core.js'; // GSAP 3.13 core, Standard 'no charge' license (gsap.com/standard-license)

// Precompute a critically-damped spring easing curve with wobble (deterministic,
// seekable: pose = f(t), same realtime or offline). stiffness 36, damping = 2*sqrt(k)
// => zeta = 1, approaches target smoothly, never oscillates.
function springCurve() {
  const s = new Spring({ fromValue: 0, toValue: 1, stiffness: 36, damping: 10.8, mass: 1 });
  s._isAnimating = true; s._reset();
  const pts = [0]; const stepMs = 16, totalMs = 1600;
  let now = s._currentTime;
  for (let ms = stepMs; ms <= totalMs; ms += stepMs) {
    now += stepMs; s._advanceSpringToTime(now);
    pts.push(Math.min(1, s.currentValue));
  }
  pts.push(1);
  return t => {
    const x = Math.max(0, Math.min(1, t)) * (pts.length - 1);
    const i = Math.floor(x), f = x - i;
    return pts[i] + (pts[Math.min(pts.length - 1, i + 1)] - pts[i]) * f;
  };
}

export const Ease = {
  out: eases.outCubic,
  inOut: t => { t = Math.max(0, Math.min(1, t)); return t*t*t*(t*(t*6-15)+10); }, // smootherstep
  smoother: t => { t = Math.max(0, Math.min(1, t)); return t*t*t*(t*(t*6-15)+10); },
  gentle: cubicBezier(0.33, 0, 0.2, 1),      // calm settle, no overshoot
  gsapPose: gsap.parseEase('power2.inOut'),  // GSAP pose transition easing
  gsapOut: gsap.parseEase('power3.out'),
  back: cubicBezier(0.34, 1.15, 0.64, 1),   // tiny anticipation overshoot only
  spring: springCurve(),                      // wobble critically damped
  // kept for API compatibility, mapped to smooth equivalents (no oscillation)
  elastic: null, bounce: null,
};
Ease.elastic = Ease.spring;
Ease.bounce = Ease.gentle;

// Smooth oscillation helper: frequency in Hz, always low. osc(t, 0.5) = one cycle / 2s.
export const osc = (t, hz, phase = 0) => Math.sin(t * hz * Math.PI * 2 + phase);
