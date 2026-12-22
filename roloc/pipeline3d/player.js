import * as THREE from 'three';
import { buildCharacter, poseCharacter, resetPose, actionPhase } from './character.js';
import * as E from './envs.js';

const clamp01 = v => Math.max(0, Math.min(1, v));
const ease = t => t * t * (3 - 2 * t);
const lerp = (a, b, t) => a + (b - a) * t;

export function makeRenderer(canvas) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  renderer.setSize(720, 1280, false);
  renderer.setPixelRatio(1.5);
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.45;
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  return renderer;
}

function buildEnv(scene, spec) {
  const p = spec.props || {};
  switch (spec.env) {
    case 'street_night': E.envStreet(scene, { lampsOn: p.lampsOn !== false }); break;
    case 'street_dawn': E.envStreet(scene, { dawn: true }); break;
    case 'street_day': E.envStreet(scene, { day: true }); break;
    case 'street_sunset': E.envStreet(scene, { sunset: true }); break;
    case 'market': {
      E.envMarket(scene, { sign: p.sign || 'CHỢ MƯỜI BA' });
      { // v89 cổng chợ có mặt ở MỌI cảnh chợ (continuity): trước đây cổng
        // chỉ dựng ở s16 (gateClose) nên 6 cảnh chợ còn lại bảng/bảng điểm
        // nhắc "cổng chợ" từ s01 mà không thấy cổng, rồi cổng tự mọc ở s16.
        // Cánh đỗ mở hẳn ngoài hai cột (mép trong sát cột, không lấn lối
        // giữa/crowd/price-tag); chỉ cảnh gateClose mới trượt khép ở setTime,
        // vị trí khép cuối giữ nguyên như v29 (khe hẹp giữa hai mép vàng).
        const gate = new THREE.Group(); gate.name = 'marketGate';
        for (const gx of [-3.9, 0.9]) { const pil = E.box(0.32, 3.6, 0.32, 0x4a4f5e, 0.6);
          pil.position.set(gx, 1.98, -4.35); gate.add(pil); }
        const beam = E.box(5.1, 0.34, 0.36, 0x3a3f4e, 0.6); beam.position.set(-1.5, 3.85, -4.35); gate.add(beam);
        const mkPanel = side => { const panel = new THREE.Group();
          for (let i = 0; i < 7; i++) { const slat = E.box(2.35, 0.42, 0.07, i % 2 ? 0x8a94a8 : 0x767f96, 0.55);
            slat.position.set(0, 0.45 + i * 0.46, 0); panel.add(slat); }
          const edge = E.box(0.12, 3.3, 0.12, 0xf2b41f, 0.5); edge.position.set(-side * 1.16, 1.85, 0.03); panel.add(edge);
          panel.position.set(side < 0 ? -5.15 : 2.15, 0.18, -4.35); gate.add(panel); return panel; };
        scene.userData.marketGate = { left: mkPanel(-1), right: mkPanel(1), group: gate };
        scene.add(gate);
      }
      break;
    }
    case 'forest': E.envForest(scene, { dusk: !!p.dusk }); break;
    case 'clock_tower': E.envClockTower(scene, { time: p.time || '12:00', sunset: !!p.sunset, compact: true }); break;
    case 'living_room': {
      E.envRoom(scene, { wall: 0xb48a7a, floor: 0x7a5638, lampOn: p.lights !== false });
      const s = E.sofa(); s.position.set(-1.6, 0, -3.4); scene.add(s);
      const tv = E.tvUnit(p.tv !== false); tv.position.set(2.6, 0, -5.1); scene.add(tv);
      const win = E.windowUnit({ morning: !!p.morning }); win.position.set(-3.6, 2.9, -5.35); scene.add(win); // v32 s19 sáng sớm
      const door = E.doorUnit({ peephole: true, sign: p.sign || null }); door.position.set(4.6, 0, -5.3); scene.add(door);
      const rug = E.box(4.6, 0.04, 3.0, 0x9e4a3a, 0.95); rug.position.set(0.4, 0.02, -2.6); scene.add(rug);
      break;
    }
    case 'door_interior': {
      E.envRoom(scene, { wall: 0x8d84a8, lampOn: p.lights !== false, w: 11 });
      const door = E.doorUnit({ peephole: true, sign: p.sign || null }); door.position.set(0, 0, -5.3); scene.add(door);
      scene.userData.door = door;
      const win = E.windowUnit({}); win.position.set(-3.8, 2.9, -5.35); scene.add(win);
      const frame = E.textPlane(p.frameText || 'GIA ĐÌNH', 1.5, 1.0, { bg: '#f2e9d4', fg: '#5a4632', size: 84 });
      frame.position.set(3.6, 3.1, -5.36); scene.add(frame);
      break;
    }
    case 'hallway': {
      E.envRoom(scene, { wall: 0x5e7a8e, floor: 0x4a3a2c, lampOn: p.lights !== false, w: 10, d: 11 });
      const d1 = E.doorUnit({ sign: p.sign1 || null }); d1.position.set(-2.6, 0, -6.3); scene.add(d1);
      const d2 = E.doorUnit({ color: 0x4a5a7a, sign: p.sign2 || null }); d2.position.set(2.6, 0, -6.3); scene.add(d2);
      scene.userData.door = p.doorSide === 'left' ? d1 : d2;
      const runner = E.box(2.2, 0.04, 8.5, 0x8e3a4a, 0.95); runner.position.set(0, 0.02, -2.2); scene.add(runner);
      break;
    }
    case 'bedroom': {
      E.envRoom(scene, { wall: 0x7a86c8, floor: 0x5e4a6e, lampOn: p.lights !== false });
      const bed = E.bedUnit(); bed.position.set(-2.9, 0, -3.6); bed.rotation.y = 0.12; scene.add(bed);
      const win = E.windowUnit({ curtain: 0x4a5a8e }); win.position.set(2.8, 2.9, -5.35); scene.add(win);
      const door = E.doorUnit({}); door.position.set(4.9, 0, -5.3); scene.add(door);
      scene.userData.door = door;
      const poster = E.textPlane(p.poster || '13 ★', 1.35, 0.95, { bg: '#24143d', fg: '#ffd23e', size: 96 });
      poster.position.set(-0.6, 3.6, -5.36); scene.add(poster);
      break;
    }
    case 'classroom': {
      E.envRoom(scene, { wall: 0xa8b49a, floor: 0x8a7355, w: 14, d: 10 });
      const board = E.textPlane(p.board || 'LỚP 11A3', 4.2, 1.7, { bg: '#2e4a3e', fg: '#e8f2e8', size: 110 });
      board.position.set(0, 3.3, -5.85); scene.add(board);
      for (const [x, z] of [[-3.4, -2.6], [0, -2.6], [3.4, -2.6], [-3.4, 0.2], [0, 0.2], [3.4, 0.2], [-3.4, 3.0], [3.4, 3.0]]) {
        const desk = E.deskUnit(); desk.position.set(x, 0, z); scene.add(desk);
      }
      const win = E.windowUnit({ curtain: 0x9ab48e }); win.position.set(-6.85, 3.0, -2.5); win.rotation.y = Math.PI / 2; scene.add(win);
      break;
    }
    case 'school_hall': {
      E.envRoom(scene, { wall: 0xa8a894, floor: 0x7a7d8a, w: 10, d: 12 });
      for (let i = 0; i < 4; i++) {
        const locker = E.box(1.05, 2.7, 0.55, [0x2f7fe0, 0xf2b41f, 0xe85e6e, 0x2fa39a][i], 0.6);
        locker.position.set(-4.6, 1.35, -5 + i * 2.4); scene.add(locker);
        const locker2 = E.box(1.05, 2.7, 0.55, [0x2fa39a, 0xe85e6e, 0xf2b41f, 0x2f7fe0][i], 0.6);
        locker2.position.set(4.6, 1.35, -5 + i * 2.4); scene.add(locker2);
      }
      const door = E.doorUnit({ color: 0x4a6e5a, sign: p.sign || 'LỚP 11A3' }); door.position.set(0, 0, -6.8); scene.add(door);
      scene.userData.door = door;
      break;
    }
    case 'elevator': {
      E.envRoom(scene, { wall: 0x9aa0b4, floor: 0x5a5e6e, w: 8.5, h: 5.2, d: 7 });
      const frame = E.box(3.3, 3.9, 0.3, 0xc8ccd8, 0.45); frame.position.set(0, 1.95, -4.35); scene.add(frame);
      const dl = E.box(1.5, 3.7, 0.14, 0xaab0c2, 0.4); dl.position.set(-0.77, 1.85, -4.18); scene.add(dl);
      const dr = E.box(1.5, 3.7, 0.14, 0xaab0c2, 0.4); dr.position.set(0.77, 1.85, -4.18); scene.add(dr);
      scene.userData.elevL = dl; scene.userData.elevR = dr;
      const disp = E.textPlane(p.floor || '13', 1.1, 0.62, { bg: '#14141c', fg: '#ff5e4a', size: 150 });
      disp.position.set(0, 4.35, -4.32); scene.add(disp);
      scene.userData.floorDisp = disp;
      const panel = E.box(0.55, 1.5, 0.12, 0x8a8fa8, 0.5); panel.position.set(2.5, 1.9, -4.32); scene.add(panel);
      break;
    }
    case 'supermarket': {
      E.envRoom(scene, { wall: 0xd8dce4, floor: 0xb8bcc8, w: 15, h: 6, d: 10 });
      const sign = E.textPlane(p.sign || 'SIÊU THỊ 24H', 3.6, 0.7, { bg: '#2fa39a', fg: '#ffffff', size: 104 });
      sign.position.set(-1.7, 5.05, -5.85); scene.add(sign);
      for (const x of [-4.4, 0, 4.4]) { const sh = E.shelfUnit(); sh.position.set(x, 0, -4.6); scene.add(sh); }
      const counter = E.box(3.6, 1.15, 1.1, 0xe8e2d4, 0.7); counter.position.set(3.9, 0.58, -0.6); scene.add(counter);
      break;
    }
    case 'bus_stop': {
      E.envStreet(scene, { lampsOn: p.lampsOn !== false });
      const pole = new THREE.Mesh(new THREE.CylinderGeometry(0.06, 0.06, 3.4, 10), E.mat(0x8a8fa8, 0.5));
      pole.position.set(-3.4, 1.7, -1.8); pole.castShadow = true; scene.add(pole);
      const sign = E.textPlane(p.sign || 'BẾN XE\nCUỐI TUYẾN', 1.7, 1.05, { bg: '#2f7fe0', fg: '#ffffff', size: 76 });
      sign.position.set(-3.4, 3.15, -1.8); scene.add(sign);
      const bench = E.box(3.0, 0.14, 0.8, 0x8a6a4a, 0.8); bench.position.set(1.8, 0.72, -2.6); scene.add(bench);
      for (const x of [0.6, 3.0]) { const leg = E.box(0.14, 0.72, 0.7, 0x4a4f5a, 0.6); leg.position.set(x, 0.36, -2.6); scene.add(leg); }
      if (p.bus) {
        const bus = new THREE.Group();
        const body = E.rbox(7.6, 2.9, 2.5, 0xf2b41f, 0.22); body.position.y = 2.0; bus.add(body);
        const stripe = E.box(7.65, 0.55, 2.55, 0x2f7fe0, 0.6); stripe.position.y = 1.15; bus.add(stripe);
        for (let i = 0; i < 5; i++) {
          const win = new THREE.Mesh(new THREE.BoxGeometry(1.15, 0.95, 0.06),
            p.busLit ? new THREE.MeshStandardMaterial({ color: 0xffe2a0, emissive: 0xffc45e, emissiveIntensity: 1.1 }) : E.mat(0x1c2447, 0.35));
          win.position.set(-2.9 + i * 1.45, 2.65, 1.28); bus.add(win);
        }
        for (const x of [-2.6, 2.6]) {
          const wheel = new THREE.Mesh(new THREE.CylinderGeometry(0.55, 0.55, 0.35, 24), E.mat(0x1c1c22, 0.9));
          wheel.rotation.x = Math.PI / 2; wheel.position.set(x, 0.55, 1.15); wheel.castShadow = true; bus.add(wheel);
        }
        const dest = E.textPlane(p.busSign || 'TUYẾN 13', 2.2, 0.55, { bg: '#14141c', fg: '#ffb43e', size: 96 });
        dest.position.set(0, 3.72, 1.28); bus.add(dest);
        bus.position.set(p.busX ?? 0, 0, 2.2);
        scene.add(bus); scene.userData.bus = bus;
      }
      break;
    }
    case 'bathroom': {
      E.envRoom(scene, { wall: 0xb8c8cc, floor: 0x8fa4a8, w: 10, d: 8 });
      const mirrorFrame = E.box(3.3, 3.5, 0.16, 0xe8e0cc, 0.6); mirrorFrame.position.set(0, 2.85, -4.85); scene.add(mirrorFrame);
      const mirror = new THREE.Mesh(new THREE.PlaneGeometry(3.0, 3.2),
        new THREE.MeshStandardMaterial({ color: 0xaecdd8, roughness: 0.12, metalness: 0.55 }));
      mirror.position.set(0, 2.85, -4.76); scene.add(mirror);
      const sink = E.rbox(2.2, 0.35, 1.0, 0xffffff, 0.1); sink.position.set(0, 1.05, -4.3); scene.add(sink);
      const cabinet = E.box(2.0, 1.0, 0.85, 0x7a9aa2, 0.8); cabinet.position.set(0, 0.5, -4.35); scene.add(cabinet);
      break;
    }
    case 'house_front': {
      E.envStreet(scene, { lampsOn: true, centerLit: [[-1.7, 3.6, false], [1.7, 3.6, false], [1.7, 1.6, p.lit ? true : false]] });
      if (p.doorGlow) { // v28 cửa hé mở sáng vàng lọt theo beat (101 s18 đoàn
        // tụ): cánh cửa nhà giữa (x=0,z=-7.6, mặt trước z=-5.86) xoay quanh
        // bản lề trái + vệt sáng ấm đổ ra vỉa hè + đèn điểm ấm. Animate ở
        // setTime theo props.doorAt, mở dần rồi giữ (rest->action->stop).
        const hinge = new THREE.Group(); hinge.position.set(-0.475, 0.18, -5.84);
        const panel = E.box(0.95, 1.9, 0.08, 0x7a4a30, 0.8); panel.position.set(0.475, 0.95, 0.02);
        hinge.add(panel);
        const knob = new THREE.Mesh(new THREE.SphereGeometry(0.06, 12, 10), E.mat(0xe8c85e, 0.35));
        knob.position.set(0.82, 0.95, 0.10); hinge.add(knob);
        scene.add(hinge);
        const glowDoor = new THREE.Mesh(new THREE.PlaneGeometry(0.92, 1.88),
          new THREE.MeshBasicMaterial({ color: 0xffc45e, transparent: true, opacity: 0, depthWrite: false }));
        glowDoor.position.set(0, 1.13, -5.83); glowDoor.renderOrder = 1; scene.add(glowDoor);
        const wedge = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 3.6),
          new THREE.MeshBasicMaterial({ color: 0xffbe62, transparent: true, opacity: 0, depthWrite: false }));
        wedge.rotation.x = -Math.PI / 2; wedge.rotation.z = 0.18;
        wedge.position.set(-0.35, 0.20, -4.05); wedge.renderOrder = 1; scene.add(wedge);
        const warm = new THREE.PointLight(0xffbe62, 0, 9, 1.8);
        warm.position.set(0, 1.6, -5.2); scene.add(warm);
        scene.userData.doorGlow = { hinge, glowDoor, wedge, warm };
      }
      if (p.wetJacket) { // v29 áo khoác ướt Nam cầm trên tay sau khi che mưa
        // cho em (101 s18, nối tiếp s17): prop jacket nhỏ, ẩn bảng, theo Nam.
        const wj = E.eventProp({ kind: 'jacket', before: '', after: '' });
        if (wj.userData.sign) wj.userData.sign.visible = false;
        wj.scale.setScalar(0.42); wj.rotation.z = 0.35;
        // v30 giọt nước rơi từ áo ướt: hậu quả mưa còn đọng trên áo Nam cầm
        const drops = [];
        for (let i = 0; i < 6; i++) {
          const d = new THREE.Mesh(new THREE.SphereGeometry(0.09, 10, 8),
            new THREE.MeshBasicMaterial({ color: 0x7fc4ff, transparent: true, opacity: 0.9 }));
          d.scale.y = 1.7; d.position.set(-0.7 + i * 0.28, -0.4, 0.25);
          wj.add(d); drops.push({ d, phase: i / 6 });
        }
        wj.userData.drops = drops;
        scene.add(wj); scene.userData.wetJacket = wj;
      }
      if (p.noNumber) {
        const plate = E.textPlane(' ', 0.8, 0.5, { bg: '#e8e0cc', fg: '#3a2c20' });
        plate.position.set(1.15, 2.35, -5.82); scene.add(plate);
      } else if (p.number) {
        const plate = E.textPlane(p.number, 0.8, 0.5, { bg: '#e8e0cc', fg: '#3a2c20', size: 130 });
        plate.position.set(1.15, 2.35, -5.82); scene.add(plate);
      }
      break;
    }
    default: E.envStreet(scene, {});
  }
  // v2 extras, any env: crowd / weather / dynamic sign board
  if (p.crowd) {
    const cr = E.crowd(p.crowd, { seed: p.crowdSeed ?? 13, y: p.crowdY ?? 0.18,
      xRange: p.crowdX || [-5.5, 5.5], zRange: p.crowdZ || [-4.6, -3.0], edgeLanes: !!p.crowdEdge });
    scene.add(cr); scene.userData.crowd = cr;
  }
  if (p.weather === 'rain') { const r = E.rain(p.rainN || 900); scene.add(r); scene.userData.rain = r; }
  if (p.weather === 'fog') E.applyFog(scene, {});
  if (spec.event) {
    const ev = spec.event.kind==='mirror' ? E.mirrorStage(spec.event) : E.eventProp(spec.event);
    const outdoor = spec.env.startsWith('street') || ['bus_stop','house_front','market','clock_tower','forest'].includes(spec.env);
    ev.position.set(spec.event.x ?? 2.05, spec.event.y ?? (outdoor ? 0.18 : 0), spec.event.z ?? -2.15);
    if (spec.event.scale) ev.scale.setScalar(spec.event.scale);
    scene.add(ev); scene.userData.eventProp = ev;
    scene.userData.eventFocus = [ev.position.x, ev.position.y + 1.35, ev.position.z];
  }
  if (p.priceBoard) {
    const pb = E.priceBoard(p.priceBoard, p.priceW || 1.9, p.priceH || 1.1);
    pb.position.set(p.priceX ?? 2.2, p.priceY ?? 0.18, p.priceZ ?? -2.4);
    if (p.priceRy) pb.rotation.y = p.priceRy;
    scene.add(pb); scene.userData.dynSign = pb.userData.dynSign;
  }
}

// HUD: hook text (top) + subtitle (bottom), drawn on canvas texture plane in front of camera
function makeHud() {
  const c = document.createElement('canvas'); c.width = 1080; c.height = 1920; // v64 native res, no 1.5x upscale blur
  const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; tex.minFilter = THREE.LinearFilter; tex.generateMipmaps = false; // no mip blur on subtitle spaces
  const mesh = new THREE.Mesh(new THREE.PlaneGeometry(1, 1),
    new THREE.MeshBasicMaterial({ map: tex, transparent: true, depthTest: false, depthWrite: false, toneMapped: false })); // v68 HUD luminance constant across per-env exposure
  mesh.renderOrder = 999;
  return { canvas: c, tex, mesh, lastKey: '' };
}
function wrapText(g, text, maxW) {
  const words = text.split(' '); const lines = []; let line = '';
  for (const w of words) {
    if (g.measureText(line + ' ' + w).width > maxW && line) { lines.push(line); line = w; }
    else line = line ? line + ' ' + w : w;
  }
  if (line) lines.push(line);
  return lines;
}
// v65 balanced wrap: DP minimising squared slack (last line discounted),
// heavy penalty for a one-word orphan last line. Greedy wrap left 5/71 cues
// of ep101 with a single orphan word and ragged line lengths.
function wrapBalanced(g, text, maxW) {
  const words = text.split(' '); const n = words.length;
  const w = words.map(x => g.measureText(x).width); const sp = g.measureText(' ').width;
  const lineW = (i, j) => { let s = 0; for (let k = i; k < j; k++) s += w[k]; return s + sp * (j - i - 1); };
  const dp = new Array(n + 1).fill(1e18), nxt = new Array(n + 1).fill(n); dp[n] = 0;
  for (let i = n - 1; i >= 0; i--) for (let j = i + 1; j <= n; j++) {
    const lw = lineW(i, j); if (lw > maxW && j > i + 1) break;
    const slack = Math.max(0, maxW - lw);
    let cost = (j === n ? slack * slack * 0.25 : slack * slack) + dp[j];
    if (j === n && j - i === 1 && i > 0) cost += maxW * maxW * 0.6; // orphan word
    if (cost < dp[i]) { dp[i] = cost; nxt[i] = j; }
  }
  const lines = []; let i = 0;
  while (i < n) { const j = nxt[i]; lines.push(words.slice(i, j).join(' ')); i = j; }
  return lines;
}
function drawHud(hud, hook, subtitle, ruleCard, progress = 0, score = null, fx = null) {
  // v86 (match-cut director): fx.veil is the scene-transition dip drawn
  // UNDER hook/score/subtitle, so the score pill + subtitle stay readable
  // as the match element across the cut; fx.hookK/ruleK fade those cards
  // in/out instead of popping at fixed t thresholds.
  const veil = fx?.veil ?? 0, hookK = fx?.hookK ?? 1, ruleK = fx?.ruleK ?? 1;
  // v87 Shorts-UI safe zone (720x1280 HUD coords): YouTube overlays the
  // top bar (~y<100), the right action rail (like/comment/share, x>~636,
  // y~640-1180) and the bottom title/channel block (y>~1100). HUD text
  // was centred at x=360 with plates to x=704 and subtitle plate bottom
  // y=1111 -- inside the rail/title zones. Everything now centres on
  // CX=324, right edge <=628, subtitle plate bottom <=1075, hook below
  // the top bar. hud.lastGeom exposes the boxes for QC measurement.
  const CX = 324;
  const geom = { cx: CX };
  const g = hud.canvas.getContext('2d');
  // v65 subtitle layout: largest size that fits 2 lines at 648px; a cue that
  // still needs 3 lines at 33px (23/71 cues in ep101, last line at y=1125
  // under the Shorts caption UI) is shown in two halves by cue progress,
  // split near the char midpoint, preferring a punctuation boundary.
  let sub = null;
  if (subtitle) {
    const pick = (text) => {
      for (const size of [38, 36, 34, 33]) {
        g.font = '800 ' + size + 'px system-ui, sans-serif'; try { g.letterSpacing = '1px'; } catch (e) {}
        const lines = wrapBalanced(g, text, 560);
        if (lines.length <= 2) return { size, lines };
      }
      g.font = '800 33px system-ui, sans-serif';
      return { size: 33, lines: wrapBalanced(g, text, 560) };
    };
    const whole = pick(subtitle);
    if (whole.lines.length <= 2) sub = { ...whole, chunk: 0, chunks: 1, text: subtitle, localProg: progress };
    else {
      const words = subtitle.split(' ');
      const total = words.reduce((a, w) => a + w.length + 1, 0);
      let best = 1, bestScore = 1e18, acc = 0;
      for (let i = 1; i < words.length; i++) {
        acc += words[i - 1].length + 1;
        let s = Math.abs(acc - total / 2);
        if (/[.,:;?!]$/.test(words[i - 1])) s -= 14; // prefer clause boundary
        if (s < bestScore) { bestScore = s; best = i; }
      }
      const frac = words.slice(0, best).reduce((a, w) => a + w.length + 1, 0) / total;
      const chunk = progress < frac ? 0 : 1;
      const halves = [words.slice(0, best).join(' '), words.slice(best).join(' ')];
      // v82 typography: both halves share the smaller of their two sizes --
      // picking per half made the font jump 38->33px mid-cue at the flip.
      const size = Math.min(pick(halves[0]).size, pick(halves[1]).size);
      g.font = '800 ' + size + 'px system-ui, sans-serif'; try { g.letterSpacing = '1px'; } catch (e) {}
      const text = halves[chunk];
      sub = { size, lines: wrapBalanced(g, text, 560), chunk, chunks: 2, text,
        localProg: chunk ? (progress - frac) / Math.max(0.05, 1 - frac) : progress / Math.max(0.05, frac) };
    }
    // karaoke weighted by word length, not uniform per word.
    // v82: a speaker label ("Nam:") is not spoken text -- it never takes the
    // karaoke highlight slot, so the first spoken word lights up at cue start.
    const cw = sub.text.split(' ');
    sub.labelWords = (sub.chunk === 0 && /^[^\s:]{1,12}:$/.test(cw[0] || '')) ? 1 : 0;
    const spoken = cw.slice(sub.labelWords);
    const weights = spoken.map(w => w.length + 1);
    const tot = weights.reduce((a, b) => a + b, 0);
    let a2 = 0; sub.cur = cw.length - 1;
    for (let i = 0; i < spoken.length; i++) { a2 += weights[i]; if (sub.localProg * tot < a2) { sub.cur = sub.labelWords + i; break; } }
  }
  const key = hook + '|' + subtitle + '|' + ruleCard + '|' + (sub ? sub.chunk + ':' + sub.cur + ':' + sub.size : '-') + '|' + (score ? score.shown + '/' + score.popK.toFixed(2) : '') + '|' + veil.toFixed(3) + ':' + hookK.toFixed(3) + ':' + ruleK.toFixed(3);
  if (key === hud.lastKey) return;
  hud.lastKey = key;
  g.setTransform(1.5, 0, 0, 1.5, 0, 0); // v64 draw in 720x1280 coords at native 1080x1920
  g.clearRect(0, 0, 720, 1280);
  g.textAlign = 'center'; g.textBaseline = 'middle'; g.lineJoin = 'round'; // round joins: no stroke spikes on stacked VN diacritics
  try { g.letterSpacing = '0px'; } catch (e) {} // v65: was leaking 1px into hook/score when subtitle empty
  if (veil > 0.003) { g.fillStyle = 'rgba(8,6,16,' + veil.toFixed(3) + ')'; g.fillRect(0, 0, 720, 1280); }
  let hookLines = 0;
  // v94 pill safe-area: count hook lines even while it fades so the pill
  // can ride hookK continuously (below) instead of snapping 14px when
  // hookK crosses the draw threshold / the hook string empties.
  if (hook) { g.font = '900 56px system-ui, sans-serif'; hookLines = wrapBalanced(g, hook, 560).length; }
  if (hook && hookK > 0.003) {
    g.save(); g.globalAlpha = hookK;
    g.font = '900 56px system-ui, sans-serif';
    const lines = wrapBalanced(g, hook, 560);
    lines.forEach((ln, i) => {
      const y = 150 + i * 64;
      g.lineWidth = 10; g.strokeStyle = 'rgba(10,8,20,0.92)'; g.strokeText(ln, CX, y);
      g.fillStyle = '#ffd23e'; g.fillText(ln, CX, y);
    });
    g.restore();
    geom.hook = { x0: CX - 280, x1: CX + 280, y0: 150 - 36, y1: 150 + (hookLines - 1) * 64 + 36, lines: hookLines };
  }
  if (score) {
    // Ken 2026-12-15: số điểm phải HIỆN rõ, trực quan — pill điểm luôn trên màn hình,
    // đếm số chạy lên + "+N" bật to rồi bay lên mờ dần đúng lúc được điểm.
    const pop = score.popK; // 0..1 sau thời điểm cộng điểm
    const pillW = 330, pillH = 98, px = CX - pillW / 2;
    // v94: pill glides with the hook fade (152 at rest, +14/line under a
    // full hook) -- was a hard 166<->152 snap at hook on/off.
    const py = 152 + (hookLines > 0 ? (122 + (hookLines - 1) * 54 + 44 - 152) * hookK : 0);
    g.fillStyle = 'rgba(16,12,28,0.88)';
    g.beginPath(); g.roundRect(px, py, pillW, pillH, 37); g.fill();
    g.strokeStyle = '#ffd23e'; g.lineWidth = 4; g.stroke();
    g.font = '800 30px system-ui, sans-serif'; g.fillStyle = '#ffd23e';
    g.fillText(score.label || '⭐ ĐIỂM TỬ TẾ', CX, py + 28);
    g.font = '900 42px system-ui, sans-serif'; g.fillStyle = '#ffffff';
    g.fillText(score.shown + ' / ' + (score.max || 100), CX, py + 70);
    if (score.delta && pop > 0 && pop < 1) {
      // v94: delta rises only 30px from py+178 and fades under the pill;
      // the old 90px rise carried the glyph (half-height ~45 at scale 1.3)
      // up over the pill's score number while still fully opaque.
      const rise = pop * 30, alpha = pop < 0.7 ? 1 : 1 - (pop - 0.7) / 0.3;
      const scale = pop < 0.18 ? 0.6 + (pop / 0.18) * 0.7 : 1.3 - Math.min(0.3, (pop - 0.18) * 0.5);
      const dy = py + 178 - rise;
      geom.delta = { cx: CX, cy: dy, top: dy - 35 * scale, bottom: dy + 35 * scale, alpha };
      g.save(); g.globalAlpha = Math.max(0, alpha);
      g.translate(CX, dy); g.scale(scale, scale);
      g.font = '900 54px system-ui, sans-serif';
      g.lineWidth = 9; g.strokeStyle = 'rgba(10,8,20,0.95)';
      const txt = (score.delta > 0 ? '+' : '') + score.delta;
      g.strokeText(txt, 0, 0);
      g.fillStyle = score.delta > 0 ? '#ffe14d' : '#ff9d8a'; // v64 luma-safe delta colours
      g.fillText(txt, 0, 0);
      g.restore();
    }
    geom.pill = { x0: px, x1: px + pillW, y0: py, y1: py + pillH };
  }
  if (ruleCard && ruleK > 0.003) {
    g.save(); g.globalAlpha = ruleK;
    g.translate(0, (1 - ruleK) * 14); // settles up into place, rest->action->stop
    g.font = '800 36px system-ui, sans-serif';
    const lines = wrapBalanced(g, ruleCard, 520);
    const bh = lines.length * 48 + 40;
    g.fillStyle = 'rgba(16,12,28,0.88)';
    g.beginPath(); g.roundRect(CX - 288, 395 - bh / 2, 576, bh, 26); g.fill();
    g.strokeStyle = '#ffd23e'; g.lineWidth = 4; g.stroke();
    lines.forEach((ln, i) => {
      g.fillStyle = '#ffffff';
      g.fillText(ln, CX, 395 + (i - (lines.length - 1) / 2) * 48);
    });
    g.restore();
    geom.rule = { x0: CX - 288, x1: CX + 288, y0: 395 - bh / 2, y1: 395 + bh / 2, lines: lines.length };
  }
  if (sub) {
    g.font = '800 ' + sub.size + 'px system-ui, sans-serif'; try { g.letterSpacing = '1px'; } catch (e) {}
    const lines = sub.lines, lineH = 54; // 54px: stacked VN diacritics (ế/ộ) clear the line above
    const firstY = 965 - (lines.length - 1) * lineH; // 111+: plate bottom 998 = 78% height // bottom-anchored: last line fixed above Shorts UI, eye stops jumping cue to cue
    // v82 typography (phone glance): plate width quantised to 32px steps so
    // it stops breathing a few px every cue, hairline border separates it
    // from bright shirts/sky, chunk dots warn a second half is coming.
    const spaceW = g.measureText(' ').width;
    const lineWords = lines.map(ln => ln.split(' '));
    const lineTotals = lineWords.map(ws => ws.reduce((a, w) => a + g.measureText(w).width, 0) + spaceW * (ws.length - 1));
    const maxW = Math.max(...lineTotals);
    const plateW = Math.min(600, Math.max(384, Math.ceil((maxW + 44) / 32) * 32));
    const plateY = firstY - 33, plateH = (lines.length - 1) * lineH + 66;
    g.fillStyle = 'rgba(10,8,18,0.52)'; // soft plate: white text alone washed out on bright sky/shirts
    g.beginPath(); g.roundRect(CX - plateW / 2, plateY, plateW, plateH, 20); g.fill();
    g.strokeStyle = 'rgba(255,255,255,0.16)'; g.lineWidth = 1.5; g.stroke();
    if (sub.chunks > 1) for (let d = 0; d < 2; d++) {
      g.beginPath(); g.arc(CX + plateW / 2 - 30 + d * 16, plateY + 16, 4, 0, Math.PI * 2);
      g.fillStyle = d === sub.chunk ? '#ffd23e' : 'rgba(255,255,255,0.35)'; g.fill();
    }
    // Per-word draw: spoken-and-past words dim warm, upcoming stay white,
    // current word yellow on a dark-gold chip, speaker label cyan -- the
    // eye re-finds its place after a glance at the faces. Whole-line draw
    // left past/future identical and dialogue indistinguishable from narration.
    let wi = 0;
    lines.forEach((ln, li) => {
      const lw = lineWords[li];
      const y = firstY + li * lineH;
      let x = CX - lineTotals[li] / 2;
      g.textAlign = 'left'; g.lineWidth = 6; g.strokeStyle = 'rgba(8,6,16,0.95)';
      lw.forEach((w, k) => {
        const ww = g.measureText(w).width, idx = wi + k;
        if (idx === sub.cur) {
          g.fillStyle = 'rgba(92,62,0,0.60)';
          g.beginPath(); g.roundRect(x - 6, y - sub.size * 0.62, ww + 12, sub.size * 1.24, 9); g.fill();
        }
        g.strokeText(w, x, y);
        g.fillStyle = idx < sub.labelWords ? '#8fe3ff'
          : idx === sub.cur ? '#ffd23e' // v64 yellow survives chroma subsampling, red bled
          : idx < sub.cur ? '#d8d2c4' : '#ffffff';
        g.fillText(w, x, y);
        x += ww + spaceW;
      });
      g.textAlign = 'center';
      wi += lw.length;
    });
    try { g.letterSpacing = '0px'; } catch (e) {}
    geom.sub = { x0: CX - plateW / 2, x1: CX + plateW / 2, y0: plateY, y1: plateY + plateH, size: sub.size, lines: lines.length, chunks: sub.chunks };
  }
  hud.lastGeom = geom;
  hud.tex.needsUpdate = true;
}

// ---- v2 shot-list: 1-2s cuts inside a scene (rotoichoi pacing) ----
// scene.shots[]: {at|at_frac, dur|dur_frac, preset, target(who|index), focus[x,y,z],
//                 camera{from,to,look}, expr{who:expr}, punch:true}
// scene.autoShots:true -> auto pattern wide/medium/close_face/low_angle/close_face...
function shotList(spec, dur) {
  if (spec.shots?.length) {
    let acc = 0;
    const shots = spec.shots.map(sh => {
      const start = sh.at ?? (sh.at_frac !== undefined ? sh.at_frac * dur : acc);
      const len = sh.dur ?? (sh.dur_frac !== undefined ? sh.dur_frac * dur : Math.max(0.6, dur / spec.shots.length));
      acc = start + len;
      // v67 breath-cut: close inserts punch in like autoShots (explicit shots never set punch)
      const punch = sh.punch ?? ['close_face', 'close_prop'].includes(sh.preset);
      return { ...sh, start, len, punch };
    });
    // v67 breath-cut: fixed 0.50/0.55 cuts landed mid-sentence (mean 0.79s from the
    // nearest subtitle boundary in ep101). Snap each interior cut to the nearest
    // subtitle boundary (the narration's breath), 0.12s early so the new framing
    // has settled when the line starts; clamp so neither shot starves.
    const bounds = (spec.subtitles || []).map(s => s.at).filter(a => a > 0.05 && a < 0.92);
    for (let i = 1; i < shots.length; i++) {
      const frac = shots[i].start / dur;
      if (!bounds.length || frac < 0.2 || frac > 0.85) continue;
      const near = bounds.reduce((a, b) => Math.abs(b - frac) < Math.abs(a - frac) ? b : a);
      if (Math.abs(near - frac) > 0.25) continue;
      const end = shots[i].start + shots[i].len;
      const start = Math.min(Math.max(near * dur - 0.12, dur * 0.30), dur * 0.72);
      if (start - shots[i - 1].start < 1.2 || end - start < 1.0) continue;
      shots[i - 1].len = start - shots[i - 1].start;
      shots[i].start = start;
      shots[i].len = end - start;
    }
    return shots;
  }
  if (spec.autoShots) {
    // Ken QC: narration change must be SEEN -> close_prop at shot 2 and mid-scene, faces in between
    const pattern = spec.event
      ? ['wide','close_prop','medium','close_prop','close_face','medium','close_prop','over_shoulder','close_prop','medium']
      : ['wide', 'medium', 'close_face', 'medium', 'low_angle', 'close_face', 'medium', 'high_angle'];
    const n = Math.max(2, Math.round(dur / (spec.shotLen || 1.6)));
    return Array.from({ length: n }, (_, i) => ({
      preset: pattern[i % pattern.length], target: i % 2, start: (dur / n) * i, len: dur / n,
      punch: ['close_face','close_prop'].includes(pattern[i % pattern.length]),
    }));
  }
  return null;
}
function shotCamera(shot, st, chars, spec) {
  if (shot.camera) {
    const c = shot.camera, from = c.from, to = c.to || from;
    return { pos: [lerp(from[0], to[0], ease(st)), lerp(from[1], to[1], ease(st)), lerp(from[2], to[2], ease(st))],
             look: c.look || [0, 1.75, -2.2] };
  }
  const tgt = typeof shot.target === 'string'
    ? (chars.find(c => c.spec.who === shot.target) || chars[0])
    : (chars[shot.target ?? 0] || chars[0]);
  const tx = tgt ? tgt.ch.position.x : 0, ty = tgt ? tgt.ch.position.y : 0, tz = tgt ? tgt.ch.position.z : -1.6;
  const dolly = 0.35 * ease(st); // v67: breath push-in, eased so it settles instead of stopping dead at the cut (was 0.10 linear, ~1% of frame = invisible)
  switch (shot.preset || 'medium') {
    case 'wide': return { pos: [tx * 0.25, 2.15, tz + 9.5 - dolly], look: [tx * 0.45, 1.62, tz] };
    case 'close_face': return { pos: [tx + 0.55, ty + 2.25, tz + 4.9 - dolly * 0.5], look: [tx, ty + 1.85, tz] };
    case 'low_angle': return { pos: [tx + 1.3, 0.65, tz + 4.8 - dolly], look: [tx, ty + 2.3, tz] };
    case 'high_angle': return { pos: [tx + 0.8, 6.4, tz + 5.6 - dolly], look: [tx, 1.1, tz] };
    case 'over_shoulder': {
      const other = chars.find(c => c !== tgt) || tgt;
      const ox = other.ch.position.x, oz = other.ch.position.z;
      return { pos: [ox + (tx - ox) * 0.18, ty + 2.55, oz + 1.5], look: [tx, ty + 2.1, tz] };
    }
    case 'close_prop': { // two-shot insert: actor + hands + prop all in frame (v5, no crop)
      const f = shot.focus || spec.eventFocus || (spec.event ? [spec.event.x ?? 2.05, 1.5, spec.event.z ?? -2.15] : null) || spec.props?.propFocus || [2.2, 1.7, -2.4];
      const mx = (f[0] + tx) / 2, mz = Math.max(f[2], tz);
      return { pos: [mx, 2.1, mz + 8.9 - dolly * 0.6], look: [mx, 1.62, mz - 0.4] };
    }
    default: return { pos: [tx * 0.45, 2.1, tz + 8.8 - dolly], look: [tx * 0.6, 1.62, tz] }; // medium: cast+prop both in frame
  }
}

export class EpisodePlayer {
  constructor(canvas) {
    this.renderer = makeRenderer(canvas);
    this.camera = new THREE.PerspectiveCamera(46, 720 / 1280, 0.1, 140);
    this.hud = makeHud();
    this.scenes = []; this.durations = []; this.total = 0;
  }
  load(ep, durations) {
    this.ep = ep; this.durations = durations;
    this.total = durations.reduce((a, b) => a + b, 0);
    this.scenes = ep.scenes.map(spec => {
      const scene = new THREE.Scene();
      buildEnv(scene, spec);
      const chars = (spec.chars || []).map(cs => {
        const ch = buildCharacter(cs.who, cs.expr || 'smile', { job: cs.job, palette: cs.palette });
        ch.position.set(cs.x ?? 0, cs.y ?? (spec.env.startsWith('street') || ['bus_stop', 'house_front', 'market', 'clock_tower'].includes(spec.env) ? 0.18 : 0), cs.z ?? -1.6);
        ch.rotation.y = cs.ry ?? 0;
        if (cs.scale) ch.scale.setScalar(cs.scale);
        if (cs.phone) {
          const ph = E.phoneProp();
          ph.position.set(0.42, 1.28, 0.48); ph.rotation.x = -0.35;
          ch.add(ph);
        }
        if (spec.props?.weather === 'rain') {
          // v85 (wet-reflection director): cast stood in night rain with
          // bone-dry matte hair/clothes/skin. Wet fabric/hair reads darker
          // and glossier; the face texture keeps its colour but takes a
          // sheen; droplet beads sit on hair/fringe/cheeks and one drip
          // falls from the chin on a loop (animated in setTime).
          ch.traverse(o => {
            const mt = o.material;
            const glowing = mt?.emissive && mt.emissiveIntensity > 0.05 &&
              (mt.emissive.r + mt.emissive.g + mt.emissive.b) > 0.01; // default emissiveIntensity is 1 with black emissive
            if (mt && mt.isMeshStandardMaterial && !glowing) {
              o.material = mt.clone();
              if (!o.material.map) o.material.color.multiplyScalar(0.84);
              o.material.roughness = Math.min(o.material.roughness, o.material.map ? 0.42 : 0.34);
            }
          });
          const beadMat = new THREE.MeshBasicMaterial({ color: 0xbfe0f5, transparent: true, opacity: 0.85 });
          const beadSpots = [[-0.28, 0.84, 0.18], [0.05, 0.88, 0.05], [0.30, 0.82, 0.22],
            [-0.38, 0.62, 0.30], [0.38, 0.60, 0.28], [-0.15, 0.66, 0.40], [0.18, 0.64, 0.40],
            [-0.30, 0.24, 0.39], [0.31, 0.20, 0.39], [0.0, 0.80, 0.34]];
          for (const [bx, by, bz] of beadSpots) {
            const bead = new THREE.Mesh(new THREE.SphereGeometry(0.022, 8, 6), beadMat);
            bead.scale.y = 1.35; bead.position.set(bx, by, bz); bead.name = 'wetBead';
            ch.userData.headG.add(bead);
          }
          const drip = new THREE.Mesh(new THREE.SphereGeometry(0.028, 8, 6), beadMat.clone());
          drip.scale.y = 1.7; drip.position.set(0.16, 0.0, 0.34); drip.name = 'wetDrip';
          ch.userData.headG.add(drip);
          (scene.userData.wetDrips ??= []).push({ d: drip, phase: ((scene.userData.wetDrips?.length || 0) * 0.37) % 1 });
        }
        scene.add(ch);
        const groundY = (spec.env.startsWith('street') || ['bus_stop', 'house_front', 'market', 'clock_tower'].includes(spec.env)) ? 0.18 : 0;
        return { ch, spec: cs, x0: ch.position.x, z0: ch.position.z, ry0: ch.rotation.y, groundY };
      });
      E.buildDetail(scene, spec);
      return { spec, scene, chars };
    });
  }
  setTime(T) {
    let acc = 0, idx = 0;
    while (idx < this.durations.length - 1 && T >= acc + this.durations[idx]) { acc += this.durations[idx]; idx++; }
    const dur = this.durations[idx] || 1;
    const lt = Math.min(T - acc, dur);
    const t = clamp01(lt / dur);
    const { spec, scene, chars } = this.scenes[idx];
    // v68 OLED/contrast: per-env exposure (was one 1.45 for all: night scenes
    // mean 78-82/p50 58-68 crushed on OLED, classroom clipped 3.78%,
    // supermarket mean 148.9 washed). Night lifted, bright interiors pulled
    // back; street_day already balanced stays. spec.exposure overrides.
    const ENV_EXPOSURE = { street_night: 1.62, bus_stop: 1.62, house_front: 1.62,
      classroom: 1.32, supermarket: 1.30, living_room: 1.36, bedroom: 1.38,
      market: 1.40, street_day: 1.45 };
    const targetExposure = spec.exposure ?? ENV_EXPOSURE[spec.env] ?? 1.45;
    // v86: exposure used to jump in one frame at the scene cut (night 1.62
    // -> classroom 1.32 etc.), a luminance pop on top of the framing jump.
    // Ramp from the previous scene's exposure over the first 0.40s.
    const prevSpec = idx > 0 ? this.scenes[idx - 1].spec : null;
    const prevExposure = prevSpec ? (prevSpec.exposure ?? ENV_EXPOSURE[prevSpec.env] ?? 1.45) : targetExposure;
    this.renderer.toneMappingExposure = lerp(prevExposure, targetExposure, ease(clamp01(lt / 0.40)));
    // camera: shot-list (v2) or legacy single move
    // v95: shotCamera reads the target's CURRENT position, but this block
    // ran BEFORE the characters were posed for time T -- so the camera
    // tracked where the target stood on the PREVIOUS setTime call. In a
    // sequential render that is a 1-frame lag (measured up to 0.021u at
    // 30fps); scrubbing straight to T (QC stills, seeks) framed up to
    // 0.96u away from the sequential frame, i.e. the same T gave different
    // pictures depending on history. Fix: choose the shot + apply its
    // expr now (poseCharacter below needs the expr), but position the
    // camera in applyCamera() AFTER the cast is posed, so the frame is a
    // pure function of T.
    const shots = shotList(spec, dur);
    let activeShot = null;
    if (shots) {
      activeShot = shots.filter(s => lt >= s.start).pop() || shots[0];
      // v98: shot expr is no longer applied as a setExpr side effect here
      // (it never reverted on scrub-back and its fade timed from first
      // observation); poseCast resolves the authored expr timeline.
    }
    const applyCamera = () => {
    if (shots) {
      const st = clamp01((lt - activeShot.start) / Math.max(0.1, activeShot.len));
      const { pos, look } = shotCamera(activeShot, st, chars, spec);
      this.camera.position.set(pos[0], pos[1], pos[2]);
      this.camera.lookAt(look[0], look[1], look[2]);
      // v67: punch envelope in AND out (was in-only, snapping 42->46 at the next shot)
      const punchK = activeShot.punch
        ? Math.min(ease(clamp01((lt - activeShot.start) / 0.22)),
                   ease(clamp01((activeShot.start + activeShot.len - lt) / 0.35)))
        : 0;
      const targetFov = lerp(46, 42, punchK);
      if (Math.abs(this.camera.fov - targetFov) > 0.01) { this.camera.fov = targetFov; this.camera.updateProjectionMatrix(); }
    } else {
      if (this.camera.fov !== 46) { this.camera.fov = 46; this.camera.updateProjectionMatrix(); }
      const cam = spec.camera || {};
      const from = cam.from || [0, 2.7, 9.5], to = cam.to || from;
      const lookFrom = cam.lookFrom || cam.look || [0, 1.75, -2.2];
      const lookTo = cam.lookTo || cam.look || lookFrom;
      const ct = ease(t);
      this.camera.position.set(lerp(from[0], to[0], ct), lerp(from[1], to[1], ct), lerp(from[2], to[2], ct));
      this.camera.lookAt(lerp(lookFrom[0], lookTo[0], ct), lerp(lookFrom[1], lookTo[1], ct), lerp(lookFrom[2], lookTo[2], ct));
    }
    if (spec.handheld === true) { // opt-in only, very slow tiny drift (Ken: camera ổn định)
      this.camera.position.x += Math.sin(lt*0.5)*0.007; // ~15% of old handheld
      this.camera.position.y += Math.sin(lt*0.42+1.3)*0.005;
    }
    if (spec.shake && t > (spec.shakeAt ?? 0.7)) { // damped impact, decays fast, low freq
      const dt = lt - (spec.shakeAt ?? 0.7) * dur;
      const s = Math.min(0.02, spec.shake) * Math.exp(-dt * 3.5) * Math.sin(dt * 22);
      this.camera.position.x += s; this.camera.position.y += s * 0.6;
    }
    };
    // v80: subtitle cue currently on screen, handed to the talk mouth so
    // its pulses track the cue's words/punctuation instead of a free
    // phrase cycle (visual only; audio untouched).
    let talkCue = null;
    if (spec.subtitles?.length) {
      const cueIdx = spec.subtitles.reduce((acc, c, i) => (t >= c.at ? i : acc), -1);
      if (cueIdx >= 0) {
        const cue = spec.subtitles[cueIdx];
        const cueEnd = spec.subtitles[cueIdx + 1]?.at ?? 0.94;
        const wordsArr = cue.text.trim().split(/\s+/);
        const breaks = [];
        wordsArr.forEach((w, i) => {
          if (/[.!?…]$/.test(w)) breaks.push([i, 1]);
          else if (/[,;:]$/.test(w)) breaks.push([i, 0.6]);
        });
        talkCue = { local: (t - cue.at) * dur, dur: (cueEnd - cue.at) * dur,
                    words: wordsArr.length, breaks, idx: cueIdx };
      }
    }
    // characters: movement here, articulation/expression in poseCharacter (character.js)
    // v96: two passes. Pass 1 puts EVERY character's root at time T;
    // pass 2 computes eyelines and poses. In one pass, a character whose
    // lookAtWho partner sat later in the list read the partner's position
    // from the PREVIOUS setTime call (same family as the v95 camera lag):
    // measured over 180 samples, scrub-straight vs sequential eyelines
    // differed in 118 head/torso fields, up to 1.224 rad, and calling the
    // same T twice changed 65 fields -- the gaze was a function of scrub
    // history, not of T, and in a sequential render it trailed a moving
    // partner by one frame.
    const rootPosed = chars.map(({ ch, spec: cs, x0, z0, ry0, groundY }, ci) => {
      const u = ch.userData;
      // v20: sequential action timeline cs.actions[] — nhân vật làm từng việc theo lời kể
      // (đi tới -> cầm/trao -> quay -> phản ứng), vị trí tích lũy qua các đoạn walk/run.
      let seg = null, baseX = x0, baseZ = z0, baseRy = ry0;
      // v92: shortest-angle facing blend (see walk branch below).
      const angNorm = a => { while (a > Math.PI) a -= Math.PI * 2;
        while (a < -Math.PI) a += Math.PI * 2; return a; };
      const angLerp = (a, b, k) => a + angNorm(b - a) * k;
      if (cs.actions?.length) {
        for (const a of cs.actions) {
          if (t >= (a.at ?? 0)) {
            if (seg && ['walk','run','sneak','march'].includes(seg.action)) {
              // v92: no endRy = keep facing the travel direction, do not
              // snap back to the pre-walk facing when the next seg starts.
              const wdx = (seg.toX ?? baseX) - baseX, wdz = (seg.toZ ?? baseZ) - baseZ;
              baseRy = seg.endRy ?? ((wdx || wdz) ? Math.atan2(wdx, wdz) : baseRy);
              baseX = seg.toX ?? baseX; baseZ = seg.toZ ?? baseZ;
            } else if (seg?.action === 'turn') baseRy = seg.toRy ?? baseRy;
            else if (seg?.endRy !== undefined) baseRy = seg.endRy;
            seg = a;
          }
        }
      }
      const act = seg?.action || cs.action || 'idle';
      const at = seg ? (seg.at ?? 0) : (cs.at ?? 0), span = seg ? (seg.span ?? 0.3) : (cs.span ?? (1 - at));
      const lt2 = clamp01((t - at) / span);
      const ph = actionPhase(lt2, (act === 'idle' || act === 'none') && !!spec.event?.effect);
      const moveK = ease(ph.q); // translation only during action, still before/after
      ch.position.x = baseX; ch.position.z = baseZ; ch.rotation.y = baseRy;
      resetPose(ch);
      // v98: exprAt resolved purely in poseCast (see exprTimeline).
      let gaitDist, gaitTotal; // v91: quãng đường thật đã đi (đơn vị local) cho pha bước
      if (['walk','run','sneak','march'].includes(act)) {
        const dx = ((seg?.toX ?? cs.toX) ?? baseX) - baseX, dz = ((seg?.toZ ?? cs.toZ) ?? baseZ) - baseZ;
        gaitTotal = Math.hypot(dx, dz) / (cs.scale ?? 1);
        gaitDist = gaitTotal * moveK;
        ch.position.x = baseX + dx * moveK; ch.position.z = baseZ + dz * moveK;
        // v92: facing used to SNAP baseRy -> travel yaw in one frame when
        // the action phase began (up to 1.42 rad in ep101) and snap again
        // travel -> endRy at q=1 (up to 2.33 rad, s04 Nam: profile to
        // facing back-left between two frames). Now the body turns into
        // the travel direction over a real-time window scaled by the turn
        // angle (translation ease is slowest exactly then, so the feet
        // barely travel while turning) and turns out to endRy over the
        // arrival window, shortest angle both ways. At seg start facing
        // is exactly baseRy and by seg end exactly endRy, so seg
        // boundaries and the eyeline (from rotation.y below) stay continuous.
        if (dx || dz) {
          const travelYaw = Math.atan2(dx, dz);
          const endYaw = (seg?.endRy ?? cs.endRy) ?? travelYaw;
          const segDur = Math.max(0.1, span * dur);
          const qTotal = segDur * (ph.actionEnd - ph.start);
          const elapsed = lt2 * segDur;
          const qStart = ph.start * segDur, qEnd = ph.actionEnd * segDur;
          // Turn-in starts at seg start (mostly during anticipation, feet
          // still planted) and turn-out finishes in settle after arrival,
          // so neither turn has to happen while translating sideways.
          const turnDur = dAng => Math.min(1.15,
            Math.max(0.3, 0.3 + 0.55 * Math.abs(dAng) / (Math.PI / 2)));
          const dIn = Math.min(turnDur(angNorm(travelYaw - baseRy)), qStart + 0.45 * qTotal);
          const dOut = Math.min(turnDur(angNorm(endYaw - travelYaw)),
            0.45 * qTotal + (segDur - qEnd) / 0.55);
          const smoother = k => { k = clamp01(k); return k * k * k * (k * (k * 6 - 15) + 10); };
          const yawIn = angLerp(baseRy, travelYaw, smoother(elapsed / dIn));
          ch.rotation.y = angLerp(yawIn, endYaw,
            smoother((elapsed - (qEnd - 0.45 * dOut)) / dOut));
        }
      } else if (act === 'back_away') {
        ch.position.z = baseZ + ((seg?.dist ?? cs.dist) ?? 1.6) * moveK;
      } else if (act === 'turn') {
        // v92: shortest angle (a >180deg authored turn spun the long way).
        ch.rotation.y = angLerp(baseRy, (seg?.toRy ?? cs.toRy) ?? Math.PI, moveK);
      } else if (act === 'sit') {
        ch.position.y = (cs.y ?? ch.position.y);
      }
      ch.visible = act === 'appear' ? t >= at : act === 'vanish' ? t < (cs.vanishAt ?? 0.92) : true;
      return { ch, cs, ci, groundY, u, seg, act, at, span, lt2, ph, gaitDist, gaitTotal };
    });
    // v96: event-prop placement extracted so it can run between two
    // pose passes (see poseCast sequencing below). Pure in T given the
    // posed hands: follow/follow2 from roots, grip anchor from hands.
    const placeEventProp = () => {
      const ud = scene.userData;
      if (ud.eventProp) {
        // v22 prop ownership: prop đi theo chủ (áo khoác/giỏ/bát/ví), sign giữ nguyên chỗ đọc
        const fw = spec.event?.followWho;
        if (fw) {
          const owner = chars.find(c => c.spec.who === fw);
          if (owner) {
            const dx = owner.ch.position.x - owner.x0, dz = owner.ch.position.z - owner.z0;
            const bx = spec.event.x ?? 2.05, bz = spec.event.z ?? -2.15;
            let px = bx + dx, pz = bz + dz;
            const f2 = spec.event.follow2; // v32 trao prop: chủ 1 -> chủ 2, blend 0.14
            if (f2 && t >= (f2.at ?? 0.7)) {
              const o2 = chars.find(c => c.spec.who === f2.who);
              if (o2) {
                const rawK = clamp01((t - (f2.at ?? 0.7)) / 0.14);
                const k = ease(rawK);
                px = px + ((spec.event.x2 ?? bx) + (o2.ch.position.x - o2.x0) - px) * k;
                pz = pz + ((spec.event.z2 ?? bz) + (o2.ch.position.z - o2.z0) - pz) * k;
                // v36 trao nhận có trọng lượng: nâng cung nhẹ giữa đường, lún xuống khi tay nhận đỡ
                ud.eventProp.position.y = (spec.event.y ?? 0) + Math.sin(rawK * Math.PI) * 0.10
                  - Math.sin(Math.min(1, Math.max(0, (rawK - 0.75) / 0.25)) * Math.PI) * 0.05;
              }
            }
            // v70 hand anchor: prop cầm tay (bát/ví/giỏ) neo vào đúng bàn tay
            // thay vì offset cố định theo chủ — đo v69 tay cách tâm prop
            // 0,85–1,12 vì thân quay theo eyeline/walk mà prop không quay theo.
            const gripKind = owner.spec.grip;
            const handWp = h => { h.updateWorldMatrix(true, false);
              const e = h.matrixWorld.elements; return [e[12], e[13], e[14]]; };
            const anchorFor = (o, g) => {
              const u = o.ch.userData, L = handWp(u.handL), R = handWp(u.handR);
              if (g === 'wallet') return [R[0], R[1] - 0.42, R[2]]; // ví nằm trên lòng tay phải
              if (g === 'basket') return [L[0], L[1] - 0.88, L[2]]; // giỏ treo dưới tay nắm quai
              return [(L[0] + R[0]) / 2, (L[1] + R[1]) / 2 - 0.05, (L[2] + R[2]) / 2]; // bát đỡ trên hai lòng tay
            };
            let py = spec.event.y ?? 0;
            if (['tray', 'tray_stoop', 'wallet', 'basket'].includes(gripKind)) {
              [px, py, pz] = anchorFor(owner, gripKind);
              if (f2 && t >= (f2.at ?? 0.7)) { // trao bát: neo trượt tay mẹ -> tay Nam
                const o2 = chars.find(c => c.spec.who === f2.who);
                if (o2) { const rawK = clamp01((t - (f2.at ?? 0.7)) / 0.14), k = ease(rawK);
                  const a2 = anchorFor(o2, 'tray');
                  px += (a2[0] - px) * k; pz += (a2[2] - pz) * k;
                  py += (a2[1] - py) * k + Math.sin(rawK * Math.PI) * 0.10
                    - Math.sin(Math.min(1, Math.max(0, (rawK - 0.75) / 0.25)) * Math.PI) * 0.05; }
              }
              ud.eventProp.position.y = py;
            }
            ud.eventProp.position.x = px; ud.eventProp.position.z = pz;
            const sg = ud.eventProp.userData.sign;
            if (sg) { sg.position.x = (spec.event.signX || 0) - (px - bx) / (spec.event.scale || 1); // v32 sign đứng yên khi prop trao tay
              sg.position.y = 3.45 + (spec.event.signDy || 0) - (py - (spec.event.y ?? 0)) / (spec.event.scale || 1); } // v70 sign không trôi theo tay
          }
        }
        ud.eventProp.userData.animateEvent(t, lt);
      }
    };
    // v96 pass 2: every root is at T now, so partner eyelines read T.
    // v98 expression timeline: authored events (base, shot expr, action
    // seg expr, exprAt->expr2) each persist until the next event; the
    // current expression, previous expression and change time are pure
    // functions of lt, so fade/thought-blink no longer depend on which
    // setTime calls happened before (scrub vs sequential vs chunk restart).
    const exprTimeline = (cs) => {
      const ev = [{ at: 0, expr: cs.expr || 'smile', pri: 0 }];
      if (shots) for (const sh of shots) if (sh.expr && sh.expr[cs.who])
        ev.push({ at: sh.start, expr: sh.expr[cs.who], pri: 1 });
      for (const a of (cs.actions || [])) if (a.expr)
        ev.push({ at: (a.at ?? 0) * dur, expr: a.expr, pri: 2 });
      if (cs.exprAt && cs.expr2) ev.push({ at: cs.exprAt * dur, expr: cs.expr2, pri: 3 });
      ev.sort((x, y) => x.at - y.at || x.pri - y.pri);
      let cur = ev[0], prev = ev[0];
      for (const e of ev) { if (e.at <= lt + 1e-9) { if (e.expr !== cur.expr) prev = cur; cur = e; } }
      return { expr: cur.expr, prevExpr: prev.expr, changeT: cur.at };
    };
    const poseCast = () => rootPosed.forEach(({ ch, cs, ci, groundY, u, seg, act, at, span, lt2, ph, gaitDist, gaitTotal }) => {
      // head look-at event prop
      let lookYaw, lookPitch;
      // v69 eyeline: yaw đầy đủ (không kẹp 0.72 ở đây — character.js chia
      // thân/đầu/iris), pitch theo tầm mắt thật theo scale, look2 chuyển
      // mục tiêu mượt 0.35s thay vì snap một khung.
      const evPos = ud0 => ud0?.eventProp
        ? [ud0.eventProp.position.x, (spec.event?.y ?? 0.8) + 0.35, ud0.eventProp.position.z] : null;
      const focusFor = who => {
        const partner = who && who !== 'event'
          ? chars.find(c => c.spec.who === who) : null;
        if (partner) {
          const ps = partner.spec;
          const fallSeg = (ps.actions || []).find(a => a.action === 'fall');
          const py = (fallSeg && t >= fallSeg.at + fallSeg.span * 0.5) ? 0.45 // đã nằm sàn
            : (partner.ch.position.y || 0) + 1.85 * (ps.scale ?? 1); // v38 tầm mắt partner
          return [partner.ch.position.x, py, partner.ch.position.z];
        }
        return who === 'event' ? (evPos(scene.userData) || spec.eventFocus)
          : spec.eventFocus || (spec.event ? [spec.event.x ?? 2.05, 1.5, spec.event.z ?? -2.15] : null);
      };
      const yawPitchFor = focus => {
        if (!focus) return null;
        const dx = focus[0] - ch.position.x, dz = focus[2] - ch.position.z;
        let yaw = Math.atan2(dx, dz) - ch.rotation.y;
        while (yaw > Math.PI) yaw -= Math.PI * 2;
        while (yaw < -Math.PI) yaw += Math.PI * 2;
        const eyeY = (ch.position.y || 0) + 1.98 * (cs.scale ?? 1); // v69 mắt thật, không hằng 2.3
        return [yaw, Math.atan2(eyeY - focus[1], Math.max(0.25, Math.hypot(dx, dz)))];
      };
      if (cs.lookAtEvent !== false) {
        let yp = yawPitchFor(focusFor(cs.lookAtWho));
        if (cs.look2 && t >= cs.look2.at) {
          const yp2 = yawPitchFor(focusFor(cs.look2.who));
          if (yp && yp2) { // saccade mượt: mắt dẫn, đầu theo trong 0.35s
            const q = clamp01((t - cs.look2.at) * dur / 0.35);
            const e = q * q * (3 - 2 * q);
            let dy = yp2[0] - yp[0];
            while (dy > Math.PI) dy -= Math.PI * 2;
            while (dy < -Math.PI) dy += Math.PI * 2;
            yp = [yp[0] + dy * e, yp[1] + (yp2[1] - yp[1]) * e];
          } else yp = yp2 || yp;
        }
        if (yp) { lookYaw = yp[0]; lookPitch = yp[1]; }
      }
      poseCharacter(ch, {
        action: act, hold: seg?.hold ?? cs.hold, lt, t, lt2, seed: ci + 1, lead: ci === 0,
        expr: exprTimeline(cs).expr, exprMeta: exprTimeline(cs),
        talk: !!(seg?.talk ?? cs.talk), talkCue, lookYaw, lookPitch,
        // v70: ôm em bé phải là grip carry (cẳng tay đỡ dưới em), không phải
        // hug vòng tay ngang đầu người lớn — đo v69 tay Linh y1,87, em ở y~1,1.
        grip: (seg && 'grip' in seg ? seg.grip : cs.grip)
          || (act === 'hug' && cs.who !== 'emBe' && chars.some(c => c.spec.who === 'emBe') ? 'carry' : undefined),
        wind: (spec.props?.wind ?? (spec.props?.weather === 'rain' ? -1 : 0)) * (0.45 + 0.85 * E.windGust(lt)), // v72 gust bursts+lulls, same envelope as rain slant
        lookWeight: cs.lookWeight, eventEffect: spec.event?.effect,
        actionDur: Math.max(0.8, span * dur * (ph.actionEnd - ph.start)), gaitDist, gaitTotal,
      });
      // v27 contact shadow ở lại mặt đất: nhân vật được bế/ngồi cao thì bóng
      // nhỏ + nhạt dần theo độ cao, không bay theo người.
      // v97: blob derives from the scene's real shadow rig (envs
      // placeContactShadow) — direction away from the dominant light,
      // penumbra stretch/fade from light elevation + height above ground.
      // Was one fixed (-0.13,-0.11) offset for every scene, wrong sign
      // indoors where the ceiling practical is the only shadow light.
      E.placeContactShadow(ch, E.contactShadowRig(scene), {
        hAbove: Math.max(0, ch.position.y - (groundY ?? 0)),
        stride: (act === 'walk' || act === 'run') ? 1.20 : 1, // feet apart mid-stride
        seated: (act === 'sit' || act === 'kneel') ? 1.18 : 1, // weight spread
        baseOpacity: 0.34, yJitter: ci * 0.0015 }); // v83 index jitter
    });
    poseCast();
    // v96: an eyeline aimed at a FOLLOWED event prop (lookAtWho/look2
    // 'event') read the prop position left by the previous setTime,
    // because the prop is hand-anchored after posing -- measured up to
    // 0.72 rad of head-yaw difference scrub vs sequential (s05 npc).
    // Pose once, anchor the prop to those hands, reset, and pose again
    // so the gaze aims at the prop as it stands at T. Only scenes with
    // an event gaze at a followed prop pay the second pose.
    if (scene.userData.eventProp && spec.event?.followWho &&
        chars.some(c => c.spec.lookAtWho === 'event' || c.spec.look2?.who === 'event')) {
      placeEventProp();
      chars.forEach(c => resetPose(c.ch));
      poseCast();
    }
    // v83 overlap compensation: two blobs on top of each other must read
    // as ONE contact shadow, not twice as dark. Each character's opacity
    // is divided by (1 + 0.85 * total overlap), overlap from xz distance
    // (blob radius ~0.8m, gone by 1.35m). Solo characters unchanged.
    for (let i = 0; i < chars.length; i++) {
      const a = chars[i].ch, sa = a.userData.contactShadow;
      if (!sa) continue;
      let ov = 0;
      for (let j = 0; j < chars.length; j++) {
        if (j === i) continue;
        const b = chars[j].ch;
        const d = Math.hypot(a.position.x - b.position.x, a.position.z - b.position.z);
        const q = Math.max(0, 1 - d / 1.35);
        ov += q * q * (3 - 2 * q);
      }
      if (ov > 0) sa.material.opacity /= (1 + 0.85 * ov);
    }
    applyCamera(); // v95: cast posed for T first, then frame it (see above)
    // env animation hooks
    const ud = scene.userData;
    if (ud.elevL && spec.props?.elevOpen) {
      const o = ease(clamp01((t - (spec.props.elevAt ?? 0.55)) / 0.25)) * 1.42;
      ud.elevL.position.x = -0.77 - o; ud.elevR.position.x = 0.77 + o;
    }
    if (ud.bus && spec.props?.busMove) {
      const from = spec.props.busFrom ?? -11, to = spec.props.busX ?? 0;
      ud.bus.position.x = lerp(from, to, ease(clamp01(t / (spec.props.busSpan ?? 0.8))));
    }
    if (ud.doorGlow) { // v28 cửa mở + sáng lọt theo beat, mở xong giữ nguyên
      const k = ease(clamp01((t - (spec.props?.doorAt ?? 0.38)) / 0.22));
      ud.doorGlow.hinge.rotation.y = -0.85 * k;
      ud.doorGlow.glowDoor.material.opacity = 0.92 * k;
      ud.doorGlow.wedge.material.opacity = 0.30 * k;
      ud.doorGlow.warm.intensity = 26 * k;
    }
    if (ud.marketGate && spec.props?.gateClose) { // v29/v89 chỉ cảnh gateClose
      // mới khép dần theo đếm ngược, dừng khe hẹp; cảnh chợ khác cánh đỗ mở yên
      const k = ease(clamp01((t - (spec.props?.gateAt ?? 0.22)) / (spec.props?.gateSpan ?? 0.62)));
      ud.marketGate.left.position.x = -5.15 + 2.25 * k;
      ud.marketGate.right.position.x = 2.15 - 2.25 * k;
    }
    if (ud.wetJacket && chars[0]) { // áo ướt theo tay Nam, đung đưa nhẹ
      ud.wetJacket.position.set(chars[0].ch.position.x + 0.52, 0.62 + Math.sin(lt * 2.0) * 0.02, chars[0].ch.position.z + 0.30);
      for (const { d, phase } of ud.wetJacket.userData.drops || []) {
        const k = (lt * 0.55 + phase) % 1; // giọt rơi lệch pha, chạm đất rồi biến mất
        d.position.y = -0.35 - k * 1.15; d.material.opacity = 0.9 * (1 - k * k);
      }
    }
    if (ud.door && spec.props?.knobTurn) {
      const k = ud.door.userData.knob;
      if (k) k.rotation.z = Math.sin(clamp01((t - (spec.props.knobAt ?? 0.5)) / 0.4) * Math.PI * 2) * 0.9;
    }
    placeEventProp(); // v96: defined above poseCast, re-anchors to final hands
    // v81: crowd eyeline needs the real action point (event focus, else
    // lead character) — reactions/glances aim there, not fixed centre.
    E.setCrowdReact(spec.crowdReact
      ? { ...spec.crowdReact, focus: spec.eventFocus
          ? [spec.eventFocus[0], spec.eventFocus[2]]
          : chars[0] ? [chars[0].ch.position.x, chars[0].ch.position.z] : [0, 0] }
      : (chars[0] ? { kind: 'none', at: 1e9, focus: [chars[0].ch.position.x, chars[0].ch.position.z] } : null)); // v24 crowd phản ứng sự kiện
    if (ud.detailAnim) ud.detailAnim(t, lt);
    if (ud.crowd) E.animateCrowd(ud.crowd, lt, t);
    if (ud.rain) E.animateRain(ud.rain, lt);
    for (const { d, phase } of ud.wetDrips || []) { // v85 chin drip loop
      const k = (lt * 0.62 + phase) % 1;
      d.position.y = -k * k * 1.85; // accelerate as it falls
      d.material.opacity = 0.85 * (1 - k * k);
    }
    if (ud.dynSign && spec.props?.signValues) {
      const cur = spec.props.signValues.filter(v => t >= (v.at_frac ?? v.at ?? 0)).pop();
      if (cur) ud.dynSign.userData.setText(cur.text);
    }
    if (spec.flicker) {
      // v62: scale each practical around its OWN base, phase offset per lamp;
      // before, every point light (incl. cued door glow) was forced to 55 in
      // lockstep, erasing the cue and making lamps breathe as one.
      scene.traverse(o => { if (o.isPointLight && o.name === 'practical')
        o.intensity = (o.userData.baseI || 55) * (0.86 + Math.sin(lt * 2.4 + o.position.x * 1.7 + o.position.z) * 0.14); });
    }
    // HUD
    const hook = (idx === 0 && t < 0.185) ? (this.ep.hook || '') : ''; // v86 fade window
    const rule = (spec.ruleCard && t > 0.115 && t < 0.975) ? spec.ruleCard : ''; // v86 fade window
    const subCues = spec.subtitles?.length ? spec.subtitles : null;
    const cue = subCues ? [...subCues].filter(c => t >= c.at).pop() : null;
    const subText = cue ? cue.text : (spec.subtitle || spec.narration || '');
    const cueEnd = cue ? (subCues[subCues.indexOf(cue)+1]?.at ?? 0.94) : 1;
    const cueProg = cue ? clamp01((t - cue.at) / Math.max(0.05, cueEnd - cue.at)) : clamp01((lt - 0.12) / Math.max(0.1, dur - 0.12));
    let scoreHud = null;
    if (spec.score && (spec.score.delta || spec.score.show)) {
      const sc = spec.score, at = sc.at ?? 0.5;
      const k = clamp01((t - at) / 0.16); // đếm số chạy trong 16% cảnh
      const e = k * k * (3 - 2 * k);
      scoreHud = {
        label: sc.label, max: sc.max,
        shown: Math.round((sc.from ?? sc.total) + ((sc.total - (sc.from ?? sc.total)) * e)),
        delta: sc.delta || 0,
        popK: clamp01((t - at) / 0.34),
      };
    }
    // v86 match-cut veil: dip out over the last 0.12s, in over the first
    // 0.18s (opening scene fades in from a deeper 0.55, final scene dips
    // out at the end). Max 0.42 mid-episode: the picture softens across
    // the cut but the opening action of the next scene is never hidden,
    // and subtitle/score draw above the veil as the match element.
    const veilIn = (idx === 0 ? 0.55 : 0.42) * (1 - ease(clamp01(lt / 0.18)));
    const veilOut = 0.42 * ease(clamp01((lt - (dur - 0.12)) / 0.12));
    const veil = Math.max(veilIn, veilOut);
    this.lastVeil = veil; // QC hook
    const hookK = idx === 0 ? ease(clamp01(lt / 0.15)) * (1 - ease(clamp01((t - 0.14) / 0.04))) : 1;
    const ruleK = ease(clamp01((t - 0.12) / 0.045)) * (1 - ease(clamp01((t - 0.93) / 0.04)));
    drawHud(this.hud, hook, subText, rule, cueProg, scoreHud, { veil, hookK, ruleK });
    const dist = 1.2;
    const hgt = 2 * dist * Math.tan(THREE.MathUtils.degToRad(this.camera.fov / 2));
    this.hud.mesh.scale.set(hgt * 720 / 1280, hgt, 1);
    this.hud.mesh.position.set(0, 0, -dist);
    if (this.hud.mesh.parent !== this.camera) this.camera.add(this.hud.mesh);
    if (!scene.children.includes(this.camera)) scene.add(this.camera);
    this.renderer.render(scene, this.camera);
    return idx;
  }
}
