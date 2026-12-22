import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';

export const mat = (c, r = 0.85) => new THREE.MeshStandardMaterial({ color: c, roughness: r, metalness: 0.02 });
export function box(w, h, d, c, r = 0.85) {
  const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat(c, r));
  m.castShadow = true; m.receiveShadow = true; return m;
}
export function rbox(w, h, d, c, rad = 0.05, r = 0.7) {
  const m = new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 3, Math.min(rad, Math.min(w, h, d) / 2.01)), mat(c, r));
  m.castShadow = true; m.receiveShadow = true; return m;
}
// v99 (role: sign-text sharpness by camera distance): every text plane
// used a fixed 1024px canvas whatever its world width or the scale its
// parent applies. Measured on ep101 at the 1080x1920 framebuffer: the
// event LED sign projects only 200-361px wide (texture 2.8-5.1x
// oversampled, glyphs minified through 2 mip levels), price tags 6.6x,
// while the big env boards that fill the frame were the starved ones
// (classroom board 4.2u -> 697px, ratio 1.47; supermarket 3.6u -> 649px,
// ratio 1.58). Canvas width now follows projected size: ~480 texel per
// world unit (max observed projection ~307px/unit, so ~1.6x headroom),
// times texScale for planes a parent shrinks (event sign/label), clamped
// 256..2048 and rounded to 64. Font/border scale with the canvas so the
// drawing is identical, just sampled at the right rate. Anisotropy 8->16
// (renderer max, same as faces v51) for signs seen at a slant.
export function signCanvasSize(w, h, texScale = 1) {
  const texW = Math.max(256, Math.min(2048, Math.round(w * 480 * texScale / 64) * 64));
  return [texW, Math.max(64, Math.round(texW * h / w))];
}
export function textPlane(text, w, h, { bg = '#1c2447', fg = '#ffffff', font = 700, size = 90, texScale = 1 } = {}) {
  const c = document.createElement('canvas'); [c.width, c.height] = signCanvasSize(w, h, texScale); // v99
  const g = c.getContext('2d');
  g.fillStyle = bg; g.fillRect(0, 0, c.width, c.height);
  g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle';
  const lines = text.split('\n');
  let fs = size * 2 * c.width / 1024;
  g.font = `${font} ${fs}px system-ui, sans-serif`;
  const maxW = Math.max(...lines.map(ln => g.measureText(ln).width));
  if (maxW > c.width * 0.92) { fs = Math.floor(fs * c.width * 0.92 / maxW); g.font = `${font} ${fs}px system-ui, sans-serif`; }
  lines.forEach((ln, i) => g.fillText(ln, c.width / 2, c.height / 2 + (i - (lines.length - 1) / 2) * fs * 1.15));
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16; // v99
  const mesh = new THREE.Mesh(new THREE.PlaneGeometry(w, h), new THREE.MeshStandardMaterial({ map: t, roughness: 0.6 }));
  mesh.userData.signTex = [c.width, c.height];
  return mesh;
}

function baseLights(scene, { hemi = 1.15, moon = 1.6, fogColor = 0x1a2148, fogNear = 15, fogFar = 44, bg = 0x141a3d,
  keyColor = 0xcfe0ff, keyPos = [8, 14, 7], rimColor = 0x8fb4ff, rim = 0.55 } = {}) {
  scene.background = new THREE.Color(bg);
  scene.fog = new THREE.Fog(fogColor, fogNear, fogFar);
  // v75 less saturated blue sky, warm ground bounce
  scene.add(new THREE.HemisphereLight(0xb8c8e8, 0x57404a, hemi));
  const m = new THREE.DirectionalLight(keyColor, moon);
  m.position.set(...keyPos); m.castShadow = true;
  m.shadow.mapSize.set(2048, 2048);
  m.shadow.camera.left = -13; m.shadow.camera.right = 13;
  m.shadow.camera.top = 15; m.shadow.camera.bottom = -6;
  // v97: near/far were the 0.5/500 defaults — a 1000:1 depth range over a
  // stage ~20u deep wastes shadow-map precision (acne/shimmer). Key sits
  // ~17u out, so 3..42 covers the whole set with room to spare.
  m.shadow.camera.near = 3; m.shadow.camera.far = 42;
  m.shadow.camera.updateProjectionMatrix();
  // v71: normalBias kills acne/peter-panning on blocky faces better than
  // depth bias alone. v97: shadow.radius is IGNORED by PCFSoftShadowMap
  // (player.js) — penumbra softness comes from the contact blob below,
  // which now stretches/fades with light elevation and caster height.
  m.shadow.bias = -0.0002; m.shadow.normalBias = 0.03; m.shadow.radius = 4;
  scene.add(m);
  // v62 back/rim from behind-left, no shadow: separates hair/shoulders from
  // the backdrop and crowd instead of one flat frontal wash.
  const r = new THREE.DirectionalLight(rimColor, rim);
  r.position.set(-keyPos[0] * 0.8, 9, -10); scene.add(r);
  return m;
}
// v97 (role: soft-shadow-by-light-distance engineer): the contact blob
// used ONE fixed world offset (-0.13,-0.11) and a facing-aligned ellipse
// for every scene. Measured on ep101: interior scenes are lit by a single
// ceiling point light, so a character right of / in front of the lamp got
// a blob offset toward the lamp (wrong z sign, e.g. s06 npc), and nobody's
// blob elongated or faded with light elevation or height above ground —
// penumbra was constant, so lifted characters kept a hard dark sticker.
// placeContactShadow derives the blob from the scene's real shadow rig:
// direction away from the dominant light, stretch + offset + fade from
// cot(elevation) and height above ground (shadow of a lifted caster
// shifts by h*cot and diffuses). Directional key wins outdoors; indoors
// the nearest practical point light owns the blob.
export function contactShadowRig(root) {
  let top = root;
  while (top.parent) top = top.parent;
  if (top.userData.__shadowRig) return top.userData.__shadowRig;
  let dir = null; const points = [];
  top.traverse(o => {
    if (!o.isLight || !o.castShadow) return;
    const p = o.getWorldPosition(new THREE.Vector3());
    if (o.isDirectionalLight && !dir) dir = p;
    else if (o.isPointLight) points.push(p);
  });
  const rig = { dir, points };
  top.userData.__shadowRig = rig;
  return rig;
}
export function placeContactShadow(ch, rig, { hAbove = 0, stride = 1, seated = 1,
    baseOpacity = 0.34, yJitter = 0 } = {}) {
  const sh = ch.userData.contactShadow;
  if (!sh) return null;
  let ax = -0.76, az = -0.64, cot = 0.77; // fallback: old key direction
  if (rig && rig.dir) {
    const hl = Math.hypot(rig.dir.x, rig.dir.z) || 1;
    ax = -rig.dir.x / hl; az = -rig.dir.z / hl;
    cot = hl / Math.max(1, rig.dir.y);
  } else if (rig && rig.points.length) {
    let best = null, bd = 1e9;
    for (const p of rig.points) {
      const d = Math.hypot(ch.position.x - p.x, ch.position.z - p.z);
      if (d < bd) { bd = d; best = p; }
    }
    if (bd > 0.05) { ax = (ch.position.x - best.x) / bd; az = (ch.position.z - best.z) / bd; }
    cot = bd / Math.max(1, best.y - (ch.position.y - hAbove));
  }
  cot = Math.min(1.2, cot);
  const stretch = 1 + 0.55 * cot;              // low light = long penumbra
  const off = 0.05 + 0.20 * cot + hAbove * cot * 0.85;
  const ox = ax * off, oz = az * off;
  const ry = ch.rotation.y, cy = Math.cos(ry), sy = Math.sin(ry);
  sh.position.x = (ox * cy - oz * sy) / (ch.scale.x || 1);
  sh.position.z = (ox * sy + oz * cy) / (ch.scale.z || 1);
  sh.position.y = (0.02 + yJitter - hAbove) / (ch.scale.y || 1);
  // long axis along the away-from-light direction (plane local +x after
  // rotation.x=-PI/2 and root yaw ry points at world angle -(rotZ+ry))
  sh.rotation.set(-Math.PI / 2, 0, -Math.atan2(az, ax) - ry);
  const s = 1 + hAbove * 0.30;
  sh.scale.set(1.15 * s * stride * seated * stretch,
               0.58 * s * seated / Math.sqrt(stretch), 1);
  // area grows ~sqrt(stretch); opacity divides by the same so total
  // darkness is conserved and the edge reads diffuse, not bigger+blacker
  sh.material.opacity = Math.max(0.07, baseOpacity - hAbove * 0.19) / Math.sqrt(stretch);
  const info = { ax, az, cot, stretch, off, opacity: sh.material.opacity };
  ch.userData.shadowInfo = info;
  return info;
}
function stars(scene, n = 200) { // v64 fewer/bigger stars; v88 seeded: same sky every night scene
  const R = rng(10113);
  const pos = new Float32Array(n * 3);
  for (let i = 0; i < n; i++) { pos[i * 3] = (R() - 0.5) * 76; pos[i * 3 + 1] = 9 + R() * 24; pos[i * 3 + 2] = -26 - R() * 10; }
  const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  scene.add(new THREE.Points(geo, new THREE.PointsMaterial({ color: 0xe8eeff, size: 0.14, transparent: true, opacity: 0.85 })));
  const md = new THREE.Mesh(new THREE.CircleGeometry(1.5, 40), new THREE.MeshBasicMaterial({ color: 0xf2f0dc }));
  md.position.set(9.5, 12.5, -28); scene.add(md);
}
export function house(x, w, h, body, roof, litWin, z = -7.6, doorColor = 0x6b3d2a) {
  const g = new THREE.Group();
  const b = box(w, h, 3.4, body); b.position.y = h / 2; g.add(b);
  const r = new THREE.Mesh(new THREE.ConeGeometry(w * 0.74, h * 0.42, 4), mat(roof, 0.9));
  r.position.y = h + h * 0.21; r.rotation.y = Math.PI / 4; r.scale.z = 0.62; r.castShadow = true; g.add(r);
  const door = box(0.95, 1.9, 0.1, doorColor, 0.8); door.position.set(0, 0.95, 1.74); g.add(door);
  const knob = new THREE.Mesh(new THREE.SphereGeometry(0.06, 12, 10), mat(0xe8c85e, 0.35));
  knob.position.set(0.32, 0.95, 1.84); g.add(knob);
  for (const [wx, wy, lit] of litWin) {
    const win = new THREE.Mesh(new THREE.BoxGeometry(0.85, 1.05, 0.08),
      lit ? new THREE.MeshStandardMaterial({ color: 0xffc45e, emissive: 0xffa63e, emissiveIntensity: 1.5 }) : mat(0x1c2447, 0.4));
    win.position.set(wx, wy, 1.73); g.add(win);
    const f1 = box(0.95, 0.07, 0.09, 0x141830); f1.position.set(wx, wy, 1.74); g.add(f1);
    const f2 = box(0.07, 1.12, 0.09, 0x141830); f2.position.set(wx, wy, 1.74); g.add(f2);
  }
  g.position.set(x, 0.18, z);
  return g;
}
export function lamp(x, z = -2.2, on = true) {
  const g = new THREE.Group();
  const pole = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.08, 4.4, 10), mat(0x22263c, 0.6));
  pole.position.y = 2.2; pole.castShadow = true; g.add(pole);
  const bulb = new THREE.Mesh(new THREE.SphereGeometry(0.24, 20, 16),
    on ? new THREE.MeshStandardMaterial({ color: 0xffe2a0, emissive: 0xffc45e, emissiveIntensity: 2.6 }) : mat(0x8a8fa8, 0.5));
  bulb.position.y = 4.45; g.add(bulb);
  const cap = new THREE.Mesh(new THREE.ConeGeometry(0.42, 0.3, 16), mat(0x22263c, 0.6));
  cap.position.y = 4.78; g.add(cap);
  if (on) {
    const light = new THREE.PointLight(0xffbe62, 55, 15, 1.8);
    light.position.y = 4.4; light.castShadow = true; light.shadow.mapSize.set(1024, 1024);
    // v97: point shadows ran bias 0 / normalBias 0 / far 500 (defaults) —
    // acne on blocky faces and wasted depth range; match the key light.
    light.shadow.bias = -0.003; light.shadow.normalBias = 0.02;
    light.shadow.camera.near = 0.3; light.shadow.camera.far = 16;
    light.shadow.camera.updateProjectionMatrix();
    light.name = 'practical'; light.userData.baseI = 55;
    g.add(light);
    // v62 stage pool: the practical must visibly land somewhere
    const pool = new THREE.Mesh(new THREE.CircleGeometry(2.6, 28),
      new THREE.MeshBasicMaterial({ color: 0xffbe62, transparent: true, opacity: 0.13, depthWrite: false }));
    pool.rotation.x = -Math.PI / 2; pool.position.y = 0.03; pool.renderOrder = 1; g.add(pool);
  }
  g.position.set(x, 0.18, z);
  return g;
}

export function envStreet(scene, { dawn = false, day = false, sunset = false, lampsOn = true, centerLit = [[-1.7, 3.6, true], [1.7, 3.6, true], [1.7, 1.6, false]] } = {}) {
  baseLights(scene, day
    ? { hemi: 1.5, moon: 2.15, bg: 0x7ec3ee, fogColor: 0xaed8f2, fogNear: 22, fogFar: 60, keyColor: 0xfff1d6, keyPos: [10, 14, 6], rimColor: 0xbfe0ff, rim: 0.5 }
    : sunset
    ? { hemi: 1.2, moon: 1.9, bg: 0xf29a5e, fogColor: 0xf2b088, fogNear: 18, fogFar: 54, keyColor: 0xffb066, keyPos: [-9, 6, 5], rimColor: 0x7a8fd0, rim: 0.6 }
    : dawn
    ? { hemi: 1.35, moon: 1.9, bg: 0x8fa3cc, fogColor: 0xc7b49a, fogNear: 18, fogFar: 52, keyColor: 0xffe3c2, keyPos: [10, 8, 6], rimColor: 0xaac4ff, rim: 0.55 }
    : { hemi: 1.0, moon: 1.45, keyColor: 0xbdd2ff, keyPos: [8, 14, 7], rimColor: 0x8fb4ff, rim: 0.7 });
  if (!dawn && !day && !sunset) stars(scene);
  if (sunset) {
    const sun = new THREE.Mesh(new THREE.CircleGeometry(2.6, 40), new THREE.MeshBasicMaterial({ color: 0xffdf8a }));
    sun.position.set(-9, 5.2, -29); scene.add(sun);
  }
  if (day) {
    const sun = new THREE.Mesh(new THREE.CircleGeometry(2.0, 40), new THREE.MeshBasicMaterial({ color: 0xfff3b0 }));
    sun.position.set(11, 13, -30); scene.add(sun);
    for (const [cx, cy, s] of [[-9, 11.5, 1.6], [4, 13.5, 2.1], [13, 10.5, 1.3]]) {
      const cloud = new THREE.Group();
      for (const [ox, oy, r] of [[0, 0, 1], [1.1, -0.15, 0.75], [-1.1, -0.12, 0.8], [0.4, 0.35, 0.7]]) {
        const puff = new THREE.Mesh(new THREE.SphereGeometry(r * s, 18, 14),
          new THREE.MeshStandardMaterial({ color: 0xffffff, roughness: 1 }));
        puff.position.set(ox * s, oy * s, 0); puff.scale.y = 0.55; cloud.add(puff);
      }
      cloud.position.set(cx, cy, -27); scene.add(cloud);
    }
  }
  else if (dawn) { // v62: night street had BOTH moon/stars and this sun disc
    const sun = new THREE.Mesh(new THREE.CircleGeometry(1.7, 40), new THREE.MeshBasicMaterial({ color: 0xffe3ae }));
    sun.position.set(10, 8.5, -28); scene.add(sun);
  }
  const road = new THREE.Mesh(new THREE.PlaneGeometry(64, 32), mat(day ? 0x565b6e : dawn ? 0x4a4e66 : 0x2c3049, 0.95));
  road.rotation.x = -Math.PI / 2; road.receiveShadow = true; scene.add(road);
  const walk = box(64, 0.18, 4.6, day ? 0x9aa0b2 : dawn ? 0x6a6e88 : 0x4a4f6e); walk.material = texMat(texStone()); walk.position.set(0, 0.09, -3.4); scene.add(walk);
  for (let i = -6; i <= 6; i++) {
    const dash = box(1.5, 0.02, 0.22, 0xd8d8c8); dash.position.set(i * 3.2, 0.012, 2.6); scene.add(dash);
  }
  scene.add(house(-6.4, 5.2, 4.6, dawn ? 0x7d84ac : 0x565e8c, dawn ? 0x554e7c : 0x3a3560,
    [[-1.5, 3.2, !dawn], [1.5, 3.2, false], [-1.5, 1.5, false]]));
  scene.add(house(0, 5.6, 5.2, dawn ? 0x8d7fae : 0x6a5f8e, dawn ? 0x5e5082 : 0x453a66, centerLit));
  scene.add(house(6.4, 5.2, 4.4, dawn ? 0x7083b0 : 0x4f6390, dawn ? 0x4a5c84 : 0x35486e,
    [[-1.5, 3.0, false], [1.5, 3.0, !dawn], [-1.5, 1.5, !dawn]]));
  // v97: street lamps burned at noon (day scenes s04/s10/s15) — two extra
  // point shadow maps + warm pools + double shadows against the sun.
  scene.add(lamp(-4.6, -2.2, lampsOn && !dawn && !day));
  scene.add(lamp(4.6, -2.2, lampsOn && !dawn && !day));
}

// generic interior room: floor, back wall, side walls, ceiling lamp
export function envRoom(scene, { wall = 0x8d84a8, floor = 0x6b543e, warm = 0xffd9a0, lampOn = true, w = 13, h = 5.6, d = 9 } = {}) {
  scene.background = new THREE.Color(0x10142e);
  scene.fog = new THREE.Fog(0x141a38, 18, 46);
  scene.add(new THREE.HemisphereLight(0xd8dcec, 0x4a3a30, 0.85)); // v75 room fill less blue on skin
  const fill = new THREE.DirectionalLight(0xfff0dd, 0.55); // v62 face fill
  fill.position.set(-4, 3.5, 7); scene.add(fill);
  const rim = new THREE.DirectionalLight(0xffd9a0, 0.35);
  rim.position.set(5, 6, -6); scene.add(rim);
  const fl = box(w, 0.16, d, floor, 0.8); fl.position.set(0, -0.08, -1); scene.add(fl);
  const back = box(w, h, 0.24, wall, 0.92); back.position.set(0, h / 2, -1 - d / 2); scene.add(back);
  for (const s of [-1, 1]) {
    const side = box(0.24, h, d, new THREE.Color(wall).multiplyScalar(0.86).getHex(), 0.92);
    side.position.set(s * w / 2, h / 2, -1); scene.add(side);
  }
  const ceil = box(w, 0.2, d, 0xe8e2d4, 0.95); ceil.position.set(0, h + 0.1, -1); scene.add(ceil);
  const shade = new THREE.Mesh(new THREE.ConeGeometry(0.55, 0.5, 20, 1, true), mat(0xf2e3c2, 0.7));
  shade.position.set(0, h - 0.55, -1.6); scene.add(shade);
  if (lampOn) {
    const bulb = new THREE.Mesh(new THREE.SphereGeometry(0.17, 16, 12),
      new THREE.MeshStandardMaterial({ color: 0xffe9bb, emissive: 0xffcf7e, emissiveIntensity: 2.4 }));
    bulb.position.set(0, h - 0.72, -1.6); scene.add(bulb);
    const light = new THREE.PointLight(warm, 60, 17, 1.8);
    light.position.set(0, h - 0.85, -1.6); light.castShadow = true; light.shadow.mapSize.set(1024, 1024);
    light.shadow.bias = -0.003; light.shadow.normalBias = 0.02; // v97, see lamp()
    light.shadow.camera.near = 0.3; light.shadow.camera.far = 18;
    light.shadow.camera.updateProjectionMatrix();
    light.name = 'practical'; light.userData.baseI = 60;
    scene.add(light);
  }
  return { backZ: -1 - d / 2 + 0.12, floorY: 0 };
}

export function doorUnit({ color = 0x6b3d2a, peephole = false, sign = null } = {}) {
  const g = new THREE.Group();
  const frame = box(1.5, 3.1, 0.22, 0xe8e0cc, 0.8); frame.position.y = 1.55; g.add(frame);
  const door = box(1.26, 2.92, 0.14, color, 0.75); door.position.set(0, 1.46, 0.06); g.add(door);
  for (const y of [2.25, 1.35, 0.55]) {
    const panel = box(0.92, 0.72, 0.04, new THREE.Color(color).multiplyScalar(0.85).getHex(), 0.75);
    panel.position.set(0, y, 0.14); g.add(panel);
  }
  const knob = new THREE.Mesh(new THREE.SphereGeometry(0.085, 16, 12), mat(0xe8c85e, 0.3));
  knob.position.set(0.46, 1.42, 0.2); knob.castShadow = true; g.add(knob);
  g.userData.knob = knob;
  if (peephole) {
    const ph = new THREE.Mesh(new THREE.CylinderGeometry(0.055, 0.055, 0.05, 16), mat(0x14141c, 0.3));
    ph.rotation.x = Math.PI / 2; ph.position.set(0, 2.05, 0.15); g.add(ph);
  }
  if (sign) {
    const s = textPlane(sign, 0.85, 0.42, { bg: '#f2e9d4', fg: '#3a2c20', size: 120 });
    s.position.set(0, 2.62, 0.16); g.add(s);
  }
  return g;
}

export function sofa(color = 0x4f6fa8) {
  const g = new THREE.Group();
  const base = rbox(3.1, 0.75, 1.35, color, 0.14); base.position.y = 0.5; g.add(base);
  const back = rbox(3.1, 1.15, 0.4, color, 0.14); back.position.set(0, 1.25, -0.52); g.add(back);
  for (const s of [-1, 1]) { const arm = rbox(0.45, 0.95, 1.35, color, 0.14); arm.position.set(1.42 * s, 0.85, 0); g.add(arm); }
  for (const s of [-0.72, 0.72]) { const cush = rbox(1.32, 0.3, 1.1, new THREE.Color(color).multiplyScalar(1.14).getHex(), 0.12); cush.position.set(s, 0.98, 0.05); g.add(cush); }
  return g;
}
export function tvUnit(on = true) {
  const g = new THREE.Group();
  const stand = box(2.6, 0.65, 0.6, 0x4a3626, 0.8); stand.position.y = 0.33; g.add(stand);
  const tv = box(2.7, 1.55, 0.1, 0x14141c, 0.4); tv.position.y = 1.55; g.add(tv);
  const screen = new THREE.Mesh(new THREE.PlaneGeometry(2.5, 1.36),
    on ? new THREE.MeshStandardMaterial({ color: 0x9fd4ff, emissive: 0x5ea8e8, emissiveIntensity: 0.9 }) : mat(0x1c2447, 0.35));
  screen.position.set(0, 1.55, 0.06); g.add(screen);
  g.userData.screen = screen;
  return g;
}
export function windowUnit({ lit = false, curtain = 0x7a4a6e, morning = false } = {}) {
  const g = new THREE.Group();
  const frame = box(1.9, 2.3, 0.16, 0xe8e0cc, 0.8); g.add(frame);
  const glass = new THREE.Mesh(new THREE.PlaneGeometry(1.66, 2.06),
    morning ? new THREE.MeshStandardMaterial({ color: 0xbfe3f2, emissive: 0x9fd0e8, emissiveIntensity: 0.85 })
    : lit ? new THREE.MeshStandardMaterial({ color: 0x2a3a6e, emissive: 0x1c2c58, emissiveIntensity: 0.7 }) : mat(0x141c3e, 0.35));
  glass.position.z = 0.09; g.add(glass);
  if (morning) { // v32 mặt trời + vệt mây sáng: sáng hôm sau đọc được tắt tiếng
    const sun = new THREE.Mesh(new THREE.CircleGeometry(0.30, 24),
      new THREE.MeshBasicMaterial({ color: 0xffd23e }));
    sun.position.set(-0.42, 0.55, 0.10); g.add(sun);
    for (const [cx, cy, cw] of [[0.35, 0.62, 0.85], [-0.15, -0.35, 1.1]]) {
      const cloud = rbox(cw, 0.16, 0.03, 0xffffff, 0.07);
      cloud.position.set(cx, cy, 0.10); g.add(cloud);
    }
  }
  const mull1 = box(0.07, 2.06, 0.05, 0xe8e0cc); mull1.position.z = 0.11; g.add(mull1);
  const mull2 = box(1.66, 0.07, 0.05, 0xe8e0cc); mull2.position.z = 0.11; g.add(mull2);
  for (const s of [-1, 1]) {
    const cur = rbox(0.5, 2.5, 0.14, curtain, 0.06); cur.position.set(1.12 * s, 0.05, 0.14); g.add(cur);
  }
  return g;
}
export function deskUnit() {
  const g = new THREE.Group();
  const top = box(1.5, 0.09, 0.85, 0xc9a876, 0.7); top.position.y = 0.92; g.add(top);
  for (const [x, z] of [[-0.66, -0.34], [0.66, -0.34], [-0.66, 0.34], [0.66, 0.34]]) {
    const leg = box(0.08, 0.92, 0.08, 0x8a8fa8, 0.5); leg.position.set(x, 0.46, z); g.add(leg);
  }
  const chairSeat = box(0.85, 0.09, 0.8, 0x4f6fa8, 0.7); chairSeat.position.set(0, 0.55, 0.85); g.add(chairSeat);
  const chairBack = box(0.85, 0.95, 0.09, 0x4f6fa8, 0.7); chairBack.position.set(0, 1.05, 1.22); g.add(chairBack);
  for (const [x, z] of [[-0.36, 0.55], [0.36, 0.55], [-0.36, 1.15], [0.36, 1.15]]) {
    const leg = box(0.07, 0.55, 0.07, 0x8a8fa8, 0.5); leg.position.set(x, 0.27, z); g.add(leg);
  }
  const book = box(0.55, 0.07, 0.4, 0xe85e6e, 0.7); book.position.set(-0.25, 1.0, 0); book.rotation.y = 0.2; g.add(book);
  return g;
}
export function shelfUnit(colors = [0xe85e6e, 0xf2b41f, 0x2fa39a, 0x2f7fe0, 0xf6b8c8]) {
  const g = new THREE.Group();
  for (let s = 0; s < 4; s++) {
    const shelf = box(3.4, 0.09, 0.75, 0xd8dce8, 0.6); shelf.position.y = 0.45 + s * 0.78; g.add(shelf);
    for (let i = 0; i < 7; i++) {
      const item = rbox(0.34, 0.52, 0.4, colors[(i + s) % colors.length], 0.05);
      item.position.set(-1.42 + i * 0.48, 0.45 + s * 0.78 + 0.31, 0); g.add(item);
    }
  }
  for (const x of [-1.72, 1.72]) { const side = box(0.09, 3.3, 0.75, 0xb8bdd0, 0.6); side.position.set(x, 1.65, 0); g.add(side); }
  return g;
}
export function bedUnit(color = 0x4f6fa8) {
  const g = new THREE.Group();
  const frame = box(2.0, 0.55, 3.4, 0x6b4a33, 0.8); frame.position.y = 0.4; g.add(frame);
  const mattress = rbox(1.9, 0.4, 3.3, 0xf2ead8, 0.1); mattress.position.y = 0.85; g.add(mattress);
  const blanket = rbox(1.94, 0.28, 2.1, color, 0.1); blanket.position.set(0, 1.0, 0.55); g.add(blanket);
  const pillow = rbox(1.1, 0.3, 0.7, 0xffffff, 0.12); pillow.position.set(0, 1.12, -1.25); g.add(pillow);
  const head = box(2.0, 1.5, 0.18, 0x6b4a33, 0.8); head.position.set(0, 1.1, -1.72); g.add(head);
  return g;
}
export function phoneProp() {
  const g = new THREE.Group();
  const body = rbox(0.34, 0.66, 0.05, 0x14141c, 0.04, 0.4); g.add(body);
  const screen = new THREE.Mesh(new THREE.PlaneGeometry(0.29, 0.58),
    new THREE.MeshStandardMaterial({ color: 0xcfe4ff, emissive: 0x8fc0f0, emissiveIntensity: 1.1 }));
  screen.position.z = 0.03; g.add(screen);
  g.userData.screen = screen;
  return g;
}

// procedural textures (canvas) — wood / checker / stone / brick
export function canvasTexture(draw, repeat = 4) {
  const c = document.createElement('canvas'); c.width = c.height = 256;
  draw(c.getContext('2d'));
  const t = new THREE.CanvasTexture(c);
  t.colorSpace = THREE.SRGBColorSpace;
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(repeat, repeat);
  t.anisotropy = 8; // v64
  return t;
}
export const texChecker = (a = '#e8e4da', b = '#4a4f5e') => canvasTexture(g => {
  g.fillStyle = a; g.fillRect(0, 0, 256, 256); g.fillStyle = b;
  g.fillRect(0, 0, 128, 128); g.fillRect(128, 128, 128, 128);
}, 6);
export const texWood = (base = '#9a6f45') => canvasTexture(g => {
  const R = rng(10137); // v88 seeded
  g.fillStyle = base; g.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 4; i++) {
    g.fillStyle = 'rgba(60,38,20,.55)'; g.fillRect(0, i * 64, 256, 4);
    for (let j = 0; j < 14; j++) {
      g.strokeStyle = `rgba(70,45,24,${0.12 + R() * 0.2})`;
      g.lineWidth = 2; g.beginPath();
      const y = i * 64 + 8 + R() * 50;
      g.moveTo(0, y); g.bezierCurveTo(80, y + 4, 170, y - 4, 256, y); g.stroke();
    }
  }
}, 4);
export const texStone = () => canvasTexture(g => {
  const R = rng(10131); // v88 seeded: same sidewalk in market/street/bus scenes
  g.fillStyle = '#8a7a68'; g.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 26; i++) {
    g.fillStyle = ['#9a8874', '#7a6a58', '#a89480', '#6e5f4f'][i % 4];
    g.beginPath();
    g.ellipse(R() * 256, R() * 256, 26 + R() * 34, 18 + R() * 24, R(), 0, 7);
    g.fill(); g.strokeStyle = 'rgba(40,32,24,.6)'; g.lineWidth = 3; g.stroke();
  }
}, 5);
export function texMat(tex, rough = 0.9) {
  return new THREE.MeshStandardMaterial({ map: tex, roughness: rough });
}

// ---- v2 (rotoichoi-style): dynamic sign, crowd, weather, new envs ----
import { buildCharacter, poseIdle, poseWalk, poseCharacter, resetPose } from './character.js';

// deterministic rng so stills/renders match
export function rng(seed = 13) { let s = seed >>> 0 || 1; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }

// text plane whose text can change over time ("show the rule with numbers")
export function dynTextPlane(text, w, h, { bg = '#14141c', fg = '#ffd23e', size = 120, texScale = 1 } = {}) {
  const c = document.createElement('canvas'); [c.width, c.height] = signCanvasSize(w, h, texScale); // v99
  const g = c.getContext('2d');
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16; // v99
  const mesh = new THREE.Mesh(new THREE.PlaneGeometry(w, h),
    new THREE.MeshStandardMaterial({ map: t, roughness: 0.5, emissive: 0x222222 }));
  mesh.userData.signTex = [c.width, c.height];
  let cur = null;
  mesh.userData.setText = (txt) => {
    if (txt === cur) return; cur = txt;
    const k = c.width / 1024; // v99 border/font were tuned at 1024 wide
    g.fillStyle = bg; g.fillRect(0, 0, c.width, c.height);
    g.strokeStyle = fg; g.lineWidth = 20 * k; g.strokeRect(16 * k, 16 * k, c.width - 32 * k, c.height - 32 * k);
    g.fillStyle = fg; g.textAlign = 'center'; g.textBaseline = 'middle';
    const lines = String(txt).split('\n');
    let fs = size * 2 * k;
    g.font = `800 ${fs}px system-ui, sans-serif`;
    const maxW = Math.max(...lines.map(ln => g.measureText(ln).width));
    if (maxW > c.width * 0.88) { fs = Math.floor(fs * c.width * 0.88 / maxW); g.font = `800 ${fs}px system-ui, sans-serif`; }
    lines.forEach((ln, i) => g.fillText(ln, c.width / 2, c.height / 2 + (i - (lines.length - 1) / 2) * fs * 1.15));
    t.needsUpdate = true;
  };
  mesh.userData.setText(text);
  return mesh;
}

// price board on a stand; player updates via props.signValues [{at, text}]
export function priceBoard(text = '5.000đ', w = 1.9, h = 1.1) {
  const g = new THREE.Group();
  const board = dynTextPlane(text, w, h, { bg: '#fff8e8', fg: '#c82c3c', size: 130 });
  board.position.y = 1.55; g.add(board);
  for (const s of [-1, 1]) { const leg = box(0.09, 1.15, 0.09, 0x6b4a33); leg.position.set(0.7 * s, 0.55, -0.05); g.add(leg); }
  g.userData.dynSign = board;
  return g;
}

// v81 crowd eyeline helpers: facing dir is (sin ry, cos ry), so the world
// yaw that looks at a point is atan2(dx, dz). Deterministic hash from the
// member phase (no extra rng() calls, so crowd layout never shifts).
const clampN = (v, a, b) => Math.max(a, Math.min(b, v));
const wrapPi = a => { while (a > Math.PI) a -= Math.PI * 2; while (a < -Math.PI) a += Math.PI * 2; return a; };
const smoother = q => { q = clampN(q, 0, 1); return q * q * q * (q * (q * 6 - 15) + 10); };
const phaseHash = (phase, salt) => { const s = Math.sin(phase * 12.9898 + salt * 78.233) * 43758.5453; return s - Math.floor(s); };
// head yaw (relative to body) that aims at (tx,tz) from (x,z), neck-clamped
export function crowdGazeYaw(x, z, bodyRy, tx, tz, maxYaw = 0.62) {
  return clampN(wrapPi(Math.atan2(tx - x, tz - z) - bodyRy), -maxYaw, maxYaw);
}
const CROWD_TOPS = [0xe85e6e, 0xf2b41f, 0x2fa39a, 0x2f7fe0, 0x9a6ee8, 0xf28c4a, 0x6ec86e, 0xe8e2d4];
const CROWD_HAIR = [0x2a211c, 0x5a4030, 0x8a5a34, 0x3a3a42, 0xc86e3a];
// background crowd: simple NPCs idle/walking; animate with animateCrowd(group, lt)
export function crowd(n = 8, { seed = 13, xRange = [-5.5, 5.5], zRange = [-4.6, -2.6], y = 0, walkers = 0.4, edgeLanes = false } = {}) {
  const R = rng(seed);
  const g = new THREE.Group();
  const members = [];
  for (let i = 0; i < n; i++) {
    const ch = buildCharacter('npc', ['smile', 'neutral', 'smug'][i % 3], {
      outline: false, // v100: contour hull is for the lead cast only
      palette: { top: CROWD_TOPS[i % CROWD_TOPS.length], topDark: CROWD_TOPS[(i + 3) % CROWD_TOPS.length],
                 hair: CROWD_HAIR[i % CROWD_HAIR.length], pants: [0x4a4f5e, 0x6b4a33, 0x2c3e63][i % 3] },
    });
    // v26: edgeLanes xếp crowd hai mép khung (thấy vỗ tay/quay đầu),
    // không chôn sau nhân vật chính ở giữa khung
    const x = edgeLanes ? (i % 2 ? 1 : -1) * (2.7 + R() * 2.4)
                        : xRange[0] + R() * (xRange[1] - xRange[0]);
    const z = zRange[0] + R() * (zRange[1] - zRange[0]);
    ch.position.set(x, y, z);
    ch.rotation.y = (R() - 0.5) * 0.9;
    ch.scale.setScalar(0.92 + R() * 0.14);
    const ph = phoneProp(); ph.scale.setScalar(1.35);
    ph.position.set(0.18, 1.86, 0.48); ph.rotation.x = -0.15; ph.visible = false; // v35 quay phim s10 to/cao, đọc được từ xa
    ch.add(ph); ch.userData.filmPhone = ph;
    g.add(ch);
    // v84 depth-layer choreography: before, every crowd member played at
    // the same saturation, gesture size, walking pace and reaction delay
    // whatever row they stood in, walkers shared one exact z line and
    // passed through each other, and standing members could spawn
    // overlapped. depth01: 0 = front row of the crowd band, 1 = back row.
    const zSpan = Math.max(0.001, zRange[1] - zRange[0]);
    const depth01 = clampN((zRange[1] - z) / zSpan, 0, 1);
    const phase = R() * 6.28, isWalker = R() < walkers;
    // opposite walking directions get separate lanes (background only;
    // the lone foreground walker keeps its authored z)
    // absolute lanes around the band centre: a mere offset still let a
    // far-row walker heading one way share z with a near-row walker
    // heading the other (measured lane gap -0.08 before this fix)
    const laneZ = (isWalker && z < -2)
      ? (zRange[0] + zRange[1]) / 2 + (Math.cos(phase) > 0 ? 0.30 : -0.30) : z;
    ch.position.z = laneZ;
    // atmospheric separation: back rows cool/desaturate toward haze so
    // the eye reads layers instead of one flat chorus line. Face/shadow/
    // emissive materials are left alone (map or emissive check).
    if (depth01 > 0.03) {
      const haze = new THREE.Color(0x9db4c8);
      ch.traverse(o => {
        const mt = o.material;
        if (mt && mt.isMeshStandardMaterial && !mt.map && !(mt.emissiveIntensity > 0.05))
          mt.color.lerp(haze, depth01 * 0.22);
      });
    }
    members.push({ ch, x0: x, z0: laneZ, y0: y, ry0: ch.rotation.y, phase, walker: isWalker, depth01,
      amp: 0.8 + R() * 1.6,
      // back rows amble, front rows bustle: parallax between layers;
      // poseWalk foot-lock already keys off m.speed so feet stay planted
      speed: (0.45 + R() * 0.4) * (1.08 - 0.26 * depth01),
      talkArm: i % 2, talkFreq: 1.25 + R() * 0.65, talkPeriod: 5.2 + R() * 3.4, talkDuty: 0.38 + R() * 0.22,
      xRange: edgeLanes ? (x > 0 ? [2.7, 5.4] : [-5.4, -2.7]) : xRange }); // v26 walker ở yên làn mép; v63 nhịp nói riêng từng người
  }
  // v84 standing separation: relax overlapped standing pairs apart in x
  // (z layer untouched), clamped to each member's own lane range
  for (let pass = 0; pass < 12; pass++)
    for (let i = 0; i < members.length; i++) for (let j = i + 1; j < members.length; j++) {
      const a = members[i], b = members[j];
      if (a.walker || b.walker) continue;
      const dx = b.x0 - a.x0, dz = b.z0 - a.z0, d = Math.hypot(dx, dz);
      if (d >= 0.85 || Math.abs(dz) >= 0.85) continue;
      const need = Math.sqrt(0.85 * 0.85 - dz * dz), push = (need - Math.abs(dx)) / 2 + 0.01;
      const sgn = dx >= 0 ? 1 : -1;
      a.x0 = clampN(a.x0 - sgn * push, a.xRange[0], a.xRange[1]);
      b.x0 = clampN(b.x0 + sgn * push, b.xRange[0], b.xRange[1]);
      a.ch.position.x = a.x0; b.ch.position.x = b.x0;
    }
  // v81: each standing member gets a conversation partner (nearest other
  // member) so talk gestures have someone to look at; walkers keep none.
  for (const m of members) {
    let best = null, bd = 1e9;
    for (const o of members) {
      if (o === m) continue;
      // penalise partners behind: a neck clamp cannot look backwards,
      // and a clamped sideways stare at someone behind reads wrong
      const d = Math.hypot(o.x0 - m.x0, o.z0 - m.z0) + (o.z0 < m.z0 - 0.2 ? 2.5 : 0);
      if (d < bd) { bd = d; best = o; }
    }
    // gaze point pulled in front of the crowd line: conversation pairs
    // stand diagonally facing each other, not side-by-side in a row
    m.partner = (best && bd < 4.2) ? [best.x0, Math.max(best.z0, m.z0 + 0.9)] : null;
  }
  g.userData.members = members;
  return g;
}
// v24: crowd phản ứng sự kiện (vỗ tay/quay đầu nhìn) lệch pha theo từng người
let crowdReact = null;
export function setCrowdReact(r) { crowdReact = r; }
export function animateCrowd(g, lt, t = 0) {
  // v21 (Ken: thế giới sống): người qua lại đi liên tục theo làn hậu cảnh,
  // người đứng thì trò chuyện ra dấu. Chậm, có mục đích, không rung lắc.
  for (const m of g.userData.members || []) {
    resetPose(m.ch);
    m.ch.position.y = m.y0 ?? m.ch.position.y; // v63 hết vỗ tay là về mặt đất, không lơ lửng
    if (m.walker) {
      // v63 biên đạo đám đông: hết làn thì quay đầu đi ngược (ping-pong),
      // không teleport về đầu làn; bước chân khớp tốc độ mặt đất
      // (foot-lock poseWalk amp 0,8: 0,693 m/chu kỳ -> 9,07 rad/m,
      // trước đây 4,4 rad/m làm chân trượt ~2x).
      const dir = Math.cos(m.phase) > 0 ? 1 : -1;
      const [xa, xb] = m.xRange || [-6, 6], span = xb - xa;
      const u01 = (((m.x0 - xa) + dir * lt * m.speed) % (2 * span) + 2 * span) % (2 * span);
      const going = u01 < span ? dir : -dir;
      m.ch.position.x = xa + (u01 < span ? u01 : 2 * span - u01);
      // quay đầu mượt trong vùng 0,9 m cuối làn thay vì snap 90 độ
      const edge = Math.min(u01, Math.abs(u01 - span), 2 * span - u01);
      const turnK = Math.min(1, edge / 0.9), turnS = turnK * turnK * (3 - 2 * turnK);
      m.ch.rotation.y = going * (Math.PI / 2) * (0.25 + 0.75 * turnS);
      poseWalk(m.ch, lt * m.speed * 9.07 / (m.ch.scale.x || 1) + m.phase, 0.8); // v93: sải chân nhân theo scale nên pha bước phải chia scale, không thì người scale 0.8 trượt chân 20%
      // v81 walker eyeline: before, walkers stared dead ahead forever.
      // Now most glance at the main action (focus, else centre) while
      // passing it, head-only so the lane/foot-lock never changes; the
      // rest hold a stepped scan offset that changes every ~4s with a
      // smooth saccade, not a continuous sine sway.
      const u = m.ch.userData;
      const fx = crowdReact?.focus?.[0] ?? 0, fz = crowdReact?.focus?.[1] ?? 0;
      const near = smoother((3.2 - Math.abs(m.ch.position.x - fx)) / 1.4);
      const glanceK = phaseHash(m.phase, 3) < 0.68 ? near : 0;
      const scanStep = Math.floor((lt + m.phase * 1.7) / 4.1);
      const scanFrac = ((lt + m.phase * 1.7) % 4.1) / 4.1;
      const scanFrom = (phaseHash(m.phase + scanStep, 5) - 0.5) * 0.30;
      const scanTo = (phaseHash(m.phase + scanStep + 1, 5) - 0.5) * 0.30;
      const scan = scanFrom + (scanTo - scanFrom) * smoother(scanFrac / 0.10);
      const toAction = crowdGazeYaw(m.ch.position.x, m.z0, m.ch.rotation.y, fx, fz);
      u.headG.rotation.y = scan * (1 - glanceK) + toAction * glanceK;
      u.headG.rotation.x = 0.05 * (1 - glanceK) - 0.03 * glanceK;
    } else {
      // v63: nói theo cụm có nghỉ (rest -> ra dấu -> rest), mỗi người
      // một tay/tần số/nhịp riêng; hết cụm là đứng yên thật, không
      // còn sine 1,7 Hz liên tục giống nhau cho cả đám.
      poseIdle(m.ch, 0, 0);
      const u = m.ch.userData;
      const local = ((lt + m.phase * 1.93) % m.talkPeriod) / m.talkPeriod;
      // v84: back-row gestures play smaller (full-size arm waves at the
      // back read as noise and compete with the leads)
      const env = (local < m.talkDuty
        ? Math.sin(Math.PI * Math.min(1, local / m.talkDuty)) ** 1.5 : 0) * (1 - 0.28 * (m.depth01 ?? 0));
      const cyc = Math.sin(lt * m.talkFreq * 6.283 + m.phase);
      const arm = m.talkArm ? u.armL : u.armR, elb = m.talkArm ? u.elbowL : u.elbowR;
      const arm2 = m.talkArm ? u.armR : u.armL;
      arm.rotation.x = (-0.55 + cyc * 0.32) * env;
      elb.rotation.x = -0.14 + (-0.38 + Math.cos(lt * m.talkFreq * 6.283 + m.phase) * 0.26) * env;
      arm2.rotation.x = -0.12 * env * (0.5 + 0.5 * cyc);
      u.headG.rotation.x = Math.max(0, Math.sin(lt * m.talkFreq * 3.14 + m.phase)) * 0.10 * env; // gật khi nói
      // v81 talker eyeline: before, head yaw was a free sine sway aimed at
      // nobody. Now gaze holds on the conversation partner (listening
      // counts, not only while gesturing), body turns a third of the way
      // during a talk burst, and every ~7-12s a brief glance breaks to
      // the main action and returns (rest -> glance -> rest).
      const fx = crowdReact?.focus?.[0] ?? 0, fz = crowdReact?.focus?.[1] ?? 0;
      const partnerRel = m.partner
        ? crowdGazeYaw(m.x0, m.z0, m.ry0, m.partner[0], m.partner[1], 0.58)
        : (phaseHash(m.phase, 7) - 0.5) * 0.36;
      const actionRel = crowdGazeYaw(m.x0, m.z0, m.ry0, fx, fz, 0.58);
      const gPeriod = 7 + phaseHash(m.phase, 11) * 5;
      const gLocal = (lt + m.phase * 2.31) % gPeriod;
      const glanceEnv = smoother(gLocal / 0.32) * (1 - smoother((gLocal - 1.15) / 0.32));
      const desiredRel = partnerRel * (1 - glanceEnv) + actionRel * glanceEnv;
      const bodyOff = desiredRel * 0.32 * Math.max(env, glanceEnv * 0.6);
      m.ch.rotation.y = m.ry0 + bodyOff;
      u.headG.rotation.y = clampN(desiredRel - bodyOff, -0.62, 0.62);
      u.body.position.x = Math.sin(lt * 0.45 + m.phase) * 0.02 * env; // dồn trọng lượng nhẹ
    }
    if (m.ch.userData.filmPhone && !(crowdReact && crowdReact.kind === 'film')) m.ch.userData.filmPhone.visible = false;
    // v24 reaction overlay: sự kiện lan truyền lệch pha 0/0.03/0.06... theo người,
    // người tiền cảnh (z0=0) không tham gia để không che hành động chính
    if (crowdReact && m.z0 < -2) {
      const idx = g.userData.members.indexOf(m);
      // v81: reaction delay is per-person hash (was idx%5 metronome), and
      // every reaction aims at the real focus point from THIS member's
      // position (was body->0.25/head->+0.3 for everyone, so half the
      // crowd looked away from the action; clap/film heads zeroed to
      // camera instead of the performer/subject).
      // v84: reaction wave travels outward from the focus point (near
      // rows react first, back rows a beat later) instead of pure hash
      const delay = phaseHash(m.phase, 13) * 0.03
        + Math.min(0.14, Math.hypot(m.ch.position.x - (crowdReact.focus?.[0] ?? 0), m.z0 - (crowdReact.focus?.[1] ?? 0)) * 0.018);
      let k = Math.max(0, Math.min(1, (t - crowdReact.at - delay) / 0.28)); // v63 lan truyền mềm hơn (trước /0,10 giật)
      if (crowdReact.until != null) k *= Math.max(0, Math.min(1, (crowdReact.until - t) / 0.08)); // v34 tắt đúng beat
      if (k > 0) {
        const u = m.ch.userData;
        const fx = crowdReact.focus?.[0] ?? 0, fz = crowdReact.focus?.[1] ?? 0;
        const jitter = (phaseHash(m.phase, 17) - 0.5) * 0.10;
        const aimBody = (bodyShare) => {
          const worldYaw = Math.atan2(fx - m.ch.position.x, fz - m.z0) + jitter;
          const bodyTarget = m.ch.rotation.y + wrapPi(worldYaw - m.ch.rotation.y) * bodyShare;
          m.ch.rotation.y += wrapPi(bodyTarget - m.ch.rotation.y) * k;
          const headTarget = crowdGazeYaw(m.ch.position.x, m.z0, m.ch.rotation.y, fx, fz);
          u.headG.rotation.y += (headTarget - u.headG.rotation.y) * k;
        };
        if (crowdReact.kind === 'clap') {
          const cl = Math.sin(lt * 9 + m.phase) * 0.28 * k;
          u.armL.rotation.x = -1.9 * k + cl; u.armR.rotation.x = -1.9 * k - cl;
          u.armL.rotation.z = 0.35 * k; u.armR.rotation.z = -0.35 * k;
          u.elbowL.rotation.x = -0.4 * k; u.elbowR.rotation.x = -0.4 * k;
          m.ch.position.y = (m.y0 ?? 0.18) + Math.abs(Math.sin(lt * 4.5 + m.phase)) * 0.05 * (1 - 0.35 * (m.depth01 ?? 0)) * k; // v63 crowdY, v84 back rows bounce less
          aimBody(0.55); // clap facing the performer, head takes the rest
        } else if (crowdReact.kind === 'film') { // v34 giơ điện thoại quay (101 s10)
          aimBody(0.85); // body+phone aim at the subject, not fixed 0.15
          const raise = 1.35 + (idx % 3) * 0.18; // v36 mỗi người giơ điện thoại cao thấp khác nhau
          u.armL.rotation.x = -raise * k; u.armR.rotation.x = -raise * k;
          u.armL.rotation.z = 0.18 * k; u.armR.rotation.z = -0.18 * k;
          u.elbowL.rotation.x = -0.25 * k; u.elbowR.rotation.x = -0.25 * k;
          if (m.ch.userData.filmPhone) m.ch.userData.filmPhone.visible = k > 0.35;
        } else { // 'turn': quay đầu/thân nhìn về phía hành động chính
          aimBody(0.65);
          u.armR.rotation.x = -0.9 * k; // tay chỉ/giữ miệng ngạc nhiên
        }
      }
    }
  }
  // v83 crowd contact shadows: crowd blobs used to sit dead-centre under
  // the feet (main cast blobs offset away from key light since v71, so
  // the crowd contradicted the light), all at identical y/opacity, so a
  // tight crowd stacked into one black puddle. Same world-space light
  // offset as player.js, index y-jitter, and opacity divided by pairwise
  // overlap so N stacked blobs read as one shadow. Background cast sits
  // slightly lighter (0.30) than leads (0.34) for depth separation.
  const ms = g.userData.members || [];
  const rig = contactShadowRig(g); // v97: same light-derived blob as leads
  ms.forEach((m, i) => {
    const sh = m.ch.userData.contactShadow;
    if (!sh) return;
    placeContactShadow(m.ch, rig, {
      hAbove: Math.max(0, m.ch.position.y - (m.y0 ?? 0)),
      baseOpacity: 0.30, yJitter: (i % 8) * 0.0015 });
    let ov = 0;
    for (let j = 0; j < ms.length; j++) {
      if (j === i) continue;
      const o = ms[j].ch;
      const d = Math.hypot(m.ch.position.x - o.position.x, m.ch.position.z - o.position.z);
      const q = Math.max(0, 1 - d / 1.35);
      ov += q * q * (3 - 2 * q);
    }
    sh.material.opacity /= (1 + 0.85 * ov); // v97: keep penumbra fade, then overlap
  });
}

// v72 wind gust envelope: deterministic in lt, bursts with real lulls
// (before: hair/skirt gust was a continuous same-phase sine for every
// character, and rain streaks slanted while drops fell straight down).
// Returns 0..1; one gust pulse every ~7s, quiet between pulses.
export function windGust(lt) {
  const ph = ((lt % 7) + 7) % 7 / 7;
  const d = (ph - 0.32) / 0.10;
  const d2 = (ph - 0.78) / 0.06;
  return Math.min(1, Math.exp(-d * d) + 0.55 * Math.exp(-d2 * d2));
}
// rain: falling streaks (LineSegments), animate with animateRain(obj, lt).
// v72: fully deterministic in lt (before: each animateRain call moved every
// drop down 0.22 regardless of lt, so scrubbing / re-rendering at another
// frame rate changed the rain, and calling setTime twice at the same lt
// moved it). Drops now drift sideways with the wind, each drop has its own
// fall speed, streak tilt matches its velocity vector and the gust, and
// far drops are dimmer (vertex colour by depth) instead of one flat layer.
export function rain(n0 = 900, { w = 26, h = 13, d = 16 } = {}) {
  const n = Math.round(n0 * 0.5); // v64 half the 1px streaks, longer/brighter below
  const pos = new Float32Array(n * 6);
  const col = new Float32Array(n * 6);
  const base = new Float32Array(n * 4); // x, y, z, speed
  const R = rng(99);
  for (let i = 0; i < n; i++) {
    const x = (R() - 0.5) * w, y = R() * h, z = -d / 2 + R() * d;
    const speed = 5.6 + R() * 2.8; // per-drop fall speed, was uniform
    base.set([x, y, z, speed], i * 4);
    pos.set([x, y, z, x - 0.10, y - 0.62, z], i * 6);
    const fade = 0.45 + 0.55 * ((z + d / 2) / d); // far rain dimmer
    col.set([0.74 * fade, 0.85 * fade, 0.95 * fade, 0.74 * fade, 0.85 * fade, 0.95 * fade], i * 6);
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  geo.setAttribute('color', new THREE.BufferAttribute(col, 3));
  const pts = new THREE.LineSegments(geo, new THREE.LineBasicMaterial({ vertexColors: true, transparent: true, opacity: 0.62 }));
  pts.userData.rainH = h; pts.userData.rainLen = 0.62; pts.userData.rainBase = base; pts.userData.rainW = w;
  // v27 môi trường phản ứng mưa: vũng nước loang trên mặt đường (y=0,195,
  // trên mặt vỉa 0,18) + vòng tóe lan dần lệch pha — đất ướt thật, không
  // còn mưa rơi trên nền khô.
  const g = new THREE.Group(); g.add(pts);
  const R2 = rng(1234); const rings = []; const reflections = [];
  for (let i = 0; i < 14; i++) {
    // v85 (wet-reflection director): puddles all sat at y=0.195 even when
    // pz landed past the sidewalk edge (z>-1.1) over the road (y=0), so
    // several floated ~19cm in the air; and flat basic-blue ellipses had
    // no lamp reflection at all. Now zone-correct heights (10 sidewalk,
    // 4 road), glossy standard material so lamps/moon spec on the water,
    // and an additive reflection streak toward camera — warm near the
    // street lamps at x=±4.6, cool moonlight elsewhere — shimmering in
    // animateRain. Streaks are clamped inside their zone so they never
    // float over the curb step either.
    const onRoad = i >= 10;
    const px = (R2() - 0.5) * 13;
    const pz = onRoad ? -0.6 + R2() * 2.2 : -5.0 + R2() * 3.3;
    const py = onRoad ? 0.012 : 0.195;
    const pr = 0.45 + R2() * 0.7;
    const pud = new THREE.Mesh(new THREE.CircleGeometry(pr, 22),
      new THREE.MeshStandardMaterial({ color: 0x2c4258, roughness: 0.08, metalness: 0.1,
        transparent: true, opacity: 0.62, depthWrite: false }));
    pud.rotation.x = -Math.PI / 2; pud.scale.set(1.25, 0.42, 1);
    pud.position.set(px, py, pz); pud.renderOrder = 1; pud.name = 'wetPuddle';
    pud.userData.zone = onRoad ? 'road' : 'sidewalk'; g.add(pud);
    const lampDist = Math.min(Math.abs(px - 4.6), Math.abs(px + 4.6));
    const warmK = Math.max(0, 1 - lampDist / 3.2);
    let streakLen = pr * (1.1 + warmK * 1.3);
    if (!onRoad) streakLen = Math.min(streakLen, Math.max(0.25, (-1.18 - pz) * 1.6));
    const streak = new THREE.Mesh(new THREE.PlaneGeometry(pr * (0.30 + warmK * 0.22), streakLen),
      new THREE.MeshBasicMaterial({ color: warmK > 0.35 ? 0xffc98a : 0x9fc4e8, transparent: true,
        opacity: 0.14 + warmK * 0.17, depthWrite: false, blending: THREE.AdditiveBlending }));
    streak.rotation.x = -Math.PI / 2;
    streak.position.set(px + (px > 0 ? -1 : 1) * warmK * pr * 0.18, py + 0.004, pz + streakLen * 0.32);
    streak.renderOrder = 2; streak.name = 'wetReflection';
    streak.userData.baseOpacity = streak.material.opacity;
    streak.userData.phase = R2(); streak.userData.warmK = warmK;
    g.add(streak); reflections.push(streak);
    for (let j = 0; j < 2; j++) {
      const ring = new THREE.Mesh(new THREE.RingGeometry(0.085, 0.105, 20),
        new THREE.MeshBasicMaterial({ color: 0xcfe4f5, transparent: true, opacity: 0.4, depthWrite: false, side: THREE.DoubleSide }));
      ring.rotation.x = -Math.PI / 2;
      ring.position.set(px + (R2() - 0.5) * pr, py + 0.006, pz + (R2() - 0.5) * pr * 0.4);
      ring.renderOrder = 3; ring.userData.phase = R2(); ring.userData.rate = 1.05 + R2() * 0.7;
      g.add(ring); rings.push(ring);
    }
  }
  g.userData.rainLines = pts; g.userData.splashRings = rings; g.userData.reflections = reflections;
  return g;
}
export function animateRain(rainObj, lt) {
  const pts = rainObj.userData.rainLines || rainObj; // tương thích bản cũ
  const a = pts.geometry.attributes.position, h = pts.userData.rainH;
  const base = pts.userData.rainBase, w = pts.userData.rainW || 26;
  const gust = windGust(lt);
  const vx = -(0.55 + 1.15 * gust); // sideways wind speed, surges with gust
  if (base) for (let i = 0; i < base.length / 4; i++) {
    const bx = base[i * 4], by = base[i * 4 + 1], z = base[i * 4 + 2], speed = base[i * 4 + 3];
    const fallen = ((h - by) + lt * speed) % h;
    const y = h - fallen;
    // drift sideways over the fall, wrapped so drops stay in the volume;
    // mean drift uses the mean wind, streak tilt uses the instant gust.
    let x = bx - fallen * 0.16;
    x = ((x + w / 2) % w + w) % w - w / 2;
    const len = 0.50 + speed * 0.022; // faster drops streak longer
    const tilt = len * vx / speed;    // streak along velocity vector
    a.setXYZ(i * 2, x, y, z);
    a.setXYZ(i * 2 + 1, x + tilt, y - len, z);
  }
  a.needsUpdate = true;
  for (const ring of rainObj.userData.splashRings || []) {
    const k = (lt * (ring.userData.rate || 1.35) + ring.userData.phase) % 1;
    const e = 1 - (1 - k) * (1 - k); // ease-out expansion, was linear
    const s = 0.55 + e * 1.9;
    ring.scale.set(s, s * 0.45, 1);
    ring.material.opacity = 0.45 * (1 - k) * (1 - k);
  }
  // v85: reflection streaks shimmer as rain breaks the surface — faster
  // and stronger in gusts, deterministic in lt like the drops/rings.
  for (const st of rainObj.userData.reflections || []) {
    const ph = st.userData.phase || 0;
    st.material.opacity = st.userData.baseOpacity *
      (0.72 + 0.28 * Math.sin(lt * (6.0 + gust * 5.0) + ph * 17.0)) * (0.85 + 0.30 * gust);
    st.scale.x = 1 + 0.10 * Math.sin(lt * 5.3 + ph * 23.0) * (0.5 + gust);
  }
}
// fog weather: thicken scene fog + grey sky (call after env build)
export function applyFog(scene, { color = 0xb8c4cc, near = 6, far = 24 } = {}) {
  scene.background = new THREE.Color(color);
  scene.fog = new THREE.Fog(color, near, far);
}

// market (chợ): stalls with striped awnings, crates, hanging sign
export function envMarket(scene, { sign = 'CHỢ MƯỜI BA' } = {}) {
  baseLights(scene, { hemi: 1.45, moon: 2.1, bg: 0x8ec8ee, fogColor: 0xbcdcf2, fogNear: 22, fogFar: 58, keyColor: 0xfff1d6, keyPos: [9, 14, 6], rimColor: 0xbfe0ff, rim: 0.5 }); // v62
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(64, 32), mat(0x9a8a74, 0.95));
  ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; scene.add(ground);
  const walk = box(64, 0.18, 5.2, 0xb8a888); walk.material = texMat(texStone()); walk.position.set(0, 0.09, -3.2); scene.add(walk);
  const awnColors = [0xe85e6e, 0x2fa39a, 0xf2b41f, 0x2f7fe0];
  [-5.6, -1.9, 1.9, 5.6].forEach((x, i) => {
    const stall = new THREE.Group();
    const counter = box(3.0, 1.05, 1.3, 0x8a6a4a, 0.8); counter.position.y = 0.55; stall.add(counter);
    for (const s of [-1, 1]) { const post = box(0.1, 2.9, 0.1, 0x6b4a33); post.position.set(1.45 * s, 1.45, -0.55); stall.add(post); }
    const awn = box(3.5, 0.1, 2.1, awnColors[i], 0.85); awn.position.set(0, 2.95, 0.1); awn.rotation.x = 0.28; stall.add(awn);
    for (let j = 0; j < 5; j++) {
      const crate = rbox(0.5, 0.34, 0.5, [0xe85e3a, 0x6ec86e, 0xf2d23e, 0xe83e6e, 0x9a6ee8][j], 0.05);
      crate.position.set(-1.15 + j * 0.58, 1.25, 0.25); stall.add(crate);
    }
    stall.position.set(x, 0.18, -5.6);
    scene.add(stall);
  });
  // v90 bảng chợ gắn vật lý lên xà cổng (player dựng cổng tâm x=-1,5,
  // xà y=3,85 z=-4,35, mặt trước z=-4,17, đỉnh xà y=4,02): trước đây bảng
  // bay ở (-2,3; 4,85; -6,4) sau quầy, không cột/khung đỡ, lệch tâm cổng.
  // Nay tấm lưng chồng lên xà, hai nẹp dọc bắt vào mặt xà, chữ ở mặt trước.
  const signGroup = new THREE.Group(); signGroup.name = 'marketSign';
  // (bản đầu 3,1×0,6 trên xà bị cắt mép trên; thu 2,2×0,44 trên xà vẫn bị
  // pill HUD che giữa ở raster s01/s16 — ốp bảng vào mặt trước xà y=3,85,
  // dưới pill, trên đầu nhân vật; tấm lưng chồng mặt xà z=-4,17)
  const signBack = box(2.34, 0.58, 0.08, 0x7a1622, 0.6);
  signBack.position.set(-1.5, 3.85, -4.17); signGroup.add(signBack);
  for (const bx of [-2.58, -0.42]) { const bolt = box(0.07, 0.07, 0.05, 0xf2b41f, 0.5);
    bolt.position.set(bx, 3.85, -4.10); signGroup.add(bolt); }
  const signMesh = textPlane(sign, 2.2, 0.44, { bg: '#c82c3c', fg: '#ffffff', size: 100 });
  signMesh.position.set(-1.5, 3.85, -4.12); signGroup.add(signMesh);
  scene.add(signGroup);
  scene.userData.marketSign = signGroup;
  scene.add(lamp(-4.6, -2.0, false)); scene.add(lamp(4.6, -2.0, false));
}

// forest (rừng): blocky trees, path, bushes, fireflies at dusk
export function envForest(scene, { dusk = false } = {}) {
  baseLights(scene, dusk
    ? { hemi: 1.1, moon: 1.5, bg: 0x3a4a7a, fogColor: 0x4a5a8a, fogNear: 10, fogFar: 38 }
    : { hemi: 1.55, moon: 2.0, bg: 0x8ec8ee, fogColor: 0xa8d4b8, fogNear: 18, fogFar: 52 });
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(64, 36), mat(dusk ? 0x2e5a3c : 0x4a8a52, 0.95));
  ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; scene.add(ground);
  const path = box(2.2, 0.06, 30, 0xc9b088); path.material = mat(0xb8a888,0.95); path.position.set(0, 0.03, -4); scene.add(path);
  const R = rng(7);
  for (let i = 0; i < 22; i++) {
    const side = i % 2 ? 1 : -1;
    const x = side * (3.2 + R() * 9), z = 2 - R() * 16, s = 0.8 + R() * 0.9;
    const tree = new THREE.Group();
    const trunk = new THREE.Mesh(new THREE.CylinderGeometry(0.22 * s, 0.3 * s, 1.9 * s, 8), mat(0x6b4a33, 0.9));
    trunk.position.y = 0.95 * s; trunk.castShadow = true; tree.add(trunk);
    const greens = [0x2e7a44, 0x3a9a52, 0x256b3a];
    for (let j = 0; j < 3; j++) {
      const blob = rbox((1.9 - j * 0.42) * s, 1.15 * s, (1.9 - j * 0.42) * s, greens[(i + j) % 3], 0.3 * s, 0.9);
      blob.position.y = (2.1 + j * 0.85) * s; tree.add(blob);
    }
    tree.position.set(x, 0, z);
    scene.add(tree);
  }
  for (let i = 0; i < 10; i++) {
    const bush = rbox(0.9, 0.6, 0.9, 0x3a9a52, 0.25, 0.9);
    bush.position.set((i % 2 ? 1 : -1) * (2.4 + R() * 3), 0.3, 1 - R() * 12);
    scene.add(bush);
  }
  if (dusk) {
    const n = 90, pos = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) { pos[i * 3] = (R() - 0.5) * 20; pos[i * 3 + 1] = 0.5 + R() * 3.5; pos[i * 3 + 2] = 2 - R() * 14; }
    const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    scene.add(new THREE.Points(geo, new THREE.PointsMaterial({ color: 0xffe98a, size: 0.09 })));
  }
}

// clock tower (tháp đồng hồ): tower with dynamic clock face (dyn sign), plaza
export function envClockTower(scene, { time = '12:00', sunset = false, compact = false } = {}) {
  baseLights(scene, sunset
    ? { hemi: 1.35, moon: 1.8, bg: 0xf29a5e, fogColor: 0xf2b088, fogNear: 18, fogFar: 54 }
    : { hemi: 1.6, moon: 2.05, bg: 0x7ec3ee, fogColor: 0xaed8f2, fogNear: 22, fogFar: 60 });
  const ground = new THREE.Mesh(new THREE.PlaneGeometry(64, 32), mat(0x8a90a4, 0.95));
  ground.rotation.x = -Math.PI / 2; ground.receiveShadow = true; scene.add(ground);
  const plaza = box(20, 0.18, 7, 0xa8aebc); plaza.material = texMat(texChecker('#c8ccd4', '#8a90a4')); plaza.position.set(0, 0.09, -3.4); scene.add(plaza);
  const tower = new THREE.Group();
  const shaft = box(3.4, 11, 3.4, 0xd9c9a8, 0.85); shaft.position.y = 5.5; tower.add(shaft);
  const trim = box(3.9, 0.5, 3.9, 0xb89a6e, 0.85); trim.position.y = 8.6; tower.add(trim);
  const belfry = box(3.0, 2.6, 3.0, 0xe8dcc0, 0.85); belfry.position.y = 10.1; tower.add(belfry);
  const roof = new THREE.Mesh(new THREE.ConeGeometry(2.9, 2.6, 4), mat(0x4a6e8e, 0.85));
  roof.position.y = 12.7; roof.rotation.y = Math.PI / 4; roof.castShadow = true; tower.add(roof);
  const face = dynTextPlane(time, 2.3, 2.3, { bg: '#fff8e8', fg: '#2c2c3c', size: 150 });
  face.position.set(0, 10.1, 1.74); tower.add(face);
  const door = box(1.2, 2.3, 0.12, 0x6b3d2a, 0.8); door.position.set(0, 1.15, 1.73); tower.add(door);
  for (const y of [3.4, 5.6]) {
    const win = new THREE.Mesh(new THREE.BoxGeometry(0.8, 1.2, 0.08),
      new THREE.MeshStandardMaterial({ color: 0xffc45e, emissive: 0xffa63e, emissiveIntensity: 1.2 }));
    win.position.set(0, y, 1.73); tower.add(win);
  }
  if (compact) { tower.scale.setScalar(0.38); tower.position.set(-3.0, 0.18, -7.2); } else tower.position.set(0, 0.18, -9.5);
  scene.add(tower);
  scene.userData.dynSign = face;
  scene.add(house(-7.2, 5.0, 4.4, 0x8d7fae, 0x5e5082, [[-1.4, 3.0, true], [1.4, 1.5, false]]));
  scene.add(house(7.2, 5.0, 4.6, 0x7083b0, 0x4a5c84, [[1.4, 3.0, false], [-1.4, 1.5, true]]));
  scene.add(lamp(-4.4, -2.2, sunset)); scene.add(lamp(4.4, -2.2, sunset));
}

// ---- visual event/prop layer (Ken QC 2026-12-13): show the thing that changes ----
// spec.event={kind,label,before,after,effect,x,z,scale}; player animates t 0->1,
// dyn sign flips before->after at t>=0.45 so before/after state is readable on screen.
export function eventProp(ev = {}) {
  const g = new THREE.Group();
  const kind = ev.kind || 'sign';
  const C = { red:0xe83e4a, gold:0xf2b41f, blue:0x2f7fe0, pink:0xe85e9e, teal:0x2fa39a,
              cream:0xfff4dc, wood:0x8a6a4a, dark:0x24243a, green:0x3a9a52, white:0xffffff };
  const body = new THREE.Group(); g.add(body);
  const add = (m,x=0,y=0,z=0)=>{m.position.set(x,y,z);body.add(m);return m;};
  const sph=(r,c,x,y,z,sy=1)=>{const m=new THREE.Mesh(new THREE.SphereGeometry(r,20,16),mat(c,0.65));m.castShadow=true;m.scale.y=sy;return add(m,x,y,z);};
  const cyl=(r1,r2,h,c,x,y,z)=>{const m=new THREE.Mesh(new THREE.CylinderGeometry(r1,r2,h,20),mat(c,0.65));m.castShadow=true;return add(m,x,y,z);};
  let lid=null, hand=null, extra=null, steam=null, bellRings=null;
  switch(kind){
    case 'shadow': { // two flat shadow blobs that slide together/apart
      const a=sph(0.62,C.dark,-0.55,0.06,0,0.12); a.scale.x=1.5;
      const b=sph(0.62,0x3a2c5e,0.55,0.06,0.15,0.12); b.scale.x=1.5; extra=b; break; }
    case 'hair': { sph(0.55,0xf2c9a0,0,0.75,0); for(let i=-2;i<=2;i++){const s=cyl(0.02,0.11,0.95,C.blue,i*0.2,1.55,0);s.rotation.z=-i*0.16;} break; }
    case 'footstep': case 'music': {
      for(const [x,z,c] of [[-0.45,0.25,C.blue],[0.1,-0.05,C.pink],[0.6,-0.4,C.gold]]){
        const f=sph(0.3,c,x,0.1,z,0.35); f.scale.x=0.75; f.scale.z=1.5;
        cyl(0.035,0.035,0.75,c,x+0.22,0.75,z); sph(0.16,c,x+0.08,1.12,z,0.8); } break; }
    case 'food': case 'bowl': {
      cyl(0.72,0.42,0.42,C.white,0,0.45,0); sph(0.58,ev.color||C.red,0,0.68,0,0.42);
      const st=cyl(0.035,0.035,0.9,C.wood,0.3,1.0,0); st.rotation.z=0.6;
      // v27 hơi nóng bốc lên thay quả cầu vàng bay (đọc thành lòng đỏ lơ
      // lửng cạnh mặt mẹ s02): 3 vệt hơi trắng mờ cuộn lên lệch pha.
      steam=[];
      for(let i=0;i<3;i++){ const w=new THREE.Mesh(new THREE.SphereGeometry(0.17,12,10),
        new THREE.MeshBasicMaterial({color:0xffffff,transparent:true,opacity:0.55,depthWrite:false}));
        w.scale.set(0.75,1.5,0.75); w.position.set(-0.22+i*0.22,1.0,0); body.add(w);
        steam.push({w,phase:i/3,x0:-0.22+i*0.22}); }
      break; }
    case 'balloon': case 'float': {
      extra=sph(0.62,ev.color||C.pink,0,1.35,0,1.15); cyl(0.015,0.015,0.9,C.dark,0,0.45,0); break; }
    case 'letter': case 'book': case 'ticket': case 'photo': {
      add(rbox(1.25,0.85,0.08,C.cream,0.03),0,0.75,0);
      add(box(1.25,0.1,0.1,C.red),0,1.12,0.02); add(box(0.85,0.08,0.1,C.blue),0,0.82,0.03);
      add(box(0.65,0.08,0.1,0x8a8fa8),0,0.6,0.03); lid=add(box(1.25,0.42,0.05,0xf2dfba),0,1.05,0.06); break; }
    case 'bell': { // chuông nhỏ đeo cổ em bé (101 s11/s12/s18): chuông vàng nhỏ, không phải đồng hồ
      const dome=new THREE.Mesh(new THREE.SphereGeometry(0.42,20,14,0,Math.PI*2,0,Math.PI*0.62),mat(C.gold,0.35));
      dome.position.set(0,1.02,0); dome.castShadow=true; body.add(dome);
      cyl(0.44,0.52,0.16,C.gold,0,0.78,0);
      sph(0.13,C.red,0,0.6,0.1);
      cyl(0.05,0.05,0.3,C.red,0,1.55,0); sph(0.1,C.gold,0,1.74,0);
      // v29 vòng sóng âm chuông: 2 vòng vàng lan + mờ dần đúng beat reo
      // (signAt), lệch pha — tiếng chuông phải THẤY được khi tắt tiếng.
      bellRings=[];
      for(let i=0;i<3;i++){ const ring=new THREE.Mesh(new THREE.TorusGeometry(0.72,0.065,8,40),
        new THREE.MeshBasicMaterial({color:0xffd23e,transparent:true,opacity:0,depthWrite:false}));
        ring.position.set(0,0.95,0.16); body.add(ring); bellRings.push({ring,phase:i*0.33}); }
      break; }
    case 'clock': {
      cyl(0.68,0.68,0.16,C.cream,0,0.95,0).rotation.x=Math.PI/2;
      const rim=new THREE.Mesh(new THREE.TorusGeometry(0.68,0.09,12,36),mat(C.gold,0.4)); rim.position.set(0,0.95,0.06); body.add(rim);
      hand=add(box(0.07,0.55,0.05,C.dark),0,1.18,0.12); hand.geometry.translate(0,0,0);
      add(box(0.07,0.4,0.05,C.red),0.16,0.95,0.12).rotation.z=-1.2; break; }
    case 'door': case 'mirror': {
      add(box(1.15,2.0,0.12,kind==='mirror'?0xaecdd8:C.wood),0,1.05,0);
      add(box(1.35,2.2,0.08,C.cream),0,1.1,-0.06);
      lid=add(box(1.02,1.88,0.06,kind==='mirror'?0xd8f2fa:0x6b3d2a),0,1.05,0.09);
      sph(0.09,C.gold,0.38,1.05,0.18); break; }
    case 'box': case 'gift': {
      add(rbox(1.05,0.8,0.85,ev.color||C.teal,0.05),0,0.45,0);
      add(box(0.18,0.84,0.88,ev.lidColor||C.gold),0,0.45,0);
      lid=add(rbox(1.15,0.2,0.95,ev.lidColor||C.red,0.04),0,0.95,0); break; }
    case 'chair': {
      add(box(0.95,0.12,0.9,C.blue),0,0.62,0); add(box(0.95,1.05,0.12,C.blue),0,1.2,-0.42);
      for(const [x,z] of [[-0.4,-0.35],[0.4,-0.35],[-0.4,0.35],[0.4,0.35]]) add(box(0.1,0.62,0.1,C.dark),x,0.31,z); break; }
    case 'bus': {
      add(rbox(2.2,1.05,0.95,C.gold,0.14),0,0.85,0); add(box(2.22,0.3,0.97,C.blue),0,0.55,0);
      for(let i=0;i<3;i++) add(box(0.5,0.42,0.05,C.dark),-0.7+i*0.7,1.05,0.5);
      for(const x of [-0.75,0.75]){const w=cyl(0.27,0.27,0.16,C.dark,x,0.28,0.45);w.rotation.x=Math.PI/2;} break; }
    case 'stall': {
      add(box(1.9,0.75,0.95,C.wood),0,0.45,0);
      const awn=add(box(2.2,0.09,1.25,C.red),0,1.75,0); awn.rotation.x=0.25;
      for(const s of[-1,1]) add(box(0.09,1.8,0.09,C.wood),0.95*s,0.9,-0.4);
      for(let i=0;i<4;i++) add(rbox(0.36,0.3,0.36,[C.red,C.green,C.gold,C.pink][i],0.04),-0.66+i*0.44,0.98,0.15); break; }
    case 'key': {
      const ring=new THREE.Mesh(new THREE.TorusGeometry(0.42,0.09,12,32),mat(C.gold,0.35)); ring.position.set(-0.45,0.95,0); body.add(ring);
      const sh=cyl(0.07,0.07,1.15,C.gold,0.35,0.95,0); sh.rotation.z=Math.PI/2;
      add(box(0.12,0.38,0.1,C.gold),0.78,0.75,0); add(box(0.12,0.28,0.1,C.gold),0.55,0.8,0); break; }
    case 'umbrella': {
      const can=new THREE.Mesh(new THREE.ConeGeometry(1.05,0.55,24,1,true),mat(ev.color||C.red,0.7));
      can.position.y=1.65; can.castShadow=true; body.add(can); extra=can;
      cyl(0.035,0.035,1.5,C.dark,0,0.85,0); break; }
    case 'tree': {
      cyl(0.16,0.24,1.1,C.wood,0,0.55,0); sph(0.75,C.green,0,1.55,0); sph(0.5,0x2e7a44,0.45,1.25,0.15); break; }
    case 'thread': {
      const pts=[]; for(let i=0;i<=40;i++){const a=i/40*Math.PI*4;pts.push(new THREE.Vector3(-0.9+i/40*1.8,0.9+Math.sin(a)*0.32,Math.cos(a)*0.18));}
      const tube=new THREE.Mesh(new THREE.TubeGeometry(new THREE.CatmullRomCurve3(pts),64,0.045,8),mat(C.red,0.6));
      tube.castShadow=true; body.add(tube); sph(0.16,C.red,-0.95,0.9,0); sph(0.16,C.pink,0.95,0.9,0); break; }
    case 'rain': case 'cloud': {
      sph(0.62,C.white,-0.35,1.55,0,0.7); sph(0.78,0xdfe8f2,0.3,1.65,0,0.7);
      extra=new THREE.Group(); body.add(extra);
      for(let i=0;i<9;i++){const d=cyl(0.025,0.025,0.42,C.blue,-0.7+i*0.18,0.85,(i%3-1)*0.15);extra.remove(d);body.remove(d);extra.add(d);} break; }
    case 'phone': { const p=phoneProp(); p.scale.setScalar(2.1); p.position.y=0.95; body.add(p); extra=p; break; }
    case 'cup': { cyl(0.42,0.32,0.75,C.teal,0,0.55,0); const h=new THREE.Mesh(new THREE.TorusGeometry(0.3,0.06,10,24),mat(C.teal,0.6)); h.position.set(0.48,0.6,0); body.add(h); break; }
    case 'jacket': { // áo khoác che mưa (101 s17) v28: vải PHỦ như áo choàng —
      // tấm lưng sau em bé + vai dốc + hai vạt trước hẹp xòe dần xuống + tay
      // áo rủ dọc hai bên. Bản cũ hai tấm sọc đứng + tay áo chéo đọc thành
      // khung ghế xanh dựng trên đầu em bé (QC v27).
      const back=add(rbox(1.05,1.35,0.10,C.blue,0.06),0,0.92,-0.30); back.rotation.x=0.10;
      for(let i=0;i<2;i++) add(box(1.06,0.11,0.11,C.white),0,0.48+i*0.30,-0.28);
      const shL=add(rbox(0.62,0.16,0.55,C.blue,0.06),-0.30,1.58,-0.08); shL.rotation.z=0.28;
      const shR=add(rbox(0.62,0.16,0.55,C.blue,0.06),0.30,1.58,-0.08); shR.rotation.z=-0.28;
      for(const sx of [-1,1]){ const flap=add(rbox(0.44,1.10,0.09,C.blue,0.05),0.36*sx,0.95,0.24);
        flap.rotation.z=-0.16*sx; flap.rotation.y=0.22*sx; // v33 vạt trước rộng, ôm quanh thân em bé
        add(box(0.45,0.12,0.10,C.white),0.44*sx,0.52,0.25);
        const sleeve=add(rbox(0.24,0.85,0.24,C.blue,0.07),0.66*sx,1.02,-0.10);
        sleeve.rotation.z=-0.10*sx; // tay áo rủ dọc, không chéo như chân ghế
        add(box(0.26,0.14,0.26,C.white),0.70*sx,0.62,-0.10); }
      add(box(0.5,0.14,0.17,C.dark),0,1.62,-0.02);
      // mũ trùm đầu che mưa: nóc cong + hai vạt bên ôm quanh đầu em bé
      const hood=add(rbox(0.88,0.2,0.78,C.blue,0.07),0,1.82,0.04); hood.rotation.x=0.16; // v33 mũ vươn trước che mưa
      add(box(0.89,0.09,0.79,C.white),0,1.70,0.04);
      const hl=add(rbox(0.18,0.62,0.62,C.blue,0.05),-0.42,1.44,0.02); hl.rotation.z=0.12;
      const hr=add(rbox(0.18,0.62,0.62,C.blue,0.05),0.42,1.44,0.02); hr.rotation.z=-0.12; break; }
    case 'blanket': { // chăn đắp (101 s08): đọc ev.color, mỏng, phủ đùi, rủ phía trước
      const bc=ev.color||C.teal, bl=ev.color?0xf2c4d0:0x57c4b8, bd=ev.color?0xc97f96:0x2a8a80;
      add(rbox(1.7,0.05,1.1,bc,0.02),0,0.52,0);
      add(rbox(1.7,0.04,0.36,bl,0.02),0,0.56,0.32);
      add(box(1.72,0.04,0.12,C.cream),0,0.53,-0.46);
      for(const fx of [-0.55,0,0.55]) add(box(0.07,0.03,1.05,bl),fx,0.56,0);
      // v36 vạt trước 3 đoạn rủ lệch độ dài/góc (vải nặng, không tấm phẳng)
      for(const [fx,fh,fr] of [[-0.57,0.66,0.06],[0,0.80,0],[0.57,0.70,-0.06]]){
        const flap=add(rbox(0.56,fh,0.07,bc,0.02),fx,0.52-fh/2,0.53); flap.rotation.x=fr; flap.rotation.z=fr*0.6;
        add(box(0.09,fh-0.06,0.03,bl),fx,0.52-fh/2,0.58);
        add(box(0.58,0.09,0.08,C.cream),fx,0.52-fh,0.53); }
      for(const sx of [-1,1]){ const side=add(rbox(0.07,0.55,0.95,bc,0.02),0.85*sx,0.25,0.05);
        side.rotation.z=0.08*sx; } // vạt bên rủ hai hông đùi
      const roll=cyl(0.09,0.09,1.7,bl,0,0.57,-0.42); roll.rotation.z=Math.PI/2; // cuộn mép trên chỗ tay ép
      break; } // v36 chăn có trọng lượng/rủ
    case 'wallet': { // ví nhặt được (101 s05)
      add(rbox(1.05,0.72,0.18,0x7a4a2e,0.06),0,0.75,0);
      add(box(1.06,0.12,0.19,C.gold),0,0.95,0.01);
      sph(0.13,C.gold,0.32,0.72,0.12); break; }
    case 'basket': { // giỏ đồ siêu thị (101 s07)
      cyl(0.62,0.45,0.65,C.teal,0,0.55,0);
      const hd=new THREE.Mesh(new THREE.TorusGeometry(0.5,0.045,10,28,Math.PI),mat(C.dark,0.6));
      hd.position.set(0,0.88,0); body.add(hd);
      sph(0.2,C.red,-0.25,0.95,0); sph(0.2,C.gold,0.22,0.98,0.1); sph(0.18,C.green,0,1.05,-0.12); break; }
    case 'bike': { // xe giao hàng sửa giữa phố (101 s10)
      for(const x of[-0.72,0.72]){const w=new THREE.Mesh(new THREE.TorusGeometry(0.42,0.07,10,28),mat(C.dark,0.7));
        w.position.set(x,0.45,0); body.add(w);}
      const fr=cyl(0.045,0.045,1.35,C.red,0,0.78,0); fr.rotation.z=Math.PI/2.25;
      const st=cyl(0.04,0.04,0.7,C.dark,0.62,1.0,0); st.rotation.z=0.35;
      add(box(0.55,0.09,0.09,C.dark),0.78,1.32,0);
      add(rbox(0.62,0.5,0.5,C.gold,0.05),-0.72,1.15,0); break; }
    case 'nameplate': case 'sign': default: {
      add(box(0.12,1.15,0.12,C.wood),0,0.58,-0.05);
      add(rbox(1.55,0.85,0.09,ev.color||C.gold,0.05),0,1.35,0); break; }
  }
  // readable state sign above prop: label + before -> after
  // v99: sign world width = 1.85 * ev.scale * signScale (0.69-1.48u), so
  // the canvas is sized for that, not for the unscaled 1.85u plane.
  const signPlane = dynTextPlane(ev.before || ev.label || '', 1.85, 0.66, { bg:'#14141c', fg:'#ffd23e', size:104,
    texScale: (ev.scale || 1) * (ev.signScale || 1) });
  // v25 (101): sign thành bảng LED vật thể trong thế giới — khung viền cứng,
  // gờ vàng trên/dưới, hàng đèn trạng thái; cảnh chợ/phố thêm 2 cột đỡ xuống
  // đất (ev.signPost = độ dài cột đơn vị local) để hết cảm giác chữ bay lẫn
  // biển giá. Cảnh trong nhà giữ khung treo tường, không cột.
  const sign = new THREE.Group();
  const frame = rbox(2.04, 0.85, 0.10, 0x2a2a3a, 0.04); frame.position.z = -0.07; sign.add(frame);
  for (const sy of [-1, 1]) { const trim = box(2.04, 0.07, 0.05, C.gold); trim.position.set(0, 0.46 * sy, -0.02); sign.add(trim); }
  const leds = [];
  for (let i = 0; i < 5; i++) { const led = new THREE.Mesh(new THREE.SphereGeometry(0.045, 10, 8),
    new THREE.MeshStandardMaterial({ color: 0xffd23e, emissive: 0xffa63e, emissiveIntensity: 0.5 }));
    led.position.set(-0.72 + i * 0.36, -0.46, 0.0); sign.add(led); leds.push(led); } // v73: state cue, animated below
  if (ev.signPost) for (const sx of [-0.82, 0.82]) {
    const post = box(0.10, ev.signPost, 0.10, 0x4a4f5e); post.position.set(sx, -ev.signPost / 2 - 0.3, -0.16); sign.add(post);
    const foot = box(0.34, 0.08, 0.34, 0x3a3f4e); foot.position.set(sx, -ev.signPost - 0.3, -0.16); sign.add(foot);
  }
  sign.add(signPlane);
  sign.userData.setText = signPlane.userData.setText;
  // v7: sign trên đầu nhân vật, hết bị che. v8 (101): sign tách khỏi prop —
  // prop gắn vào tay/người nhân vật (ev.x/y/scale) còn sign giữ chỗ đọc được
  // qua ev.signX/signDy (đơn vị local) + ev.signScale (chuẩn hoá cỡ chữ).
  sign.position.set(ev.signX || 0, 3.45 + (ev.signDy || 0), 0.12);
  if (ev.signScale) sign.scale.setScalar(ev.signScale);
  g.add(sign);
  const label = textPlane(ev.label || '', 1.9, 0.42, { bg:'#c82c3c', fg:'#ffffff', size:96,
    texScale: ev.scale || 1 }); // v99 label rides the event group scale
  label.position.set(0, 2.08, 0.12); if (ev.label) g.add(label);
  const baseY = 0;
  g.userData.sign = sign;
  g.userData.animateEvent = (t, lt) => {
    const k = Math.max(0, Math.min(1, (t - 0.35) / 0.4));       // change happens mid-scene
    const e = k * k * (3 - 2 * k);
    const signText = ev.after2 && t >= (ev.signAt2 ?? 0.8) ? ev.after2 : t >= (ev.signAt ?? 0.45) ? (ev.after || ev.before || ev.label || '') : (ev.before || ev.label || '');
    sign.userData.setText(signText); // v31 trạng thái 3 (85->99->THIẾU 1)
    // v73 LED-board cue: text used to swap instantly while all 5 LEDs burned
    // at a constant 1.2, so the flip beat was easy to miss and the LEDs
    // competed with the text. Now idle LEDs sit dim with a staggered
    // stagger, and for ~0.07 of the scene after each flip they chase
    // left-to-right at full brightness (red for a loss state, gold else)
    // while the board does one small scale pop, then everything rests.
    const flips = [ev.signAt ?? 0.45, ...(ev.after2 ? [ev.signAt2 ?? 0.8] : [])];
    const sinceFlip = Math.min(...flips.map(f => t - f).filter(d => d >= 0), 9);
    const cueK = sinceFlip < 0.07 ? sinceFlip / 0.07 : -1;
    const loss = /THIẾU|MẤT|VỀ 0|KHÔNG AI|GÓC KHUẤT/.test(signText);
    leds.forEach((led, i) => {
      if (cueK >= 0) {
        const chase = Math.max(0, 1 - Math.abs(cueK * 6 - i) / 1.6);
        led.material.emissiveIntensity = 0.5 + chase * 2.6 * (1 - cueK * 0.5);
        led.material.emissive.setHex(loss ? 0xff3b30 : 0xffa63e);
        led.material.color.setHex(loss ? 0xff6b5e : 0xffd23e);
      } else {
        led.material.emissiveIntensity = 0.42 + 0.16 * Math.sin(lt * 1.8 - i * 1.15);
        led.material.emissive.setHex(loss ? 0xd92c20 : 0xffa63e);
        led.material.color.setHex(loss ? 0xe85a4e : 0xffd23e);
      }
    });
    const baseScale = ev.signScale || 1;
    sign.scale.setScalar(baseScale * (cueK >= 0 ? 1 + 0.055 * Math.sin(cueK * Math.PI) : 1));
    body.position.set(0, baseY, 0); body.rotation.set(0, 0, 0);
    body.scale.setScalar(1);
    switch (ev.effect || 'glow') {
      case 'open': if (lid) { lid.rotation.x = -1.9 * e; lid.position.y += e * 0.25; } body.position.y = Math.sin(e * Math.PI) * 0.12; break;
      case 'move': body.position.x = -0.85 + 1.7 * e; break;
      case 'swap': body.position.x = Math.sin(e * Math.PI) * 0.9; body.rotation.y = e * Math.PI * 2; break;
      case 'grow': body.scale.setScalar(0.72 + 0.55 * e); break;
      case 'shrink': body.scale.setScalar(1.22 - 0.5 * e); break;
      case 'float': body.position.y = e * 0.95; break;
      case 'fall': body.position.y = (1 - e) * 0.95; break;
      case 'spin': body.rotation.y = e * Math.PI * 4; break;
      case 'shake': { const env = Math.sin(k * Math.PI); body.position.x = Math.sin(k * 22) * 0.03 * env; body.rotation.z = Math.sin(k * 18) * 0.025 * env; break; }
      case 'vanish': body.scale.setScalar(Math.max(0.02, 1 - e)); break;
      case 'appear': body.scale.setScalar(Math.max(0.02, e)); body.position.y = Math.sin(e * Math.PI) * 0.3; break;
      case 'rain': if (extra) extra.position.y = -((lt * 1.4) % 0.75); body.position.y = Math.sin(lt * 1.6) * 0.05; break;
      case 'count': if (hand) hand.rotation.z = -e * Math.PI * 4; break;
      default: body.position.y = e * 0.14; body.scale.setScalar(1 + e * 0.13); // glow, then still
    }
    if (extra && kind === 'shadow') extra.position.x = 0.55 - e * 0.95;
    if (steam) for (const { w, phase, x0 } of steam) { // hơi cuộn lên, loang + mờ dần
      const k = (lt * 0.32 + phase) % 1;
      w.position.set(x0 + Math.sin((lt + phase * 6) * 2.2) * 0.07, 0.95 + k * 0.6, 0);
      const ss = 0.8 + k * 0.9; w.scale.set(0.75 * ss, 1.5 * ss, 0.75 * ss);
      w.material.opacity = 0.58 * (1 - k); // v28 đậm hơn: hơi cháo v27 mờ trên nền đào
    }
    if (kind === 'jacket') body.rotation.z += -0.035 + Math.sin(lt * 2.1) * 0.025; // v27 áo đung đưa cùng gió mưa
    if (bellRings) { const bt=(t-((ev.signAt??0.45)-0.14))/0.62; // reo quanh beat sign lật
      for(const {ring,phase} of bellRings){ const k=bt-phase;
        if(k>=0&&k<=1){ const sc=0.6+k*1.9; ring.scale.set(sc,sc,1);
          ring.material.opacity=Math.min(1,1.15*(1-k)); } else ring.material.opacity=0; } }
  };
  return g;
}

// ---- DETAIL / INTERACTION LAYER v2 (Ken 2026-12-13) ----
// Literal action: every verb is SEEN (hands pull cloth, cloth covers mirror,
// reflection actor does the opposite, dress sways, lake ripples, arrows flip).
// Emotion-body congruence lives in character.js poseCharacter.
const D_C = { red:0xe83e4a, gold:0xf2b41f, blue:0x2f7fe0, pink:0xe85e9e, teal:0x2fa39a,
  cream:0xfff4dc, wood:0x8a6a4a, dark:0x24243a, green:0x3a9a52, white:0xffffff, purple:0x7a4a9e };
const seg01=(t,a,b)=>Math.max(0,Math.min(1,(t-a)/(b-a)));
const ease01=t=>t*t*(3-2*t);
function dSph(r,c,x,y,z,sy=1,parent){const m=new THREE.Mesh(new THREE.SphereGeometry(r,18,14),mat(c,0.65));
  m.castShadow=true;m.scale.y=sy;m.position.set(x,y,z);if(parent)parent.add(m);return m;}
function dCyl(r1,r2,h,c,x,y,z,parent){const m=new THREE.Mesh(new THREE.CylinderGeometry(r1,r2,h,18),mat(c,0.65));
  m.castShadow=true;m.position.set(x,y,z);if(parent)parent.add(m);return m;}
function glassTex(tint='#bfe6f2',warp=false){
  const c=document.createElement('canvas');c.width=256;c.height=384;const g=c.getContext('2d');
  const gr=g.createLinearGradient(0,0,256,384);gr.addColorStop(0,'#eaf8ff');gr.addColorStop(.45,tint);gr.addColorStop(1,'#7fb6cc');
  g.fillStyle=gr;g.fillRect(0,0,256,384);
  g.globalAlpha=.5;g.fillStyle='#ffffff';
  for(const [x,w] of [[30,26],[95,12],[180,34]]){g.save();g.translate(x,0);g.rotate(.32);g.fillRect(0,-60,w,520);g.restore();}
  if(warp){g.globalAlpha=.35;g.strokeStyle='#ffffff';g.lineWidth=5;
    for(let i=0;i<6;i++){g.beginPath();for(let y=0;y<=384;y+=16)g.lineTo(30+i*40+Math.sin(y/38+i)*16,y);g.stroke();}}
  g.globalAlpha=1;const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;return t;
}
function clothMesh(w,h,color=0xe85e9e){
  const geo=new THREE.PlaneGeometry(w,h,20,20);
  const cc=document.createElement('canvas');cc.width=cc.height=256;const cg=cc.getContext('2d');
  cg.fillStyle='#'+new THREE.Color(color).getHexString();cg.fillRect(0,0,256,256);
  cg.fillStyle='rgba(255,255,255,.16)';for(let i=0;i<6;i++)cg.fillRect(0,i*44,256,13);
  cg.fillStyle='rgba(0,0,0,.14)';for(let i=0;i<12;i++)cg.fillRect(i*22,0,9,256); // fold shading
  cg.fillStyle='rgba(0,0,0,.18)';for(let i=0;i<6;i++)cg.fillRect(i*44,0,7,256);
  cg.fillStyle='rgba(255,240,210,.5)';for(let i=0;i<24;i++){cg.beginPath();cg.arc(22+(i%6)*44,30+Math.floor(i/6)*62,4,0,7);cg.fill();}
  const ct=new THREE.CanvasTexture(cc);ct.colorSpace=THREE.SRGBColorSpace;ct.wrapS=ct.wrapT=THREE.RepeatWrapping;ct.repeat.set(1.6,1.6);
  const m=new THREE.Mesh(geo,new THREE.MeshStandardMaterial({map:ct,roughness:.92,side:THREE.DoubleSide}));
  m.castShadow=true;m.receiveShadow=true;m.frustumCulled=false;
  m.userData.wave=(lt,amp=0.07)=>{const pos=geo.attributes.position;
    for(let i=0;i<pos.count;i++){const x=pos.getX(i),y=pos.getY(i);
      pos.setZ(i,Math.sin(x*5.2+lt*3.1)*amp*(0.4+ (h/2-y)/h) + Math.sin(y*4.1-lt*2.3)*amp*0.6);}
    pos.needsUpdate=true;geo.computeVertexNormals();};
  // stitched hem + pattern dots via small spheres along bottom
  return m;
}
function sparkleField(n,color,size,area=[3.4,3.2,1.2],seed=5){
  const R=rng(seed),pos=new Float32Array(n*3),base=[];
  for(let i=0;i<n;i++){const x=(R()-.5)*area[0],y=R()*area[1],z=(R()-.5)*area[2];
    pos.set([x,y,z],i*3);base.push([x,y,z,R()*6.28]);}
  const geo=new THREE.BufferGeometry();geo.setAttribute('position',new THREE.BufferAttribute(pos,3));
  // v73: bare PointsMaterial renders hard squares at constant opacity --
  // compression bait. Soft radial sprite + slow field twinkle instead.
  const sc=document.createElement('canvas');sc.width=sc.height=32;
  const sg=sc.getContext('2d');const grad=sg.createRadialGradient(16,16,0,16,16,16);
  grad.addColorStop(0,'rgba(255,255,255,1)');grad.addColorStop(0.45,'rgba(255,255,255,.75)');grad.addColorStop(1,'rgba(255,255,255,0)');
  sg.fillStyle=grad;sg.fillRect(0,0,32,32);
  const pts=new THREE.Points(geo,new THREE.PointsMaterial({color,size,map:new THREE.CanvasTexture(sc),transparent:true,opacity:.9,depthWrite:false,sizeAttenuation:true}));
  pts.userData.anim=(lt)=>{pts.material.opacity=.72+.2*Math.sin(lt*2.1+seed);const a=geo.attributes.position;
    for(let i=0;i<n;i++){const b=base[i];a.setXYZ(i,b[0]+Math.sin(lt*1.7+b[3])*.14,b[1]+Math.sin(lt*2.3+b[3]*2)*.16,b[2]);}
    a.needsUpdate=true;};
  return pts;
}
function floatIcons(kind,n=9,color=0xff6e9e){
  const g=new THREE.Group(),items=[];
  for(let i=0;i<n;i++){let m;
    if(kind==='heart'){m=new THREE.Group();dSph(.11,color,-.08,0,0,1,m);dSph(.11,color,.08,0,0,1,m);
      const cone=new THREE.Mesh(new THREE.ConeGeometry(.15,.26,4),mat(color,.6));cone.rotation.x=Math.PI;cone.rotation.y=Math.PI/4;cone.position.y=-.13;m.add(cone);}
    else if(kind==='star'){m=new THREE.Mesh(new THREE.OctahedronGeometry(.15),new THREE.MeshStandardMaterial({color,emissive:color,emissiveIntensity:.45,roughness:.4}));}
    else if(kind==='note'){m=new THREE.Group();dSph(.11,color,0,0,0,.8,m);dCyl(.025,.025,.42,color,.1,.2,0,m);
      const f=box(.16,.1,.03,color);f.position.set(.17,.4,0);m.add(f);}
    else if(kind==='tear'){m=dSph(.09,0x7fc8f2,0,0,0,1.45,g);}
    else {m=dSph(.09,color,0,0,0,1,g);}
    m.position.set((i%3-1)*.85+(i*.37%0.4),.4+ (i*.53%2.2),.25);g.add(m);items.push({m,y:m.position.y,ph:i*1.37});}
  g.userData.anim=(lt,t)=>{for(const it of items){const rise=((lt*.32+it.ph)%2.6);
    it.m.position.y=.25+rise;it.m.rotation.y=lt*2+it.ph;it.m.rotation.z=Math.sin(lt*3+it.ph)*.25;
    const s=.75+Math.sin(lt*5+it.ph)*.2;it.m.scale.setScalar(s);}};
  return g;
}
function plant(x,z,s=1,pot=0xc86e3a){
  const g=new THREE.Group();dCyl(.3*s,.22*s,.45*s,pot,0,.22*s,0,g);dCyl(.05*s,.07*s,.7*s,0x5a7a3a,0,.75*s,0,g);
  for(let i=0;i<7;i++){const leaf=dSph(.3*s,[0x3a9a52,0x2e7a44,0x55b86e][i%3],Math.cos(i*2.4)*.3*s,(1.15+ (i%3)*.22)*s,Math.sin(i*2.4)*.3*s,.55,g);
    leaf.rotation.z=Math.cos(i*2.4)*.7;}
  g.position.set(x,0,z);return g;
}
function bookStack(x,y,z,n=4){
  const g=new THREE.Group();const cols=[0xe85e6e,0xf2b41f,0x2fa39a,0x2f7fe0,0x9a6ee8];
  for(let i=0;i<n;i++){const b=rbox(.62-i*.05,.11,.45,cols[i%5],.02);b.position.set(0,i*.115,0);b.rotation.y=(i%2?.16:-.12);g.add(b);}
  g.position.set(x,y,z);return g;
}
function pictureFrame(text,x,y,z,w=1.1,h=.8,bg='#f2e9d4',fg='#5a4632'){
  const g=new THREE.Group();const f=box(w+.14,h+.14,.07,0x8a6a4a);g.add(f);
  const p=textPlane(text,w,h,{bg,fg,size:74});p.position.z=.05;g.add(p);g.position.set(x,y,z);return g;
}
function arrowSign(dir=1,color=0xe83e4a){
  const g=new THREE.Group();const shaft=box(.95,.26,.08,color);g.add(shaft);
  const head=new THREE.Mesh(new THREE.ConeGeometry(.34,.55,4),mat(color,.6));
  head.rotation.z=-Math.PI/2*dir;head.rotation.y=Math.PI/4;head.position.x=.72*dir;g.add(head);return g;
}
function dressStand(color=0xe85e9e){
  const g=new THREE.Group();dCyl(.05,.05,1.5,0x8a8fa8,0,.75,0,g);dCyl(.42,.5,.09,0x4a4f5a,0,.05,0,g);
  const skirt=new THREE.Mesh(new THREE.ConeGeometry(.78,1.05,24,1,true),
    new THREE.MeshStandardMaterial({color,roughness:.85,side:THREE.DoubleSide}));
  skirt.position.y=1.12;skirt.castShadow=true;g.add(skirt);
  const bodice=rbox(.52,.62,.36,color,.09);bodice.position.y=1.86;g.add(bodice);
  const belt=dCyl(.3,.34,.14,0xffd23e,0,1.58,0,g);belt.scale.z=.72;
  for(const s of[-1,1]){const strap=box(.09,.34,.05,color);strap.position.set(.17*s,2.3,0);g.add(strap);}
  const hanger=dCyl(.03,.03,.8,0xd8dce8,0,2.48,0,g);hanger.rotation.z=Math.PI/2;
  g.userData.skirt=skirt;return g;
}
function ideaBulb(){
  const g=new THREE.Group();const bulb=dSph(.3,0xffe98a,0,0,0,1.12,g);
  bulb.material=new THREE.MeshStandardMaterial({color:0xffe98a,emissive:0xffc45e,emissiveIntensity:1.8,roughness:.3});
  dCyl(.13,.16,.22,0x8a8fa8,0,-.4,0,g);
  const light=new THREE.PointLight(0xffcf7e,26,8,1.8);g.add(light);
  for(let i=0;i<8;i++){const ray=box(.05,.3,.05,0xffd23e);const a=i/8*Math.PI*2;
    ray.position.set(Math.cos(a)*.52,Math.sin(a)*.52,0);ray.rotation.z=a+Math.PI/2;g.add(ray);}
  return g;
}
function bird(x,y,z,s=1){
  const g=new THREE.Group();const b=dSph(.16*s,0x4a6e9e,0,0,0,.8,g);b.scale.z=1.5;
  dSph(.11*s,0x6e9ac8,0,.1*s,.22*s,1,g);
  const beak=new THREE.Mesh(new THREE.ConeGeometry(.05*s,.16*s,8),mat(0xf2b41f,.6));
  beak.rotation.x=Math.PI/2;beak.position.set(0,.08*s,.38*s);g.add(beak);
  const wl=box(.55*s,.04,.24*s,0x3a5a8e);wl.position.x=-.3*s;g.add(wl);
  const wr=box(.55*s,.04,.24*s,0x3a5a8e);wr.position.x=.3*s;g.add(wr);
  g.position.set(x,y,z);g.userData={wl,wr,x};return g;
}
function reflectionActor(ref,scale=.8){
  if(!ref) return null;
  const ch=buildCharacter(ref.who||'nam',ref.expr||'smile',{});
  ch.scale.set(-scale,scale,scale); // mirrored
  ch.traverse(o=>{if(o.isMesh){o.castShadow=false;
    if(o.material&&o.material.clone){o.material=o.material.clone();o.material.transparent=true;o.material.opacity=.88;}}});
  ch.userData.refSpec=ref;return ch;
}
function mirrorUnit(ev,{w=1.35,h=2.25,warp=false,tint='#bfe6f2',frame=0xc9a24a}={}){
  const g=new THREE.Group();
  const back=box(w+.24,h+.24,.1,frame,.5);back.position.y=h/2+.12;g.add(back);
  // ornate frame studs + crest
  for(let i=0;i<7;i++){dSph(.07,0xffd23e,-w/2+ i*(w/6),h+.28,.06,1,g);dSph(.07,0xffd23e,-w/2+i*(w/6),-.02,.06,1,g);}
  for(let i=0;i<9;i++){dSph(.06,0xffd23e,-w/2-.1,i*(h/8)+.1,.06,1,g);dSph(.06,0xffd23e,w/2+.1,i*(h/8)+.1,.06,1,g);}
  const crest=dSph(.2,0xffd23e,0,h+.48,.02,.8,g);
  const glass=new THREE.Mesh(new THREE.PlaneGeometry(w,h),
    new THREE.MeshStandardMaterial({map:glassTex(tint,warp),roughness:.18,metalness:.25,transparent:true,opacity:.96}));
  glass.position.set(0,h/2+.12,.07);g.add(glass);
  // feet / stand
  for(const s of[-1,1]){const leg=box(.12,.5,.5,0x6b4a33);leg.position.set((w/2-.1)*s,-.12,-.08);leg.rotation.x=.22;g.add(leg);}
  const ref=reflectionActor(ev.reflect,ev.reflectScale??.78);
  if(ref){ref.position.set(ev.reflectX??0,0.16,.14);g.add(ref);}
  // cloth: rolled at top, unrolls downward when covering
  const cloth=clothMesh(w+.34,h+.42,ev.clothColor??0xe85e9e);
  cloth.position.set(0,h+.3,.42);cloth.visible=false;g.add(cloth);
  const rod=dCyl(.055,.055,w+.55,0x8a6a4a,0,h+.52,.2,g);rod.rotation.z=Math.PI/2;
  for(const s of[-1,1])dSph(.1,0xffd23e,(w+.55)/2*s,h+.52,.2,1,g);
  const sign=dynTextPlane(ev.before||ev.label||'',1.45,.46,{bg:'#14141c',fg:'#ffd23e',size:104});
  sign.position.set(0,h+.8,.14);g.add(sign);
  const spark=sparkleField(20,0xfff2b0,.04,[w+.7,h+.5,.5],11);spark.position.set(0,.15,.3);g.add(spark);
  const glow=new THREE.PointLight(0xbfe6ff,2.2,7,1.9);glow.position.set(0,h/2,.9);g.add(glow);
  const floorGlow=new THREE.Mesh(new THREE.CircleGeometry(w*.85,32),
    new THREE.MeshBasicMaterial({color:0xbfe6ff,transparent:true,opacity:.2,depthWrite:false}));
  floorGlow.rotation.x=-Math.PI/2;floorGlow.position.set(0,-.16,.75);floorGlow.scale.y=.55;g.add(floorGlow);
  g.userData={glass,cloth,rod,ref,sign,spark,glow,floorGlow,w,h};
  return g;
}
export function mirrorStage(ev={}){
  const mode=ev.mode||'normal';
  const g=new THREE.Group();const anims=[];
  let main=null;
  const addAnim=f=>anims.push(f);
  if(mode==='row'){
    const refs=ev.reflects||[ev.reflect];
    [-1.75,0,1.75].forEach((x,i)=>{
      const m=mirrorUnit({...ev,reflect:refs[i%refs.length],label:i===1?ev.label:'',before:i===1?ev.before:'',after:ev.after},
        {w:1.15,h:2.05,warp:true,frame:[0x2fa39a,0xc9a24a,0xe85e9e][i]});
      m.position.x=x;m.rotation.y=(i-1)*-.16;if(i!==1)m.userData.sign.visible=false;m.scale.setScalar(i===1?1.06:.92);g.add(m);
      if(i===1)main=m;
      addAnim((t,lt)=>{m.rotation.z=Math.sin(lt*7+i*2)*.018*(t>.4?1:.3);
        if(m.userData.ref){resetPose(m.userData.ref);
          poseCharacter(m.userData.ref,{action:refs[i%refs.length]?.action||'idle',lt,t,lt2:t,seed:9+i,expr:refs[i%refs.length]?.expr||'scared',talk:false});}
        m.userData.spark.userData.anim(lt);});
    });
  } else if(mode==='lake'){
    const water=new THREE.Mesh(new THREE.CircleGeometry(2.5,48),
      new THREE.MeshStandardMaterial({color:0x3a9ac8,roughness:.15,metalness:.3,transparent:true,opacity:.92}));
    water.rotation.x=-Math.PI/2;water.position.set(0,-.12,.55);water.scale.y=.62;water.receiveShadow=true;g.add(water);
    const ripples=[];
    for(let i=0;i<6;i++){const r=new THREE.Mesh(new THREE.TorusGeometry(.35+i*.3,.022,8,48),
      new THREE.MeshBasicMaterial({color:0xd8f4ff,transparent:true,opacity:.75-i*.09,depthWrite:false}));
      r.rotation.x=Math.PI/2;r.position.set(0,-.08,.55);r.scale.y=.62;g.add(r);ripples.push(r);}
    const ref=reflectionActor(ev.reflect,.72);
    if(ref){ref.rotation.x=Math.PI*.82;ref.position.set(0,.55,.75);ref.scale.setScalar(.62);g.add(ref);}
    for(let i=0;i<14;i++){const rock=dSph(.16+ (i%4)*.06,0x8a8fa0,Math.cos(i/14*6.28)*2.45,-.08,.55+Math.sin(i/14*6.28)*1.5,.6,g);}
    for(let i=0;i<10;i++){const reed=dCyl(.025,.04,.85,0x3a9a52,-2.3+i*.5,.28,-.75+(i%3)*.18,g);reed.rotation.z=Math.sin(i)*.18;}
    const sign=dynTextPlane(ev.before||'',1.6,.52,{bg:'#14141c',fg:'#ffd23e',size:104});
    sign.position.set(0,1.55,-1.15);sign.scale.setScalar(.8);g.add(sign);
    const spark=sparkleField(60,0xbfeaff,.05,[4.6,1.6,1.8],23);spark.position.y=.1;g.add(spark);
    main={userData:{sign,ref,spark}};
    addAnim((t,lt)=>{sign.userData.setText(t>=.45?(ev.after||ev.before):ev.before);
      ripples.forEach((r,i)=>{const s=.55+((lt*.45+i/6)%1)*1.15;r.scale.set(s,s*.62,1);r.material.opacity=.8*(1-((lt*.45+i/6)%1));});
      water.position.y=-.12+Math.sin(lt*2.2)*.015;
      if(ref){resetPose(ref);poseCharacter(ref,{action:ev.reflect?.action||'idle',lt,t,lt2:t,seed:7,expr:ev.reflect?.expr||'blank'});}
      spark.userData.anim(lt);});
  } else if(mode==='busglass'){
    const bus=new THREE.Group();
    const body=rbox(4.6,2.5,1.15,0xf2b41f,.18);body.position.y=1.65;bus.add(body);
    const stripe=box(4.65,.5,1.18,0x2f7fe0);stripe.position.y=.82;bus.add(stripe);
    const roof=rbox(4.7,.28,1.25,0xe89a12,.1);roof.position.y=3.0;bus.add(roof);
    for(let i=0;i<4;i++){const win=new THREE.Mesh(new THREE.PlaneGeometry(.92,1.0),
      new THREE.MeshStandardMaterial({map:glassTex('#a8d8ea'),roughness:.15,metalness:.25}));
      win.position.set(-1.65+i*1.1,2.12,.6);bus.add(win);
      const fr=box(1.02,1.1,.05,0x24243a);fr.position.set(-1.65+i*1.1,2.12,.57);bus.add(fr);}
    const dest=textPlane('TUYẾN 13',1.7,.45,{bg:'#14141c',fg:'#ffb43e',size:96});dest.position.set(0,3.42,.62);bus.add(dest);
    for(const x of[-1.6,1.6]){const wheel=dCyl(.52,.52,.3,0x1c1c22,x,.52,.55,bus);wheel.rotation.x=Math.PI/2;
      const hub=dCyl(.22,.22,.34,0xd8dce8,x,.52,.55,bus);hub.rotation.x=Math.PI/2;}
    const door=box(.95,2.0,.07,0x2f7fe0);door.position.set(2.0,1.35,.6);bus.add(door);
    const ref=reflectionActor(ev.reflect,.62);if(ref){ref.position.set(.55,.72,.66);bus.add(ref);}
    const sign=dynTextPlane(ev.before||'',1.6,.52,{bg:'#14141c',fg:'#ffd23e',size:104});sign.position.set(0,3.95,.2);bus.add(sign);
    const spark=sparkleField(50,0xfff2b0,.05,[4.4,2.8,.6],31);spark.position.set(0,.4,.8);bus.add(spark);
    g.add(bus);main={userData:{sign,ref,spark}};
    addAnim((t,lt)=>{sign.userData.setText(t>=.45?(ev.after||ev.before):ev.before);
      bus.position.y=Math.sin(lt*3.2)*.008;bus.rotation.z=Math.sin(lt*2.6)*.002;
      if(ref){resetPose(ref);poseCharacter(ref,{action:ev.reflect?.action||'idle',lt,t,lt2:t,seed:8,expr:ev.reflect?.expr||'scared'});}
      spark.userData.anim(lt);});
  } else {
    const big=mode==='tower';
    main=mirrorUnit(ev,{w:big?2.0:1.35,h:big?3.1:2.25,warp:!!ev.warp,frame:big?0x8a6ee8:0xc9a24a});
    g.add(main);
    if(mode==='dress'){const d=dressStand(ev.dressColor??0xe85e9e);d.position.set(-1.35,0,.45);g.add(d);g.userData.dress=d;
      const rack=dCyl(.04,.04,2.6,0x8a8fa8,-2.5,1.55,-.3,g);
      for(let i=0;i<3;i++){const dd=dressStand([0x2fa39a,0xf2b41f,0x9a6ee8][i]);dd.scale.setScalar(.72);dd.position.set(-2.9+i*.55,0,-.55);g.add(dd);}
      addAnim((t,lt)=>{const k=ease01(seg01(t,.2,.6));d.rotation.y=-.25*k;d.userData.skirt.rotation.y=.18*k;});}
    if(mode==='shopwindow'){
      const shop=box(4.4,3.4,.18,0x6a5f8e);shop.position.set(0,1.7,-.55);g.add(shop);
      const awn=box(4.7,.14,1.15,0xe85e6e);awn.position.set(0,3.55,-.05);awn.rotation.x=.3;g.add(awn);
      const s=textPlane('TIỆM MƯỜI BA',2.5,.52,{bg:'#c82c3c',fg:'#fff',size:92});s.position.set(0,4.05,-.42);g.add(s);
      const a1=arrowSign(1,0xe83e4a);a1.position.set(-1.8,2.65,.35);g.add(a1);
      const a2=arrowSign(-1,0x2f7fe0);a2.position.set(1.8,2.05,.35);g.add(a2);
      addAnim((t,lt)=>{const flip=ease01(seg01(t,.42,.62));
        a1.rotation.y=flip*Math.PI;a2.rotation.y=(1-flip)*Math.PI;
        a1.position.x=-1.8+Math.sin(lt*6)*.08;a2.position.x=1.8-Math.sin(lt*6)*.08;});
    }
    if(ev.secondMirror){const m2=mirrorUnit({...ev,reflect:ev.secondReflect,label:'',before:'',after:''},{w:.95,h:1.7,frame:0x2fa39a});
      m2.position.set(-2.05,0,-.25);m2.rotation.y=.28;g.add(m2);
      if(ev.secondCovered){m2.userData.cloth.visible=true;m2.userData.cloth.scale.y=1;m2.userData.cloth.position.y=1.05;}
      addAnim((t,lt)=>{if(m2.userData.ref){resetPose(m2.userData.ref);
        poseCharacter(m2.userData.ref,{action:ev.secondReflect?.action||'idle',lt,t,lt2:t,seed:12,expr:ev.secondReflect?.expr||'smile'});}
        m2.userData.spark.userData.anim(lt);});}
    addAnim((t,lt)=>{
      const u=main.userData;
      u.sign.userData.setText(t>=.45?(ev.after||ev.before||ev.label||''):(ev.before||ev.label||''));
      const shakeK=(ev.effect==='shake'&&t>.4)?1:0;
      main.rotation.z=Math.sin(lt*12)*.008*shakeK;main.position.x=Math.sin(lt*10)*.01*shakeK;
      const growK=ev.effect==='grow'?ease01(seg01(t,.3,.8)):0;
      main.scale.setScalar(1+growK*.16+Math.sin(lt*2.2)*.008);
      u.glow.intensity=2.2+Math.sin(lt*4.5)*.6+(t>.45?1.6:0);
      u.floorGlow.material.opacity=.16+Math.sin(lt*3.5)*.05+(t>.45?.12:0);
      if(u.ref){resetPose(u.ref);
        const ra=ev.reflect?.action||'idle';
        poseCharacter(u.ref,{action:ra,lt,t,lt2:seg01(t,ev.reflect?.at??.3,(ev.reflect?.at??.3)+.55),seed:9,
          expr:ev.reflect?.expr||'smile',talk:!!ev.reflect?.talk});
        u.ref.position.x=(ev.reflectX??0)+Math.sin(lt*2.1)*.05;
        if(ev.reflect?.walkDir) u.ref.position.x=(ev.reflectX??0)+ (t-.5)*1.1*ev.reflect.walkDir;
      }
      // CLOTH: cover = unroll top->bottom over glass; uncover = roll back up
      const coverK=mode==='cover'?ease01(seg01(t,ev.coverAt??.3,ev.coverEnd??.78))
        :mode==='covered'?1:mode==='uncover'?1-ease01(seg01(t,.35,.8)):0;
      if(coverK>0.01){u.cloth.visible=true;
        const fullH=u.h+.42;u.cloth.scale.y=Math.max(.03,coverK);
        u.cloth.position.y=(u.h+.3)-fullH*coverK/2+ .12;
        u.cloth.userData.wave(lt,.05+Math.sin(coverK*Math.PI)*.06);
        if(u.ref)u.ref.visible=coverK<.45;
      } else {u.cloth.visible=false;if(u.ref)u.ref.visible=true;}
      u.spark.userData.anim(lt);
    });
  }
  // floating icon layer (hearts/stars/notes/tears) + burst ring at reveal
  if(ev.icons){const ic=floatIcons(ev.icons,ev.iconN||9,ev.iconColor);ic.position.set(0,.2,.65);g.add(ic);
    addAnim((t,lt)=>{ic.visible=t>.38;ic.userData.anim(lt,t);});}
  if(false&&ev.burst){ // v6: burst ring read as glitch
    const ring=new THREE.Mesh(new THREE.TorusGeometry(1,.045,10,64),
      new THREE.MeshBasicMaterial({color:0xffd23e,transparent:true,opacity:.9,depthWrite:false}));
    ring.position.set(0,1.7,.5);g.add(ring);
    addAnim((t,lt)=>{const k=seg01(t,.45,.9);ring.scale.setScalar(.4+k*2.6);ring.material.opacity=.95*(1-k);
      ring.rotation.z=lt*1.5;});}
  if(ev.confetti){const conf=sparkleField(90,0xffd23e,.095,[5,4.5,1.6],47);conf.position.y=.2;g.add(conf);
    const conf2=sparkleField(70,0xe85e9e,.085,[5,4.5,1.6],53);g.add(conf2);
    addAnim((t,lt)=>{conf.visible=conf2.visible=t>.4;conf.userData.anim(lt*1.6);conf2.userData.anim(lt*1.3+2);});}
  g.userData.animateEvent=(t,lt)=>{for(const f of anims)f(t,lt);};
  g.userData.main=main;
  return g;
}
// layered living-environment dressing for any scene: spec.detail=[...names]
export function buildDetail(scene,spec){
  const names=spec.detail||[];const anims=[];const g=new THREE.Group();scene.add(g);
  const R=rng(spec.detailSeed??17);
  for(const name of names){
    if(name==='dust'){const d=sparkleField(60,0xfff4dc,.055,[9,4.6,5],61);d.position.set(0,.3,-2);g.add(d);
      anims.push((t,lt)=>d.userData.anim(lt*.55));}
    else if(name==='plants'){g.add(plant(-3.9,-3.4,1.15));g.add(plant(4.1,-3.2,.95,0x2fa39a));g.add(plant(-4.5,-.8,.8));}
    else if(name==='frames'){g.add(pictureFrame('GIA ĐÌNH',-3.4,3.5,-5.35,1.25,.9));
      g.add(pictureFrame('13',3.9,3.7,-5.35,.8,.8,'#2f7fe0','#fff'));
      g.add(pictureFrame('★',-4.6,2.2,-5.35,.7,.7,'#ffd23e','#7a4a00'));}
    else if(name==='books'){g.add(bookStack(-3.2,.95,-3.1,5));g.add(bookStack(3.6,0,-2.2,4));
      const shelf=box(2.2,.09,.55,0x8a6a4a);shelf.position.set(-3.4,2.5,-5.2);g.add(shelf);g.add(bookStack(-3.7,2.55,-5.2,3));}
    else if(name==='rug'){const rug=box(4.6,.035,2.9,0x8e3a5e,.95);rug.material=texMat(texChecker(spec.env==='hallway'?'#5e7a8e':'#a86a4a',spec.env==='hallway'?'#3e5a6e':'#7a4a3a'));rug.position.set(0,.02,-2.2);g.add(rug);}
    else if(name==='lampGlow'){const lampG=new THREE.Group();
      dCyl(.05,.07,1.7,0x4a4f5a,0,.85,0,lampG);
      const shade=new THREE.Mesh(new THREE.ConeGeometry(.48,.55,20,1,true),mat(0xf2c98a,.8));shade.position.y=1.85;lampG.add(shade);
      const bulb=dSph(.15,0xffe9bb,0,1.72,0,1,lampG);bulb.material=new THREE.MeshStandardMaterial({color:0xffe9bb,emissive:0xffcf7e,emissiveIntensity:2.2});
      const li=new THREE.PointLight(0xffcf7e,22,9,1.8);li.position.y=1.7;lampG.add(li);
      lampG.position.set(-4.2,0,-3.6);g.add(lampG);
      anims.push((t,lt)=>{li.intensity=22+Math.sin(lt*7.3)*1.6;});}
    else if(name==='windowLight'){const shaft=new THREE.Mesh(new THREE.PlaneGeometry(2.6,4.6),
      new THREE.MeshBasicMaterial({color:0xfff2c8,transparent:true,opacity:.13,depthWrite:false,side:THREE.DoubleSide}));
      shaft.position.set(2.2,2.4,-3.4);shaft.rotation.set(.5,-.35,.5);g.add(shaft);
      anims.push((t,lt)=>{shaft.material.opacity=.11+Math.sin(lt*1.9)*.035;});}
    else if(name==='toys'){for(let i=0;i<6;i++){const b=rbox(.34,.34,.34,[0xe85e6e,0xf2b41f,0x2fa39a,0x2f7fe0][i%4],.05);
        b.position.set(-3.6+i*.42,.17,-1.1+(i%2)*.35);b.rotation.y=i*.5;g.add(b);}
      const ball=dSph(.3,0xe83e4a,3.8,.3,-1.2,1,g);
      anims.push((t,lt)=>{ball.position.y=.3+Math.abs(Math.sin(lt*3.4))*.22;ball.rotation.x=lt*2;});}
    else if(name==='priceTags'){for(let i=0;i<8;i++){const tag=textPlane(['19K','25K','SALE','13K','HOT','MỚI','-50%','99K'][i],.72,.4,
        {bg:i%2?'#ffd23e':'#e83e4a',fg:i%2?'#7a2c00':'#ffffff',size:96});
        tag.position.set(-4.4+i*1.25,3.15+(i%2)*.5,-4.35);tag.rotation.z=Math.sin(i*2)*.14;g.add(tag);
        anims.push((t,lt)=>{tag.rotation.z=Math.sin(lt*3+i)*.16;});}}
    else if(name==='carts'){for(const x of[-3.8,4.0]){const cart=new THREE.Group();
        const basket=box(1.15,.65,.75,0xb8c4d4,.45);basket.position.y=.85;cart.add(basket);
        for(const [wx,wz] of [[-.45,-.3],[.45,-.3],[-.45,.3],[.45,.3]]){const w=dCyl(.13,.13,.08,0x24243a,wx,.14,wz,cart);w.rotation.x=Math.PI/2;}
        const handle=dCyl(.035,.035,1.0,0xe83e4a,0,1.28,-.45,cart);handle.rotation.z=Math.PI/2;
        for(let i=0;i<4;i++)dSph(.17,[0xe85e3a,0x6ec86e,0xf2d23e,0xe85e9e][i],-.35+i*.24,1.28,0,1,cart);
        cart.position.set(x,0,-1.5);cart.rotation.y=x<0?.4:-.4;g.add(cart);}}
    else if(name==='classroomExtras'){
      const clockM=new THREE.Group();dCyl(.55,.55,.09,0xfff8e8,0,0,0,clockM).rotation.x=Math.PI/2;
      const hand=box(.06,.42,.04,0x24243a);hand.position.set(0,.16,.07);clockM.add(hand);
      const hand2=box(.06,.32,.04,0xe83e4a);hand2.position.set(.12,0,.07);hand2.rotation.z=-1.4;clockM.add(hand2);
      clockM.position.set(4.9,4.1,-5.8);g.add(clockM);
      anims.push((t,lt)=>{hand.rotation.z=-lt*1.05;});
      const globe=new THREE.Group();dSph(.5,0x2f9ad8,0,.75,0,1,globe);
      dSph(.2,0x3a9a52,-.25,.9,.38,.6,globe);dSph(.16,0x3a9a52,.3,.55,.36,.6,globe);
      dCyl(.05,.16,.35,0x8a6a4a,0,.12,0,globe);globe.position.set(-5.2,0,-3.4);g.add(globe);
      anims.push((t,lt)=>{globe.rotation.y=lt*.5;});
      g.add(pictureFrame('ABC',-5.4,3.6,-5.8,1.3,.9,'#fff4dc','#2f7fe0'));
      g.add(pictureFrame('123',5.6,2.7,-5.8,1.1,.8,'#fff4dc','#e83e4a'));
      g.add(bookStack(-3.4,1.0,-2.6,3));g.add(bookStack(3.4,1.0,-2.6,4));}
    else if(name==='marketExtras'){
      for(let i=0;i<7;i++){const crate=rbox(.62,.42,.62,[0xe85e3a,0x6ec86e,0xf2d23e,0xe83e6e,0x9a6ee8,0x2fa39a,0xf28c4a][i],.05);
        crate.position.set(-4.6+i*1.5,.39,-3.9+(i%2)*.5);g.add(crate);
        for(let j=0;j<3;j++)dSph(.15,[0xff8a3a,0xe83e4a,0xffe98a][j],-4.75+i*1.5+j*.16,.72,-3.9+(i%2)*.5,1,g);}
      const umb=new THREE.Group();dCyl(.04,.04,2.6,0x6b4a33,0,1.3,0,umb);
      const can=new THREE.Mesh(new THREE.ConeGeometry(1.7,.6,20,1,true),mat(0xe85e6e,.85));can.position.y=2.75;can.castShadow=true;umb.add(can);
      umb.position.set(4.7,.18,-3.2);g.add(umb);
      anims.push((t,lt)=>{umb.rotation.z=Math.sin(lt*2.4)*.045;can.rotation.y=lt*.4;});
      const cr=spec.detailNoCrowd?null:crowd(6,{seed:29,y:.18,xRange:[-5.6,5.6],zRange:[-4.9,-4.1],walkers:.65});if(cr)g.add(cr);
      anims.push((t,lt)=>{if(cr)animateCrowd(cr,lt,t);});}
    else if(name==='streetExtras'){
      for(const x of[-5.2,5.4]){const tree=new THREE.Group();dCyl(.18,.26,1.7,0x6b4a33,0,.85,0,tree);
        dSph(1.05,0x2e7a44,0,2.5,0,.92,tree);dSph(.75,0x3a9a52,.6,2.0,.2,.9,tree);dSph(.7,0x256b3a,-.6,2.1,-.15,.9,tree);
        tree.position.set(x,.18,-3.6);g.add(tree);
        anims.push((t,lt)=>{tree.rotation.z=Math.sin(lt*1.8+x)*.025;});}
      const mailbox=new THREE.Group();const mb=rbox(.62,.55,.5,0xe83e4a,.08);mb.position.y=1.0;mailbox.add(mb);
      dCyl(.06,.06,.8,0x4a4f5a,0,.4,0,mailbox);const slot=box(.4,.07,.04,0x24243a);slot.position.set(0,1.14,.27);mailbox.add(slot);
      mailbox.position.set(-3.9,.18,-2.4);g.add(mailbox);
      for(let i=0;i<9;i++){const fence=box(.11,.85,.07,0xf2ead8);fence.position.set(-6+i*1.5,.6,-5.1);g.add(fence);}
      const rail=box(12.4,.09,.06,0xe8dfca);rail.position.set(0,.82,-5.1);g.add(rail);
      const birds=[bird(-6,5.6,-9,1),bird(-4.6,6.1,-10,.8),bird(5.5,5.9,-9.5,.9)];
      birds.forEach(b=>g.add(b));
      anims.push((t,lt)=>{birds.forEach((b,i)=>{b.position.x=b.userData.x+Math.sin(lt*.45+i*2)*2.4;
        b.position.y+=Math.sin(lt*6+i)*.003;const flap=Math.sin(lt*11+i*2)*.65;
        b.userData.wl.rotation.z=flap;b.userData.wr.rotation.z=-flap;});});
      const cr=spec.detailNoCrowd?null:crowd(5,{seed:41,y:.18,xRange:[-6,6],zRange:[-4.7,-4.0],walkers:.8});if(cr)g.add(cr);
      anims.push((t,lt)=>{if(cr)animateCrowd(cr,lt,t);});}
    else if(name==='forestExtras'){
      for(let i=0;i<16;i++){const fl=dSph(.09,[0xe85e9e,0xffd23e,0xffffff,0x9a6ee8][i%4],
          -4.5+ (i*1.37%9),.14,-1-(i*.83%4.5),.7,g);
        dCyl(.02,.02,.22,0x3a9a52,fl.position.x,.05,fl.position.z,g);}
      for(let i=0;i<8;i++)dSph(.22+(i%3)*.1,0x8a8fa0,-4.8+i*1.35,.12,-4.6+(i%2)*.8,.62,g);
      const ff=sparkleField(80,0xffe98a,.055,[10,3.4,6],71);ff.position.set(0,.3,-2.6);g.add(ff);
      anims.push((t,lt)=>ff.userData.anim(lt));
      const leaves=sparkleField(70,0x6ec86e,.06,[10,5,6],73);leaves.position.set(0,.4,-2.4);g.add(leaves);
      anims.push((t,lt)=>leaves.userData.anim(lt*.7));}
    else if(name==='towerExtras'){
      for(const s of[-1,1]){const pole=dCyl(.05,.05,4.4,0x6b4a33,3.6*s,2.2,-3.4,g);
        for(let i=0;i<5;i++){const flag=box(.62,.34,.03,[0xe85e6e,0xf2b41f,0x2fa39a,0x2f7fe0,0xe85e9e][i]);
          flag.position.set(3.6*s+(s>0?.36:-.36),4.15-i*.42,-3.4);g.add(flag);
          anims.push((t,lt)=>{flag.rotation.y=Math.sin(lt*5+i+s)*.5;flag.rotation.z=Math.sin(lt*4+i)*.12;});}}
      const fountain=new THREE.Group();dCyl(1.15,1.3,.5,0xa8aebc,0,.25,0,fountain);
      const fw=new THREE.Mesh(new THREE.CircleGeometry(1.02,32),new THREE.MeshStandardMaterial({color:0x5ec8e8,roughness:.15,transparent:true,opacity:.9}));
      fw.rotation.x=-Math.PI/2;fw.position.y=.52;fountain.add(fw);
      dCyl(.14,.2,1.1,0x8a90a4,0,.9,0,fountain);dSph(.3,0xd8dce8,0,1.6,0,.8,fountain);
      fountain.position.set(-4.3,.18,-2.2);g.add(fountain);
      const spray=sparkleField(70,0xbfeaff,.05,[1.8,1.7,1.8],83);spray.position.set(-4.3,.7,-2.2);g.add(spray);
      anims.push((t,lt)=>spray.userData.anim(lt*1.8));
      const cr=crowd(6,{seed:97,y:.18,xRange:[-6.2,6.2],zRange:[-5,-4.2],walkers:.6});if(cr)g.add(cr);
      anims.push((t,lt)=>{if(cr)animateCrowd(cr,lt,t);});}
    else if(name==='busExtras'){
      g.add(bookStack(-2.9,.78,-2.6,2));
      const bag=rbox(.62,.78,.34,0x2f7fe0,.09);bag.position.set(2.9,.57,-2.55);g.add(bag);
      const strap=box(.5,.09,.06,0x1a3f7a);strap.position.set(2.9,1.0,-2.55);g.add(strap);
      const poster=pictureFrame('TUYẾN 13\nĐI MƯỜI BA',-4.6,3.1,-5.4,1.7,1.15,'#fff4dc','#c82c3c');g.add(poster);
      const cr=spec.detailNoCrowd?null:crowd(4,{seed:103,y:.18,xRange:[-5.8,-3.6],zRange:[-4.6,-3.8],walkers:.3});if(cr)g.add(cr);
      anims.push((t,lt)=>{if(cr)animateCrowd(cr,lt,t);});}
    else if(name==='idea'){const bulb=ideaBulb();bulb.position.set(spec.ideaX??-1.15,3.65,-1.7);g.add(bulb);
      anims.push((t,lt)=>{const k=ease01(seg01(t,.3,.55));bulb.scale.setScalar(Math.max(.01,k)*(1+Math.sin(lt*6)*.05));
        bulb.position.y=3.65+Math.sin(lt*3.2)*.09;bulb.rotation.z=Math.sin(lt*4)*.1;});}
    else if(name==='trophy'){const tr=new THREE.Group();
      const cup=dCyl(.34,.2,.55,0xf2b41f,0,.75,0,tr);cup.material=new THREE.MeshStandardMaterial({color:0xf2b41f,roughness:.3,metalness:.55});
      dCyl(.07,.07,.3,0xc98a12,0,.38,0,tr);const base=box(.5,.16,.5,0x6b4a33);base.position.y=.1;tr.add(base);
      for(const s of[-1,1]){const h=new THREE.Mesh(new THREE.TorusGeometry(.2,.045,8,20),mat(0xf2b41f,.35));
        h.position.set(.38*s,.82,0);tr.add(h);}
      tr.position.set(-3.3,.95,-3.0);g.add(tr);
      anims.push((t,lt)=>{tr.rotation.y=Math.sin(lt*2.4)*.4;tr.position.y=.95+Math.abs(Math.sin(lt*4))*.06;});}
    else if(name==='mic'){const mic=new THREE.Group();dCyl(.035,.035,.5,0x24243a,0,0,0,mic);
      dSph(.17,0x8a8fa8,0,.38,0,1.15,mic);mic.scale.setScalar(1.35);mic.position.set(spec.micX??-.72,2.05,-1.05);mic.rotation.z=.18;g.add(mic);
      anims.push((t,lt)=>{const k=ease01(seg01(t,.15,.4));mic.visible=k>0;mic.rotation.z=.18+Math.sin(lt*6.4)*.06*k;mic.position.y=2.05+Math.abs(Math.cos(lt*6.4))*.04*k;});}
    else if(name==='ruleBoard'){const board=new THREE.Group();
      const panel=textPlane('LUẬT HÔM NAY\nGƯƠNG NÓI NGƯỢC\nLÀM NGƯỢC!',2.3,1.55,{bg:'#fff4dc',fg:'#c82c3c',size:76});panel.position.y=1.85;board.add(panel);
      for(const s of[-1,1]){const leg=box(.1,1.25,.1,0x6b4a33);leg.position.set(.9*s,.62,-.06);board.add(leg);}
      board.position.set(-3.15,.18,-3.3);board.rotation.y=.3;g.add(board);
      anims.push((t,lt)=>{board.rotation.z=Math.sin(lt*3.1)*.018;});}
    else if(name==='foreground'){// v93: làn cũ ±[3.4,7] ở z=0 nằm NGOÀI khung ở cả 9 cảnh
      // ep101 (NDC x -2.4..-1.2 / 2.5..3.4) nên lớp tiền cảnh chưa từng
      // xuất hiện. Neo làn vào mép khung thật của shot medium (look x =
      // tx*0.6, nửa bề ngang khung ở z=0 ≈1.67): tâm người đi từ ngay
      // ngoài mép phía trống (đối diện dàn chính) vào tới mép rồi quay
      // ra, chỉ cắt một phần thân ở rìa, không bao giờ qua giữa khung.
      const tx=spec.chars?.[0]?.x??0, side=tx<=0?1:-1;
      const inner=tx*0.6+side*1.95, outer=inner+side*1.7;
      const cr=crowd(1,{seed:spec.detailSeed??7,y:.18,
        xRange:[Math.min(inner,outer),Math.max(inner,outer)],zRange:[0,0],walkers:1});
      if(cr)g.add(cr);
      for(const m of cr.userData.members){m.ch.scale.setScalar(.8);m.speed*=.5;
        m.x0=outer; m.phase=side>0?Math.PI:0; // bắt đầu ngoài khung, đi vào mép trong mỗi cảnh (pha ngẫu nhiên cũ có cảnh không bao giờ vào khung)
        // fake depth-of-field: tiền cảnh ngoài nét thì nhạt/bạc màu hơn
        // dàn chính trong nét, thay vì sắc nét ngang nhau ở mọi lớp sâu
        const haze=new THREE.Color(0x8a94a6);
        m.ch.traverse(o=>{const mt=o.material;
          if(mt&&mt.isMeshStandardMaterial&&!mt.map&&!(mt.emissiveIntensity>0.05))
            mt.color.lerp(haze,0.18);});}
      anims.push((t,lt)=>{if(cr)animateCrowd(cr,lt,t);});}
  }
  scene.userData.detailAnim=(t,lt)=>{for(const f of anims)f(t,lt);};
  return g;
}
