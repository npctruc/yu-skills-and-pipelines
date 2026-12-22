import * as THREE from 'three';
import { RoundedBoxGeometry } from 'three/addons/geometries/RoundedBoxGeometry.js';
import { Ease, osc } from './motion.js';
export { Ease };

// v100 (role: character-background contrast director): raster probe
// (qc_101_v100_probe.mjs -- cast shown vs hidden, 20 scenes x 3 times,
// edge px compared with the exact background behind them) measured 23.4%
// of cast silhouette-edge pixels within dRGB<0.12 of the backdrop (worst
// s14 street_night 30.9% with charL == bgL == 0.512, s04 street_day
// 28.4%, s15/s13 head band ~33%); cast and backdrop edge saturation were
// identical (0.41 vs 0.41). A backdrop desat + rim boost was tried first
// and measured WORSE (lowFrac 0.234 -> 0.243: desaturating the backdrop
// moved it toward skin/cloth tones, rim lit backdrop side faces too), so
// it was reverted. What separates a silhouette from any backdrop is a
// contour step on the cast itself: fresnel edge shading darkens grazing
// angles (the silhouette rim) by up to 38%, like the contact shading a
// rounded blocky figure would have, without changing identity colours,
// adding glow, or touching the face decal material (built separately).
const mat = (color, rough = 0.62) => {
  const m = new THREE.MeshStandardMaterial({ color, roughness: rough, metalness: 0.02 });
  m.onBeforeCompile = sh => {
    sh.fragmentShader = sh.fragmentShader.replace('#include <opaque_fragment>',
      `float _fres = pow(1.0 - saturate(dot(normalize(vViewPosition), normal)), 3.0);
       outgoingLight *= 1.0 - 0.38 * _fres;
       #include <opaque_fragment>`);
  };
  m.customProgramCacheKey = () => 'castFresnelV100';
  return m;
};
// v100 shared contour-hull material (see buildCharacter): unlit dark plum,
// back faces only, vertices pushed along their normals.
const OUTLINE_MAT = new THREE.MeshBasicMaterial({ color: 0x17121f, side: THREE.BackSide });
OUTLINE_MAT.onBeforeCompile = sh => {
  sh.vertexShader = sh.vertexShader.replace('#include <begin_vertex>',
    '#include <begin_vertex>\n transformed += normal * 0.016;');
};
OUTLINE_MAT.customProgramCacheKey = () => 'contourHullV100';
function rbox(w, h, d, color, r = 0.045, rough = 0.62) {
  const m = new THREE.Mesh(new RoundedBoxGeometry(w, h, d, 4, Math.min(r, Math.min(w, h, d) / 2.01)), mat(color, rough));
  m.castShadow = true; m.receiveShadow = true; return m;
}
function box(w, h, d, color, rough = 0.7) {
  const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), mat(color, rough));
  m.castShadow = true; m.receiveShadow = true; return m;
}

// ---- face texture (canvas) per expression ----
// v41 (face loop round 1, Ken: current face "very cringe"): parametric face on a
// transparent 512px canvas so the rounded head skin shows through (no square
// sticker edge / skin mismatch). Per-kind identity (age/sex cues), almond eyes
// with iris+lid+lashes instead of googly white ovals, soft curved brows placed
// below the fringe line, smaller mouths, gradient blush only where it belongs.
// Considered existing options first: Live2D-style rigs (lobehub/lobe-live2d-studio,
// mesh-avatar-studio) need a front illustration + rig and would replace cast
// identity; @personaai/avatar ships its own SVG characters. Adopted only the
// sparse-parameter idea (expression = preset over eye/brow/mouth params, cf.
// toon2d expression rig) inside the existing canvas pipeline, no new dependency.
// v60 (face loop round 20, FINAL, role: prop artist): the face work was
// being undone by the props worn on it -- teacher glasses floated with
// lens centres at x=+-0.20/y=0.42 while the eyes sit at x=+-0.128/y=0.365
// (no temple arms, ring r=0.16 swallowing brow to cheek), the doctor mask
// (y -0.02..0.22) covered the mouth (y=0.176) outright with no straps,
// vendor/guard/farmer brims protruded to z=0.70 and cast their shadow
// band across the brows under overhead light, the teacher book floated
// beside the upper arm instead of in the hand, and Linh's emissive star
// clip sat on her forehead edge competing with the face. Fix: glasses
// centred on the eyes with temple arms to the ears, mask resting under
// the chin on ear straps (red cross still reads doctor), brims lifted/
// shortened/tilted up and excluded from shadow casting, book in the
// hand, star clip smaller/dimmer on the side hair.
// v59 (face loop round 19, role: 2x-speed viewer): at 2x every temporal
// cue halves -- the 0.14s blink became ~2 dropped frames (flicker or
// invisible), the thought-blink sat closed over the whole valence-flip
// fade so the turn itself was hidden, the symmetric smoothstep crossfade
// left a ghost double-face for half the dissolve, and talk syllables at
// ~8.4/s with 1/8 mouth buckets flapped/stepped. Fix without slowing 1x:
// blink 0.14->0.18s with wider double-blink gap, thought-blink peaks early
// (35%) and reopens while the fade finishes, crossfade front-loaded so the
// new expression dominates by ~40% and the ghost is gone by 80%, talk
// pulses broader with less amplitude variance and finer 1/12 mouth steps.
// v58 (face loop round 18, role: hair/costume artist): every head wore a
// helmet cap + one straight fringe slab (blank forehead band, no hairline or
// parting) and Me/Ong Tu/emBe wore the same zip hoodie with a pocket, Linh a
// plain white box that melts into skin/light backgrounds, Me's bun hidden
// behind her head from the front. Fix: parted/curtain fringe segments with a
// shaped hairline clear of the brows, tapered side hair, bun raised into the
// front silhouette, cap band+button, and per-role costume necklines -- Linh
// sailor collar+ribbon, Me cardigan collar+buttons (no zip/pocket), Ong Tu
// vest panels, emBe overall bib+straps, Nam collar over the stripes.
// v57 (face loop round 17, role: TV viewer across the room): a pillarboxed
// Short on TV at 2-3m shrinks the face below phone size; the brow dashes were
// short (valence angle unreadable), quiet mouths (softsmile/flat/resolve/
// frown/worry) collapsed to a speck, and Ong Tu's beard mass (top y=0.14,
// front z=0.42) sat over the lower half of his smile arc. Fix: longer brows,
// wider quiet mouths, beard lowered/flattened clear of the mouth arc.
// v56 (face loop round 16, role: sound-image designer): the talk mouth was a
// 1.6Hz sine chewing steadily through the narration -- no syllables, no
// breath pauses, teeth/tongue popping in at hard thresholds, and open-mouth
// expressions (grin/laugh/wail/O/wavy) frozen while "talking" because the
// talk overlay only covered closed mouths. Fix: talk envelope = phrase of
// ~4 syllables/sec pulses with per-syllable amplitude and a breath pause
// between phrases (deterministic in T), teeth/tongue scale in gradually
// with mouth opening instead of popping, and open mouths breathe vertically
// with the same envelope so a talking grin/laugh is not a statue.
// v55 (face loop round 15, role: viewer with no subtitles): muted full-watch
// at 64px, the quiet registers collapsed -- hesitant/tender/bittersweet/smile
// were one small-smile face (bitlip + side glance + watery lid all sub-pixel),
// worried differed from sad only by the tear bead, blank ~= determined on the
// adults. Fix = distinct silhouettes for the quiet faces, no new features:
// hesitant glances harder sideways with stronger brow asymmetry and a bigger
// bitten-lip block, tender narrows to crescent eyes (smile keeps round eyes),
// bittersweet gets its own one-corner-down mouth + sadder brows, worried's
// frown deepens/widens, blank looks further away under heavier lids, watery
// lid thickens so it survives the feed.
// v53 (face loop round 13, role: Roblox avatar artist): the face was a flat
// 0.74-wide plane on a 0.78 head -- edge to edge, so at 3/4 profile both
// eyes stayed fully visible on a floating mask instead of wrapping the
// head like an avatar decal, the head floated 0.08 above the torso with no
// neck, Linh's side-hair slabs sat over her cheeks/ears, and the fringe
// sweep for npc/emBe was never added (its add() sat inside a // comment,
// same bug class as v46). Fix: face decal on a gentle cylinder segment
// (r=0.935, centre z=-0.55: front proud of the head, edges wrap back),
// R15-style neck, Linh side hair moved back off the cheek, sweep added
// and raised off the npc brow.
// v52 (face loop round 12, role: first-time viewer): in the first 3 seconds
// Me read the same age as Linh (bun was her only age cue) and bun-haired NPCs
// duplicated her silhouette, NPC faces were as big/saturated as the leads so
// the crowd competed with the story, Ong Tu's cap brim shadowed his brows/
// eyes in profile, and the baby had no baby cue beyond scene scale (0.55),
// so at that size the cry tears were the whole face. Identity pass: Me gets
// a silver hair streak + grey-brown brow + faint under-eye line, NPC faces
// shrink/desaturate so leads pop, Ong Tu brim lifts/shortens off the brows,
// baby gets a top tuft + stronger cheeks + slightly bigger mouth, Linh's
// star clip grows as her side-profile marker. No expression presets changed.
// v51 (face loop round 11, role: Shorts editor): in the real 9:16 frame the
// face is only ~60-80px, often 3/4 profile, under the score HUD and beside
// the Shorts right rail / subtitle zone, then H.264 + feed downscale eat
// every 4-5px detail (Me/baby 10px brows, watery lid, pinch, lower lid,
// Ong Tu light-grey brows all went sub-pixel). Editor fix = compression
// proofing, not new features: minimum stroke widths up (brows, lash line,
// closed eyes, mouths), darker ink/lip/Ong Tu brow, tear + watery + pinch
// thicker and more opaque, face plane 0.70x0.66 -> 0.74x0.69 (still inside
// the 0.78 head) and anisotropy 8 -> 16 so the 3/4 angle stops smearing.
// v50 (face loop round 10, role: screenwriter): faces were one emotion held
// for a whole ~8.5s scene (only 6/53 char-scene slots transitioned), so beats
// were spoiled -- Linh already tearful-sad before she reads the board (s01),
// Nam/Linh smiling before Me's thaw line (s19), Nam sad through the reunion
// (s18), and 'sad' (with tear bead) used 22x as the only register for worry,
// hesitation, tenderness and relief. Fix: four beat registers -- worried
// (sad brows, watery lid, NO tear), hesitant (side glance at the board,
// bitten lip: calculating whether anyone sees), tender (small warm smile for
// adults/kind acts), bittersweet (soft sad brows + small smile, relief with
// loss) -- wired into episodes/101.json exprAt transitions at the subtitle
// beat where the emotion actually turns, so the face reacts AFTER the line.
// v49 (face loop round 9, role: picky viewer allergic to cringe): v48 still
// wore makeup-doll blush on sad/scared faces, a sticker-emoji open mouth
// (bright pink tongue, white teeth band) at full size on Ong Tu too, anime
// >< cry eyes with two glossy tear streams, and symbol mouths (wavy scared,
// round O shock/yawn) louder than the kind story. Restraint pass: blush
// desaturated and dialled down (kept full only for embarrassed/love where it
// IS the emotion), tongue/teeth/mouth interior muted, grin/laugh/wail mouths
// smaller, adults get a smaller mouth scale, cry tears thinner and fainter
// with a shallower squeeze, wavy amplitude halved, shock/yawn O shrunk,
// grit band shorter and cream, main catchlight smaller. Nothing added.
// v48 (face loop round 8, role: emotion psychologist): every face was a
// single high-arousal label -- grin stared wide-eyed (manic, not joyful),
// sad kept bright amber iris + double catchlight + big pupils (cute
// pleading, not withdrawn grief) and gazed at the floor, breaking eyeline
// to the person they grieve for; blank (heavy lids, looking away) read as
// sleepy contempt, confused's one squinted eye read as a smug wink, cry
// blushed like fever. Fix by valence/arousal, not by adding features:
// Duchenne narrowing on smile/grin (cheek raise scales, lids lower),
// per-emotion eye-shine (sad/blank/scared go dull, lower catchlight only
// on bright faces), sad gaze lifts back toward the partner with a watery
// lower lid, glabellar pinch separates angry (hard) / sad (soft) /
// determined (faint) which brow angle alone could not, blank becomes numb
// neutral instead of sleepy, confused asymmetry softens below wink
// threshold. Transitions: a valence flip (sad->smile, scared->determined)
// gets a longer blink-held appraisal beat instead of an instant swap.
// v47 (face loop round 7, role: chibi/anime artist): the young cast still
// had adult proportions -- small eyes under a big empty forehead, a nose
// tick, blush stranded at the face edge, flat brown iris -- while Me/Ong Tu
// looked the same age as the kids. Chibi fix without the sparkle cringe:
// bigger rounder eyes + vertical iris gradient (dark top, amber bottom) +
// one tiny lower catchlight for nam/linh/emBe only, nose tick removed for
// the young (kept faint on adults), blush moved in under the eyes as a wide
// oval, Linh's three spidery lash flicks become two tapered wings. Adults
// keep smaller eyes/no catchlight so age contrast does the work. Determined
// also split from smile (round 6 leftover): narrower eyes, stronger V brow,
// flatter resolve mouth with no upturned corners.
// v46 (face loop round 6, role: muted viewer scrolling past in 3 seconds):
// at thumbnail size only open-mouth emotions (grin/laugh/shock/cry) read;
// smile/determined/confused/blank were one face, sad's tear bead and the
// scared wavy mouth vanished, so a muted scroller could not tell the story
// beat. Fix: each quiet emotion gets a thumbnail silhouette -- smile =
// crescent eyes + wider arc, determined = wider resolve mouth + raised
// gaze, confused = one squinted eye + stronger slant, blank = heavy lids +
// wide flat mouth looking away, sad = bigger tear + wider frown, scared =
// wider/thicker wavy mouth; face plane enlarged ~6% so features survive
// the feed. Also two real bugs: v44 comments swallowed the add() of the
// fringe (baby/npc) and of Ong Tu's beard tip; baby sweep lifted/shrunk so
// it stops crowding the eye when the baby is held.
// v45 (face loop round 5, role: parent watching with their child): the hero's
// determined face read as angry (kindness story, hostile face), shock/scream
// tiny pupils + tall dark mouth read as horror, cry tears ran to the chin
// like clown streaks with fever blush, Me smiled like a second Linh, the
// baby got an adult's steep angry brows, and sad had no sign a small child
// can name. Fix: determined = brave-and-kind (softer V brow, resolve mouth
// with upturned corners), angry/shock/scared/scream de-horrored (bigger
// pupils, smaller mouths/teeth), tears shortened to the cheek, sad gets one
// tear bead, Me loses the girlish blush and gains smile creases (also Ong
// Tu), baby brows softened + pupils enlarged.
// v44 (face loop round 4, role: acting director): the face was a set of
// stills, not a performance -- every emotion crossfaded a uniform 180ms on
// WALL-CLOCK time (ghost double-face, non-deterministic under render/scrub),
// the talking mouth erased the emotion and never fully closed between
// syllables, blink was metronome-symmetric even in shock. Fix: fade timed
// on scene time, duration by emotion (shock snaps, sad dissolves), a blink
// on the thought-change (never in wide-eyed shock/scared), asymmetric blink
// with occasional double-blink, talk mouth keeps the emotion's mouth shape
// and closes between beats, scaled per kind. Beard tip merged, baby fringe
// lifted off the brows.
// v43 (face loop round 3, role: Vietnamese fairy-tale cartoon animator):
// v42 still read as an anime sticker on a block -- tall sparkly eyes, no
// ears, Ong Tu beard a white bib box + skull-like nasolabial lines, Me
// indistinguishable from the kids, cry mouth = laugh mouth, angry ~
// determined, scared ~ shock. Folk-tale fix: warmer ink, shorter eyes,
// one small highlight, cheek-raise lower lid on happy faces, soft warm
// cheek shading, real ears, rounded beard + moustache framing the mouth,
// Me side-hair wisps, cry gets its own trembling inverted mouth, scared
// looks aside at the threat, determined opens up vs angry's narrow grit.
// v42 (face loop round 2, role: 13-year-old first-time Shorts viewer on a
// phone): at 64px face size sad/scared/determined/confused/blank were the
// same dead stare and smile was a speck. Features scaled up for phone
// readability (wider eyes/iris, thicker longer brows, wider mouths), each
// quiet expression given a distinct silhouette (steep sad brows, V-brow
// determined, asymmetric confused brow, half-lid blank looking aside,
// big wavy scared mouth), baby gets smaller mouth + bigger eyes.
const FACE_KIND = {
  nam:   { eyeW: 106, eyeH: 114, young: 1,  iris: '#4a3220', brow: '#33241c', browW: 15, lash: 0, blush: 0.42, mouthScale: 1 },
  linh:  { eyeW: 112, eyeH: 124, young: 1, iris: '#5a3423', brow: '#40261d', browW: 14, lash: 1, blush: 0.62, mouthScale: 1 },
  me:    { eyeW: 90, eyeH: 92,  iris: '#46301f', brow: '#55453a', browW: 13, lash: 0, blush: 0.08, mouthScale: 0.86 }, // v52 grey-brown brow
  ongTu: { eyeW: 88, eyeH: 84,  iris: '#3d2c1e', brow: '#6b6b6b', browW: 18, lash: 0, blush: 0, mouthScale: 0.86 },
  emBe:  { eyeW: 114, eyeH: 128, young: 1, iris: '#4a3220', brow: '#3e2c1e', browW: 12,  lash: 0, blush: 0.65, mouthScale: 0.88, pupilMul: 1.18 }, // v52 cheeks+mouth survive 0.55 scene scale
  banSao:{ eyeW: 106, eyeH: 124, young: 1,  iris: '#2e3a5e', brow: '#26304a', browW: 15, lash: 0, blush: 0.4, mouthScale: 1 },
  npc:   { eyeW: 86, eyeH: 96,  iris: '#5a4636', brow: '#4a3a2e', browW: 11, lash: 0, blush: 0.15, mouthScale: 0.9 }, // v52 crowd recedes, leads pop
};
// preset: open=lid openness, bIn/bOut=brow inner/outer dy (+down), bY=brow lift,
// pupil=pupil scale, look=[x,y] iris offset, mouth=mouth type, blush=0..1
const FACE_EXPR = {
  smile:       { open: 0.56, cheek: 1, bIn: -4,  bOut: 4,   bY: -2,  pupil: 1.02, look: [0, 0],   mouth: 'smile',  blush: 0.55, shine: 1 },
  grin:        { open: 0.68, cheek: 1.25, bIn: 0,   bOut: 4,   bY: -4,  pupil: 1,    look: [0, 0],   mouth: 'grin',   blush: 0.6, shine: 1 },
  blank:       { open: 0.46, bIn: 3,   bOut: 3,   bY: 3,   pupil: 0.92, look: [12, 6],    mouth: 'flat',   blush: 0, shine: 0.4 },
  sad:         { open: 0.50, bIn: -32, bOut: 20,  bY: -4,  pupil: 0.98, look: [0, 7],    mouth: 'frown',  blush: 0, tear: 1, shine: 0.35, pinch: 0.7, watery: 1 },
  angry:       { open: 0.50, bIn: 32,  bOut: -8,  bY: 8,   pupil: 0.85, look: [0, 0],   mouth: 'grit',   blush: 0, shine: 0.7, pinch: 1 },
  determined:  { open: 0.62, bIn: 27,  bOut: 2,   bY: 2,   pupil: 0.95, look: [0, -4],  mouth: 'resolve', blush: 0.05, shine: 0.85, pinch: 0.35 },
  shock:       { open: 1.18, bIn: -14, bOut: -14, bY: -30, pupil: 0.68, look: [0, -4],  mouth: 'o',      blush: 0, shine: 0.6 },
  scared:      { open: 1.10, bIn: -34, bOut: -2,  bY: -22, pupil: 0.72, look: [13, -6], mouth: 'wavy',   blush: 0, shine: 0.5, pinch: 0.5 },
  scream:      { open: 1.08, bIn: -10, bOut: 10,  bY: -16, pupil: 0.72, look: [0, -3],  mouth: 'wail',   blush: 0 },
  confused:    { open: 0.84, openR: 0.62, bIn: -8,  bOut: 6,   bY: -6,  bLiftL: -24, bLiftR: 8,  pupil: 0.95, look: [12, -7], mouth: 'slant', blush: 0, shine: 0.8 },
  smug:        { open: 0.48, bIn: 4,   bOut: -6,  bY: -2,  bLiftL: -12, bLiftR: 4, pupil: 0.95, look: [9, 2], mouth: 'smirk', blush: 0.4 },
  embarrassed: { open: 0.60, bIn: -20, bOut: 10,  bY: -6,  pupil: 1,    look: [-7, 9],  mouth: 'small',  blush: 1 },
  sleepy:      { closed: 'sleep', bIn: 6,   bOut: 8,   bY: 4,   pupil: 1,    look: [0, 6],   mouth: 'yawn',   blush: 0.25 },
  love:        { open: 0.95, bIn: -4,  bOut: 2,   bY: -8,  pupil: 1,    look: [0, 0],   mouth: 'smile',  blush: 1, hearts: 1 },
  dizzy:       { open: 0.8,  bIn: 10,  bOut: -10, bY: -6,  pupil: 1,    look: [0, 0],   mouth: 'wavy',   blush: 0.2, spiral: 1 },
  cry:         { closed: 'squeeze', bIn: -24, bOut: 14, bY: -8, mouth: 'crymouth', blush: 0.08, tears: 1, pinch: 0.6 },
  laugh:       { closed: 'happy', cheek: 1.25, bIn: -4,  bOut: 4,  bY: -10, mouth: 'laugh', blush: 0.6, shine: 1 },
  proud:       { closed: 'happy',   bIn: -2,  bOut: 4,  bY: -6,  mouth: 'smile', blush: 0.5 },
  wink:        { open: 0.92, closedL: 'happy', bIn: -4, bOut: 2, bY: -6, pupil: 1, look: [4, 0], mouth: 'smirk', blush: 0.7 },
  // v50 beat registers (screenwriter): worry without the tear, hesitation
  // that glances at the board, adult tenderness, relief-with-loss
  worried:     { open: 0.58, bIn: -31, bOut: 17, bY: -4, pupil: 0.98, look: [0, 4],   mouth: 'worry', blush: 0, shine: 0.45, pinch: 0.45, watery: 1 },
  hesitant:    { open: 0.78, bIn: -18, bOut: 6,  bY: -6, pupil: 0.92, look: [25, 3],  mouth: 'bitlip', blush: 0, shine: 0.6, pinch: 0.3, bLiftL: -20, bLiftR: 7 }, // v55 glance at the board must read muted
  tender:      { open: 0.44, cheek: 1, bIn: -8, bOut: 6, bY: -2, pupil: 1.02, look: [0, 2], mouth: 'softsmile', blush: 0.35, shine: 0.9 },
  bittersweet: { open: 0.54, cheek: 0.5, bIn: -25, bOut: 15, bY: -4, pupil: 1, look: [0, 4], mouth: 'bittersweet', blush: 0.1, shine: 0.65, pinch: 0.3, watery: 1 },
};
export function faceTexture(expr = 'smile', skin = '#f2e6d8', opts = {}) {
  const K = FACE_KIND[opts.kind] || FACE_KIND.npc;
  const P = FACE_EXPR[expr] || FACE_EXPR.smile;
  const c = document.createElement('canvas'); c.width = c.height = 512;
  const g = c.getContext('2d');
  const ink = '#2e2019'; // v51 darker ink survives H.264 at face ~70px
  g.lineCap = 'round'; g.lineJoin = 'round';
  const EX = [162, 350], EY = 260, BY = 192, MY = 400;
  // warm cheek/jaw shading so the face is modelled, not a flat sticker
  for (const x of [118, 394]) {
    const wg = g.createRadialGradient(x, 386, 6, x, 386, 92);
    wg.addColorStop(0, 'rgba(196,138,96,.20)'); wg.addColorStop(1, 'rgba(196,138,96,0)');
    g.fillStyle = wg; g.beginPath(); g.ellipse(x, 386, 86, 74, 0, 0, 7); g.fill();
  }
  // soft blush (radial gradient, inside the cheeks, never a flat dash)
  const blushA = (P.blush || 0) * K.blush;
  if (blushA > 0.03) for (const x of [122, 390]) {
    const rg = g.createRadialGradient(x, 350, 4, x, 350, 52);
    rg.addColorStop(0, `rgba(238,128,110,${0.34 * blushA})`); // v54 saturated coral, blue night light greys pink out
    rg.addColorStop(1, 'rgba(232,140,128,0)');
    g.fillStyle = rg; g.beginPath(); g.ellipse(x, 350, 56, 27, 0, 0, 7); g.fill();
  }
  // brows: soft tapered curve, inner/outer ends move with emotion
  const brow = (side) => {
    const cx = EX[side], dir = side ? 1 : -1;
    const xIn = cx - dir * 58, xOut = cx + dir * 64; // v57 longer brow: valence angle reads across a room
    const lift = side ? (P.bLiftR || 0) : (P.bLiftL || 0);
    const bs = opts.kind === 'emBe' ? 0.55 : 1; // v45 baby never gets adult-steep brows
    const yIn = BY + P.bY + (P.bIn + lift) * bs, yOut = BY + P.bY + (P.bOut + lift) * bs;
    g.strokeStyle = K.brow; g.lineWidth = K.browW;
    g.beginPath(); g.moveTo(xIn, yIn);
    g.quadraticCurveTo(cx, Math.min(yIn, yOut) - 13, xOut, yOut); g.stroke();
    g.lineWidth = K.browW * 0.45; // taper tail
    g.beginPath(); g.moveTo(xOut - dir * 14, yOut - 3); g.lineTo(xOut + dir * 8, yOut + 3); g.stroke();
  };
  brow(0); brow(1);
  if (P.pinch) { // v48 glabellar pinch: angry hard / sad soft / determined faint
    const pa = P.pinch * (opts.kind === 'emBe' ? 0.4 : 1);
    g.strokeStyle = `rgba(105,70,48,${0.7 * pa})`; g.lineWidth = 6 + 3 * pa; // v51
    for (const dir of [-1, 1]) { g.beginPath();
      g.moveTo(256 + dir * 13, BY + P.bY + 16);
      g.quadraticCurveTo(256 + dir * 9, BY + P.bY + 34, 256 + dir * 14, BY + P.bY + 50); g.stroke(); }
  }
  // almond eye with iris, pupil, highlights, upper lid (no full white outline)
  const eye = (side) => {
    const cx = EX[side], w = K.eyeW, h = K.eyeH * ((side && P.openR !== undefined ? P.openR : P.open) ?? 0.9) * (1 - (opts.blink || 0) * 0.92); // v44 lid actually closes
    const top = EY - h / 2, bot = EY + h / 2;
    const path = () => { g.beginPath();
      g.moveTo(cx - w / 2, EY + 4);
      g.bezierCurveTo(cx - w * 0.28, top - 4, cx + w * 0.28, top - 4, cx + w / 2, EY + 4);
      g.bezierCurveTo(cx + w * 0.26, bot, cx - w * 0.26, bot, cx - w / 2, EY + 4);
      g.closePath(); };
    path(); g.fillStyle = '#fffdf8'; g.fill();
    g.save(); path(); g.clip();
    const lx = (P.look ? P.look[0] : 0) + (opts.lookX || 0) * 14;
    const ly = (P.look ? P.look[1] : 0) + (opts.lookY || 0) * 10;
    const ir = w * 0.43;
    const ig = K.young ? g.createLinearGradient(0, EY + ly - ir, 0, EY + ly + ir)
      : g.createRadialGradient(cx + lx, EY + ly - ir * 0.4, ir * 0.2, cx + lx, EY + ly, ir);
    if (K.young) { ig.addColorStop(0, '#241812'); ig.addColorStop(0.45, K.iris); ig.addColorStop(1, '#a9764a'); }
    else { ig.addColorStop(0, '#7a5638'); ig.addColorStop(0.55, K.iris); ig.addColorStop(1, '#241812'); }
    g.fillStyle = ig; g.beginPath(); g.ellipse(cx + lx, EY + ly, ir * 0.82, ir, 0, 0, 7); g.fill();
    g.fillStyle = '#17100c';
    const pm = (P.pupil || 1) * (K.pupilMul || 1);
    g.beginPath(); g.ellipse(cx + lx, EY + ly, ir * 0.42 * pm, ir * 0.52 * pm, 0, 0, 7); g.fill();
    const shine = P.shine ?? 0.9; // v48 dull eyes on sad/blank/scared, bright only on joy
    g.fillStyle = `rgba(255,255,255,${0.8 * shine})`;
    g.beginPath(); g.ellipse(cx + lx - ir * 0.28, EY + ly - ir * 0.4, ir * 0.11, ir * 0.15, -0.4, 0, 7); g.fill();
    if (K.young && shine > 0.7) { g.fillStyle = 'rgba(255,255,255,.55)'; // v47 lower catchlight, bright faces only
      g.beginPath(); g.ellipse(cx + lx + ir * 0.3, EY + ly + ir * 0.42, ir * 0.08, ir * 0.11, -0.4, 0, 7); g.fill(); }
    // upper-lid shadow inside the eye
    g.fillStyle = 'rgba(90,60,40,.18)';
    g.beginPath(); g.ellipse(cx, top + 2, w * 0.52, h * 0.2, 0, 0, 7); g.fill();
    g.restore();
    // upper lash line (thicker, follows almond top) + faint lower lid
    g.strokeStyle = ink; g.lineWidth = K.lash ? 12 : 10; // v51
    g.beginPath(); g.moveTo(cx - w / 2, EY + 4);
    g.bezierCurveTo(cx - w * 0.28, top - 5, cx + w * 0.28, top - 5, cx + w / 2, EY + 4); g.stroke();
    g.strokeStyle = 'rgba(110,75,52,.55)'; g.lineWidth = 6; // v51
    g.beginPath(); g.moveTo(cx - w * 0.34, bot - 6);
    g.quadraticCurveTo(cx, bot + 5, cx + w * 0.34, bot - 6); g.stroke();
    if (P.cheek) { // v48 Duchenne cheek raise, scaled by joy intensity
      g.strokeStyle = 'rgba(140,92,64,.65)'; g.lineWidth = 7; // v51
      g.beginPath(); g.moveTo(cx - w * 0.36, bot + 12);
      g.quadraticCurveTo(cx, bot + 12 + 18 * P.cheek, cx + w * 0.36, bot + 12); g.stroke(); }
    if (P.watery) { // v48 tears welling on the lower lid before they fall
      g.strokeStyle = 'rgba(80,165,240,.8)'; g.lineWidth = 9; // v51, v55 thicker: watery must read at 64px
      g.beginPath(); g.moveTo(cx - w * 0.3, bot - 2);
      g.quadraticCurveTo(cx, bot + 7, cx + w * 0.3, bot - 2); g.stroke(); }
    if (K.lash) { // outer-corner lash flicks
      const dir = side ? 1 : -1; g.strokeStyle = ink; g.lineWidth = 6;
      for (let i = 0; i < 2; i++) { g.lineWidth = 7 - i * 2; g.beginPath();
        g.moveTo(cx + dir * (w / 2 - 4 - i * 9), EY - 2 - i * 9);
        g.lineTo(cx + dir * (w / 2 + 9 - i * 6), EY - 13 - i * 11); g.stroke(); }
    }
    if (opts.kind === 'me') { // v52 one soft under-eye line: mother, not older sister
      g.strokeStyle = 'rgba(120,90,65,.38)'; g.lineWidth = 5;
      g.beginPath(); g.moveTo(cx - w * 0.3, bot + 12);
      g.quadraticCurveTo(cx, bot + 19, cx + w * 0.3, bot + 12); g.stroke();
    }
    if (opts.kind === 'ongTu') { // droopy lid fold + under-eye line
      g.strokeStyle = 'rgba(120,90,65,.55)'; g.lineWidth = 4;
      g.beginPath(); g.moveTo(cx - w * 0.36, top - 12);
      g.quadraticCurveTo(cx, top - 20, cx + w * 0.36, top - 12); g.stroke();
      g.beginPath(); g.moveTo(cx - w * 0.3, bot + 13);
      g.quadraticCurveTo(cx, bot + 20, cx + w * 0.3, bot + 13); g.stroke();
    }
  };
  const closedEye = (side, style) => {
    const cx = EX[side]; g.strokeStyle = ink; g.lineWidth = 13; // v51
    g.beginPath();
    if (style === 'happy') { g.arc(cx, EY + 16, 40, Math.PI * 1.12, Math.PI * 1.88); }
    else if (style === 'sleep') { g.moveTo(cx - 38, EY - 6); g.quadraticCurveTo(cx, EY + 22, cx + 38, EY - 6); }
    else { const dir = side ? 1 : -1; // squeeze: > <
      g.moveTo(cx - dir * 34, EY - 13); g.lineTo(cx + dir * 28, EY + 2); g.lineTo(cx - dir * 34, EY + 18); }
    g.stroke();
    if (K.lash) { const dir = side ? 1 : -1; g.lineWidth = 6; g.beginPath();
      g.moveTo(cx + dir * 34, EY - 8); g.lineTo(cx + dir * 48, EY - 18); g.stroke(); }
  };
  if (P.hearts) {
    g.fillStyle = '#e8537c';
    for (const cx of EX) { g.beginPath();
      g.moveTo(cx, EY + 38);
      g.bezierCurveTo(cx - 46, EY - 6, cx - 22, EY - 46, cx, EY - 20);
      g.bezierCurveTo(cx + 22, EY - 46, cx + 46, EY - 6, cx, EY + 38); g.fill();
      g.fillStyle = 'rgba(255,255,255,.75)';
      g.beginPath(); g.ellipse(cx - 15, EY - 18, 7, 11, -0.5, 0, 7); g.fill(); g.fillStyle = '#e8537c'; }
  } else if (P.spiral) {
    g.strokeStyle = ink; g.lineWidth = 7;
    for (const cx of EX) { g.beginPath();
      for (let i = 0; i <= 44; i++) { const a = i * 0.5, r = 3 + i * 0.72;
        const px = cx + Math.cos(a) * r, py = EY + Math.sin(a) * r * 0.82;
        i ? g.lineTo(px, py) : g.moveTo(px, py); } g.stroke(); }
  } else if (P.closed) { closedEye(0, P.closed); closedEye(1, P.closed); }
  else if ((opts.blink || 0) > 0.85) { closedEye(0, 'sleep'); closedEye(1, 'sleep'); }
  else { if (P.closedL) closedEye(0, P.closedL); else eye(0); eye(1); }
  if (P.tears) { // v45 two short cheek streams (were chin-long clown streaks)
    for (const [x, dir] of [[EX[0] - 30, -1], [EX[1] + 30, 1]]) {
      const tg = g.createLinearGradient(0, EY + 10, 0, MY + 16);
      tg.addColorStop(0, 'rgba(80,165,240,.6)'); tg.addColorStop(1, 'rgba(80,165,240,.15)'); // v51
      g.fillStyle = tg; g.beginPath();
      g.moveTo(x - 5, EY + 14); g.quadraticCurveTo(x + dir * 6, EY + 74, x - 4, MY + 8);
      g.quadraticCurveTo(x + 2, MY + 18, x + 6, MY + 6);
      g.quadraticCurveTo(x + dir * 9, EY + 70, x + 6, EY + 16); g.closePath(); g.fill();
      g.fillStyle = 'rgba(110,185,245,.45)';
      g.beginPath(); g.ellipse(x + dir * 11, EY + 56, 4, 8, dir * 0.3, 0, 7); g.fill();
    }
  }
  if (P.tear) { // v45 sad: one bead a small child can point at and name
    g.strokeStyle = 'rgba(80,165,240,.6)'; g.lineWidth = 9; // v46 trail, v51 thicker so the bead reads at thumbnail size
    g.beginPath(); g.moveTo(EX[0] - 30, EY + 18); g.quadraticCurveTo(EX[0] - 38, EY + 40, EX[0] - 36, EY + 58); g.stroke();
    g.fillStyle = 'rgba(80,165,240,.92)'; // v51
    g.beginPath(); g.ellipse(EX[0] - 36, EY + 66, 11, 19, -0.25, 0, 7); g.fill();
    g.fillStyle = 'rgba(255,255,255,.85)';
    g.beginPath(); g.ellipse(EX[0] - 40, EY + 58, 3.4, 6, -0.25, 0, 7); g.fill();
  }
  // nose: one soft shadow tick, not a cartoon hook
  if (!K.young) { g.strokeStyle = 'rgba(150,105,75,.5)'; g.lineWidth = 5; // v47 chibi young: no nose tick
    g.beginPath(); g.moveTo(258, 318); g.quadraticCurveTo(266, 336, 254, 342); g.stroke(); }
  if (opts.kind === 'ongTu') { // one faint fold; on Me it read skull-like
    g.strokeStyle = 'rgba(150,105,75,.32)'; g.lineWidth = 4;
    for (const dir of [-1, 1]) { g.beginPath();
      g.moveTo(256 + dir * 34, 352); g.quadraticCurveTo(256 + dir * 52, 384, 256 + dir * 44, 412); g.stroke(); }
  }
  // mouths: width ~1/4 face, lip colour, teeth/tongue clipped inside the shape
  const lip = '#68322b', mouthIn = '#55262b'; // v51 contrast for compression
  const openMouth = (w, h, teeth = 0, tongue = 1) => {
    g.save(); g.beginPath();
    g.moveTo(256 - w / 2, MY - h * 0.32);
    g.quadraticCurveTo(256, MY - h * 0.52, 256 + w / 2, MY - h * 0.32);
    g.quadraticCurveTo(256 + w * 0.34, MY + h * 0.62, 256, MY + h * 0.62);
    g.quadraticCurveTo(256 - w * 0.34, MY + h * 0.62, 256 - w / 2, MY - h * 0.32);
    g.closePath(); g.fillStyle = mouthIn; g.fill(); g.clip();
    if (teeth > 0.02) { g.fillStyle = '#f3ead9'; g.globalAlpha = Math.min(1, teeth * 1.6);
      g.beginPath(); g.ellipse(256, MY - h * 0.4, w * 0.46, h * 0.34 * Math.min(1, teeth + 0.25), 0, 0, 7); g.fill(); g.globalAlpha = 1; }
    if (tongue > 0.02) { g.fillStyle = '#c96a72'; g.globalAlpha = Math.min(1, tongue * 1.6);
      g.beginPath(); g.ellipse(256, MY + h * 0.52, w * 0.3 * (0.55 + 0.45 * tongue), h * 0.3 * (0.55 + 0.45 * tongue), 0, 0, 7); g.fill(); g.globalAlpha = 1; }
    g.restore();
    g.strokeStyle = lip; g.lineWidth = 5; g.beginPath();
    g.moveTo(256 - w / 2, MY - h * 0.32);
    g.quadraticCurveTo(256, MY - h * 0.52, 256 + w / 2, MY - h * 0.32); g.stroke();
  };
  const arcMouth = (w, depth, lw = 8) => { g.strokeStyle = lip; g.lineWidth = lw;
    g.beginPath(); g.moveTo(256 - w / 2, MY - depth * 0.4);
    g.quadraticCurveTo(256, MY + depth, 256 + w / 2, MY - depth * 0.4); g.stroke(); };
  g.save(); g.translate(256, MY);
  const openMouthKind = ['grin', 'laugh', 'wail', 'o', 'yawn', 'wavy', 'crymouth', 'grit'].includes(P.mouth);
  const talkSy = openMouthKind ? 0.92 + 0.16 * Math.max(0, Math.min(1, opts.mouth || 0)) : 1; // v56 talking grin/laugh moves
  g.scale(K.mouthScale || 1, (K.mouthScale || 1) * talkSy); g.translate(-256, -MY);
  switch (P.mouth) {
    case 'smile': arcMouth(172, 66, 15); break;
    case 'softsmile': arcMouth(142, 50, 14); break; // v57 wider quiet mouth for TV distance (was v50 smaller/quieter)
    case 'worry': g.strokeStyle = lip; g.lineWidth = 15; // v50 no tear; v55 deeper/wider so worried != sad-minus-tear
      g.beginPath(); g.moveTo(184, MY + 36); g.quadraticCurveTo(256, MY - 24, 328, MY + 36); g.stroke(); break; // v57 wider
    case 'bittersweet': g.strokeStyle = lip; g.lineWidth = 14; // v55 smile with one corner pulled down
      g.beginPath(); g.moveTo(190, MY + 28); g.quadraticCurveTo(252, MY + 52, 322, MY - 2); g.stroke(); break; // v57 wider
    case 'bitlip': g.strokeStyle = lip; g.lineWidth = 15; // v50 hesitant; v55 bigger block, reads muted
      g.beginPath(); g.moveTo(198, MY + 16); g.quadraticCurveTo(262, MY + 26, 314, MY + 2); g.stroke();
      g.fillStyle = '#f3ead9'; g.beginPath(); g.roundRect(268, MY + 6, 36, 20, 6); g.fill();
      g.strokeStyle = lip; g.lineWidth = 4; g.stroke(); break;
    case 'small': arcMouth(84, 34, 9); break;
    case 'flat': g.strokeStyle = lip; g.lineWidth = 13;
      g.beginPath(); g.moveTo(190, MY + 4); g.quadraticCurveTo(256, MY + 14, 322, MY + 4); g.stroke(); break; // v57 wider
    case 'firm': g.strokeStyle = lip; g.lineWidth = 11;
      g.beginPath(); g.moveTo(196, MY + 10); g.lineTo(316, MY + 10); g.stroke();
      g.lineWidth = 7; g.beginPath(); g.moveTo(196, MY + 10); g.lineTo(188, MY + 22);
      g.moveTo(316, MY + 10); g.lineTo(324, MY + 22); g.stroke(); break;
    case 'resolve': g.strokeStyle = lip; g.lineWidth = 15; // v45 brave, not hostile; v46 wider for thumbnail
      g.beginPath(); g.moveTo(180, MY + 8); g.quadraticCurveTo(256, MY + 16, 332, MY + 8); g.stroke(); // v57 wider
      g.lineWidth = 8; g.beginPath(); g.moveTo(180, MY + 8); g.lineTo(170, MY + 16);
      g.moveTo(332, MY + 8); g.lineTo(342, MY + 16); g.stroke(); break;
    case 'frown': g.strokeStyle = lip; g.lineWidth = 14;
      g.beginPath(); g.moveTo(174, MY + 42); g.quadraticCurveTo(256, MY - 32, 338, MY + 42); g.stroke(); break; // v57 wider
    case 'smirk': g.strokeStyle = lip; g.lineWidth = 10;
      g.beginPath(); g.moveTo(210, MY + 14); g.quadraticCurveTo(272, MY + 42, 312, MY - 12); g.stroke(); break;
    case 'slant': g.strokeStyle = lip; g.lineWidth = 14;
      g.beginPath(); g.moveTo(198, MY + 34); g.quadraticCurveTo(254, MY - 10, 314, MY + 8); g.stroke(); break;
    case 'wavy': g.strokeStyle = lip; g.lineWidth = 14; g.beginPath();
      g.moveTo(184, MY + 10);
      for (let i = 1; i <= 4; i++) g.quadraticCurveTo(184 + i * 36 - 18, MY + (i % 2 ? -10 : 26), 184 + i * 36, MY + 10);
      g.stroke(); break;
    case 'grit': { // clenched teeth: one rounded white band, subtle separations
      g.fillStyle = '#f3ead9'; g.strokeStyle = lip; g.lineWidth = 5;
      g.beginPath(); g.roundRect(198, MY - 11, 116, 32, 10); g.fill(); g.stroke();
      g.strokeStyle = 'rgba(150,120,100,.55)'; g.lineWidth = 3;
      for (const x of [232, 256, 280]) { g.beginPath(); g.moveTo(x, MY - 7); g.lineTo(x, MY + 14); g.stroke(); }
      g.beginPath(); g.moveTo(210, MY + 4); g.lineTo(302, MY + 4); g.stroke(); break; }
    case 'crymouth': { // trembling inverted mouth, never the laugh shape
      g.fillStyle = mouthIn; g.beginPath();
      g.moveTo(206, MY + 34); g.quadraticCurveTo(256, MY - 18, 306, MY + 34);
      g.quadraticCurveTo(282, MY + 22, 256, MY + 30);
      g.quadraticCurveTo(230, MY + 22, 206, MY + 34); g.closePath(); g.fill();
      g.strokeStyle = lip; g.lineWidth = 6; g.beginPath();
      g.moveTo(202, MY + 38); g.quadraticCurveTo(256, MY - 24, 310, MY + 38); g.stroke(); break; }
    case 'grin': openMouth(156, 80, 1, 0.6); break;
    case 'laugh': openMouth(150, 92, 1, 1); break;
    case 'wail': openMouth(104, 100, 1, 1); break;
    case 'o': g.fillStyle = mouthIn; g.beginPath(); g.ellipse(256, MY + 8, 27, 36, 0, 0, 7); g.fill();
      g.strokeStyle = lip; g.lineWidth = 5; g.stroke();
      g.fillStyle = '#c96a72'; g.beginPath(); g.ellipse(256, MY + 30, 14, 8, 0, 0, 7); g.fill(); break;
    case 'yawn': g.fillStyle = mouthIn; g.beginPath(); g.ellipse(256, MY + 10, 36, 30, 0, 0, 7); g.fill();
      g.fillStyle = '#c96a72'; g.beginPath(); g.ellipse(256, MY + 27, 22, 11, 0, 0, 7); g.fill(); break;
    default: arcMouth(100, 40);
  }
  g.restore();
  if ((opts.kind === 'me' || opts.kind === 'ongTu') &&
      ['smile', 'grin', 'laugh', 'softsmile'].includes(P.mouth)) { // v45 warm adult smile creases
    g.strokeStyle = 'rgba(150,105,75,.5)'; g.lineWidth = 4;
    for (const dir of [-1, 1]) { g.beginPath();
      g.moveTo(256 + dir * 88, MY - 16);
      g.quadraticCurveTo(256 + dir * 100, MY + 2, 256 + dir * 90, MY + 18); g.stroke(); }
  }
  // talking mouth: only over closed-mouth expressions (open ones already
  // read). v44: keep the emotion's mouth shape while speaking -- a sad
  // character talks narrow with downturned corners, a smiling one wide and
  // shallow, determined through a teeth slit -- scaled per kind (baby/Ong Tu
  // smaller), instead of one generic oval erasing the expression.
  const mouth = opts.mouth || 0;
  if (mouth > 0.03 && ['smile', 'softsmile', 'bittersweet', 'worry', 'bitlip', 'small', 'flat', 'firm', 'resolve', 'frown', 'smirk', 'slant'].includes(P.mouth)) {
    const shape = { smile: [1.25, 0.72, -10], softsmile: [1.05, 0.66, -6], bittersweet: [0.95, 0.6, 2], worry: [0.85, 0.72, 10], bitlip: [0.9, 0.5, 4], small: [0.95, 0.8, -6], flat: [1, 1, 0],
      firm: [1.1, 0.42, 4], resolve: [1.15, 0.5, -2], frown: [0.82, 0.78, 14], smirk: [1.05, 0.7, -4],
      slant: [1, 0.8, 4] }[P.mouth];
    const ms = K.mouthScale || 1;
    g.save(); g.globalCompositeOperation = 'destination-out';
    g.beginPath(); g.ellipse(256, MY + 8, 82 * ms, 58 * ms, 0, 0, 7); g.fill(); g.restore();
    g.save(); g.translate(256, MY + shape[2] * mouth);
    g.scale(ms, ms); g.translate(-256, -MY);
    const smooth = x => { const k = Math.max(0, Math.min(1, x)); return k * k * (3 - 2 * k); };
    openMouth((52 + mouth * 54) * shape[0], (26 + mouth * 64) * shape[1],
      P.mouth === 'firm' ? 1 : smooth((mouth - 0.3) / 0.45), smooth((mouth - 0.25) / 0.5)); // v56 no teeth/tongue pop
    g.restore();
    if (P.mouth === 'frown' || P.mouth === 'worry' || P.mouth === 'firm') { // downturned corners stay
      g.strokeStyle = lip; g.lineWidth = 7; g.beginPath();
      const cw = (52 + mouth * 54) * shape[0] * ms / 2;
      g.moveTo(256 - cw, MY + 2); g.lineTo(256 - cw - 12 * ms, MY + 16 * ms);
      g.moveTo(256 + cw, MY + 2); g.lineTo(256 + cw + 12 * ms, MY + 16 * ms); g.stroke(); }
  }
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 16; // v51 3/4-profile faces stop smearing
  return t;
}

// ---- character builder: named cast, fixed identity ----
export const CAST = {
  // v75 warm/cool skin: peachier, more saturated skin so blue night hemi
  // does not turn faces corpse-grey and warm practicals do not go orange;
  // hierarchy kept (Linh/emBe palest, Ong Tu most weathered, npc duller).
  // v54 skin split under mixed light: Me deeper/cooler, Ong Tu weathered tan,
  // npc duller so leads stay brightest; Linh/emBe keep the palest skin.
  nam:   { skin: 0xf3ddc4, hair: 0x2456e0, hairStyle: 'spiky', top: 0xf4f4f6, topDark: 0x2456e0, stripes: true, pants: 0x2c3e63, shoes: 0xffffff },
  linh:  { skin: 0xf7e2c9, hair: 0xe85e9e, hairStyle: 'long',   top: 0xffffff, topDark: 0xe85e9e, pants: 0xf2e6d8, shoes: 0xe85e9e, skirt: 0x3a4a7a, clip: true },
  me:    { skin: 0xf0d8ba, hair: 0x2a211c, hairStyle: 'bun',    top: 0x2fa39a, topDark: 0x23857e, pants: 0xd9c9a8, shoes: 0x8a6a4a },
  ongTu: { skin: 0xeac093, hair: 0xcfcfcf, hairStyle: 'cap',    top: 0x4a7d4f, topDark: 0x3a653f, pants: 0x6b4a33, shoes: 0x3a2e26, beard: true },
  banSao:{ skin: 0xe8d2b6, hair: 0x1a3f9e, hairStyle: 'spiky', top: 0xdcdce2, topDark: 0x1a3f9e, stripes: true, pants: 0x24335a, shoes: 0xe8e8e8 },
  npc:   { skin: 0xead3b4, hair: 0x5a4030, hairStyle: 'fringe', top: 0x8a9ab8, topDark: 0x6a7a98, pants: 0x4a4f5e, shoes: 0x3a3a42 },
  emBe:  { skin: 0xf9e6cd, hair: 0x3a2a1c, hairStyle: 'fringe', top: 0xf2c41f, topDark: 0xd8a812, pants: 0xe86a8a, shoes: 0xffffff },
};

// job outfits: palette override + accessory built in buildCharacter via opts.job
export const JOBS = {
  vendor: { top: 0xf2b41f, topDark: 0xd89a12, pants: 0x6b4a33 },          // bán hàng: tạp dề + mũ lưỡi trai
  guard:  { top: 0x2c3e63, topDark: 0x1e2c48, pants: 0x24304a },          // bảo vệ: mũ kepi + huy hiệu
  police: { top: 0x2456a8, topDark: 0x1a3f7a, pants: 0x1e2c48 },          // công an (xanh)
  doctor: { top: 0xffffff, topDark: 0xd8dce4, pants: 0x9ab8c8 },          // bác sĩ: áo blouse + chữ thập đỏ
  teacher:{ top: 0x7a4a8e, topDark: 0x5e3870, pants: 0x3a2c44 },          // giáo viên: kính
  farmer: { top: 0x6e9a4f, topDark: 0x557a3c, pants: 0x7a6248 },          // nông dân: mũ rơm
  chef:   { top: 0xffffff, topDark: 0xe85e6e, pants: 0x4a4f5e },          // đầu bếp: mũ bếp
  student:{ top: 0xffffff, topDark: 0x2c3e63, pants: 0x2c3e63 },          // học sinh: khăn quàng đỏ
};

export function buildCharacter(kind = 'nam', expr = 'smile', opts = {}) {
  const base = CAST[kind] || CAST.npc;
  const P = { ...base, ...(opts.job && JOBS[opts.job] ? JOBS[opts.job] : {}), ...(opts.palette || {}) };
  if (opts.job) { P.stripes = false; P.skirt = opts.palette?.skirt ?? (kind === 'linh' ? base.skirt : undefined); }
  const root = new THREE.Group();
  const body = new THREE.Group(); root.add(body);
  // v27 contact shadow: vệt tối ellipse neo chân xuống đất (lý thuyết P1:
  // contact shadow bắt buộc). Nằm ở root (không theo body bob); player hạ
  // nó về mặt đất + làm nhạt/nhỏ khi nhân vật được bế lên cao.
  // v71 (role: shadow/contact-shadow director): the v70 blob was a hard-
  // edged uniform ellipse — a dark sticker under the feet that fought the
  // real directional shadow. Radial-gradient falloff (dense core at the
  // shoes, feathered rim) reads as contact darkness, not a decal.
  const shC = document.createElement('canvas'); shC.width = shC.height = 128;
  const shG = shC.getContext('2d');
  const grad = shG.createRadialGradient(64, 64, 4, 64, 64, 62);
  grad.addColorStop(0, 'rgba(16,12,28,0.92)');
  grad.addColorStop(0.45, 'rgba(16,12,28,0.55)');
  grad.addColorStop(0.78, 'rgba(16,12,28,0.20)');
  grad.addColorStop(1, 'rgba(16,12,28,0)');
  shG.fillStyle = grad; shG.fillRect(0, 0, 128, 128);
  const shTex = new THREE.CanvasTexture(shC);
  // v83 (role: contact-shadow overlap director): every blob sat at the
  // same y/renderOrder, so overlapping characters double-darkened into a
  // black puddle and coplanar planes could z-fight. polygonOffset pulls
  // the blob toward camera in depth only; player/envs compensate opacity
  // by pairwise overlap and jitter y by index.
  const contactShadow = new THREE.Mesh(new THREE.PlaneGeometry(1.42, 1.42),
    new THREE.MeshBasicMaterial({ map: shTex, transparent: true, opacity: 0.34, depthWrite: false,
      polygonOffset: true, polygonOffsetFactor: -2, polygonOffsetUnits: -2 }));
  contactShadow.rotation.x = -Math.PI / 2;
  contactShadow.scale.set(1.15, 0.5, 1);
  contactShadow.position.y = 0.02;
  contactShadow.renderOrder = 1;
  root.add(contactShadow);
  // v28 bụi chân: 4 vệt bụi mờ sau gót, chỉ hiện khi walk/run (poseCharacter
  // bật theo nhịp đáp chân, lệch pha từng vệt) — chạy chợ có hậu quả mặt đất,
  // rest tắt hẳn. Nằm ở root như contact shadow, không theo body bob.
  const dustPuffs = [];
  for (let i = 0; i < 4; i++) {
    const puff = new THREE.Mesh(new THREE.SphereGeometry(0.16, 12, 10),
      new THREE.MeshBasicMaterial({ color: 0xd8c8a8, transparent: true, opacity: 0, depthWrite: false }));
    puff.scale.set(1.3, 0.55, 1); puff.position.set(0, 0.07, -0.3);
    puff.renderOrder = 2; root.add(puff); dustPuffs.push(puff);
  }

  // legs (pivot at hip)
  const mkLeg = (side) => {
    const hip = new THREE.Group(); hip.position.set(0.17 * side, 0.92, 0);
    const thigh = rbox(0.30, 0.46, 0.34, P.pants, 0.06); thigh.position.y = -0.21; hip.add(thigh);
    const knee = new THREE.Group(); knee.position.y = -0.42; hip.add(knee);
    const shin = rbox(0.27, 0.42, 0.31, P.pants, 0.06); shin.position.y = -0.19; knee.add(shin);
    // v76 fabric: trouser cuff + knee crease strip (scale driven by knee bend
    // in applyFabric) so legs read as cloth, not rigid blocks hinged bare.
    const cuffP = rbox(0.29, 0.09, 0.33, new THREE.Color(P.pants).multiplyScalar(0.82).getHex(), 0.04);
    cuffP.position.y = -0.37; knee.add(cuffP);
    const kneeFold = rbox(0.24, 0.045, 0.03, new THREE.Color(P.pants).multiplyScalar(0.68).getHex(), 0.015);
    kneeFold.position.set(0, -0.02, 0.165); kneeFold.scale.y = 0.2; knee.add(kneeFold);
    hip.userData.kneeFold = kneeFold;
    const shoe = rbox(0.32, 0.16, 0.48, P.shoes, 0.06); shoe.position.set(0, -0.42, 0.06); knee.add(shoe);
    hip.userData.knee = knee;
    body.add(hip); return hip;
  };
  const legL = mkLeg(-1), legR = mkLeg(1);

  // torso: hoodie with pocket, zipper line, hood behind neck
  const torso = new THREE.Group(); torso.position.y = 0.92; body.add(torso);
  const chest = rbox(0.86, 0.92, 0.52, P.top, 0.10); chest.position.y = 0.46; torso.add(chest);
  if (P.stripes) {
    const sc = document.createElement('canvas'); sc.width = 256; sc.height = 256;
    const sg = sc.getContext('2d');
    sg.fillStyle = '#f4f4f6'; sg.fillRect(0, 0, 256, 256);
    sg.fillStyle = '#2456e0';
    for (let i = 0; i < 5; i++) sg.fillRect(0, 28 + i * 52, 256, 22);
    const st = new THREE.CanvasTexture(sc); st.colorSpace = THREE.SRGBColorSpace;
    const panel = new THREE.Mesh(new THREE.PlaneGeometry(0.8, 0.86),
      new THREE.MeshStandardMaterial({ map: st, roughness: 0.65 }));
    panel.position.set(0, 0.46, 0.265); torso.add(panel);
    const panelB = panel.clone(); panelB.position.z = -0.265; panelB.rotation.y = Math.PI; torso.add(panelB);
  }
  if (P.stripes) { /* striped shirt, no pocket */ }
  else if (P.tee) { // open jacket over tee (Bacon Hair archetype)
    const tee = rbox(0.46, 0.84, 0.06, P.tee, 0.03); tee.position.set(0, 0.46, 0.26); torso.add(tee);
  } else if (!P.skirt && (opts.job || !['me', 'ongTu', 'emBe'].includes(kind))) {
    const pocket = rbox(0.52, 0.30, 0.08, P.topDark, 0.04); pocket.position.set(0, 0.22, 0.27); torso.add(pocket);
  }
  let skirtPivot = null;
  if (P.skirt) {
    // v26 secondary: váy treo trên pivot ở eo để đung đưa trễ nhịp sau thân
    skirtPivot = new THREE.Group(); skirtPivot.position.y = 0.10; torso.add(skirtPivot);
    const skirt = new THREE.Mesh(new THREE.CylinderGeometry(0.52, 0.72, 0.42, 4), mat(P.skirt, 0.7));
    skirt.rotation.y = Math.PI / 4; skirt.position.y = -0.22; skirt.castShadow = true; skirtPivot.add(skirt);
    // v76 fabric: 8 pleat strips down the cone (alternating shade) — a smooth
    // cone reads as plastic; pleats catch light as the skirt sways.
    for (let i = 0; i < 8; i++) {
      const a = (i / 8) * Math.PI * 2 + Math.PI / 8;
      const pleat = rbox(0.035, 0.40, 0.02, new THREE.Color(P.skirt).multiplyScalar(i % 2 ? 0.78 : 1.12).getHex(), 0.01);
      pleat.position.set(Math.sin(a) * 0.60, -0.22, Math.cos(a) * 0.60);
      pleat.rotation.y = a; pleat.rotation.x = Math.cos(a) * 0.42; pleat.rotation.z = -Math.sin(a) * 0.42;
      skirtPivot.add(pleat);
    }
  }
  if (!P.tee && !P.skirt && !P.stripes && (opts.job || !['me', 'emBe'].includes(kind))) { const zip = box(0.045, 0.80, 0.02, P.topDark); zip.position.set(0, 0.50, 0.265); torso.add(zip); }
  const hem = rbox(0.88, 0.14, 0.54, P.topDark, 0.05); hem.position.y = 0.05; torso.add(hem);
  // v76 fabric: waist fold strip above the hem (deepens when torso bends,
  // driven in applyFabric) + side seams so the shirt has garment structure.
  const waistFold = rbox(0.70, 0.04, 0.025, new THREE.Color(P.top).multiplyScalar(0.72).getHex(), 0.012);
  waistFold.position.set(0, 0.16, 0.265); waistFold.scale.y = 0.25; torso.add(waistFold);
  for (const sd of [-1, 1]) {
    const seam = box(0.02, 0.78, 0.02, new THREE.Color(P.top).multiplyScalar(0.80).getHex());
    seam.position.set(0.40 * sd, 0.46, 0.24); torso.add(seam);
  }
  // v58 costume necklines: one garment silhouette per role, not one hoodie
  if (!opts.job && kind === 'nam') {
    const collar = rbox(0.48, 0.11, 0.07, P.topDark, 0.03); collar.position.set(0, 0.89, 0.26); torso.add(collar);
  } else if (!opts.job && kind === 'linh') {
    const collar = rbox(0.64, 0.17, 0.06, P.skirt, 0.03); collar.position.set(0, 0.83, 0.27); torso.add(collar);
    for (const sd of [-1, 1]) {
      const ribbon = rbox(0.16, 0.09, 0.05, P.topDark, 0.02);
      ribbon.position.set(0.09 * sd, 0.72, 0.28); ribbon.rotation.z = -0.5 * sd; torso.add(ribbon);
    }
  } else if (!opts.job && kind === 'me') {
    for (const sd of [-1, 1]) {
      const lapel = rbox(0.13, 0.34, 0.05, P.topDark, 0.02);
      lapel.position.set(0.11 * sd, 0.76, 0.27); lapel.rotation.z = 0.38 * sd; torso.add(lapel);
    }
    for (let i = 0; i < 3; i++) {
      const btn = new THREE.Mesh(new THREE.SphereGeometry(0.045, 12, 10), mat(0xf6ead9, 0.5));
      btn.position.set(0, 0.62 - i * 0.20, 0.28); btn.scale.z = 0.5; torso.add(btn);
    }
  } else if (!opts.job && kind === 'ongTu') {
    for (const sd of [-1, 1]) {
      const vest = rbox(0.25, 0.80, 0.05, P.topDark, 0.03);
      vest.position.set(0.30 * sd, 0.47, 0.265); torso.add(vest);
      const collar = rbox(0.16, 0.10, 0.05, 0xe8dcc0, 0.02);
      collar.position.set(0.12 * sd, 0.86, 0.27); collar.rotation.z = -0.45 * sd; torso.add(collar);
    }
  } else if (!opts.job && kind === 'emBe') {
    const bib = rbox(0.46, 0.44, 0.05, P.pants, 0.03); bib.position.set(0, 0.40, 0.27); torso.add(bib);
    for (const sd of [-1, 1]) {
      const strap = rbox(0.11, 0.36, 0.05, P.pants, 0.02);
      strap.position.set(0.16 * sd, 0.74, 0.27); torso.add(strap);
      const btn = new THREE.Mesh(new THREE.SphereGeometry(0.05, 12, 10), mat(0xffffff, 0.5));
      btn.position.set(0.16 * sd, 0.60, 0.30); btn.scale.z = 0.5; torso.add(btn);
    }
  }
  if (P.hood) {
    const hood = rbox(0.62, 0.42, 0.20, P.topDark, 0.09); hood.position.set(0, 0.92, -0.30); hood.rotation.x = 0.35; torso.add(hood);
    for (const s of [-1, 1]) {
      const string = box(0.035, 0.34, 0.035, 0xffffff); string.position.set(0.13 * s, 0.72, 0.28); string.rotation.z = 0.08 * s; torso.add(string);
    }
  }

  // arms (pivot at shoulder)
  const mkArm = (side) => {
    const sh = new THREE.Group(); sh.position.set(0.55 * side, 1.72, 0);
    const upper = rbox(0.27, 0.46, 0.30, P.top, 0.09); upper.position.y = -0.20; sh.add(upper);
    const elbow = new THREE.Group(); elbow.position.y = -0.42; sh.add(elbow);
    const fore = rbox(0.24, 0.38, 0.27, P.top, 0.08); fore.position.y = -0.16; elbow.add(fore);
    // v76 fabric: inner-elbow crease strip, deepens with elbow bend.
    const elbowFold = rbox(0.20, 0.04, 0.025, new THREE.Color(P.top).multiplyScalar(0.70).getHex(), 0.012);
    elbowFold.position.set(0, -0.03, 0.145); elbowFold.scale.y = 0.2; elbow.add(elbowFold);
    sh.userData.elbowFold = elbowFold;
    const cuff = rbox(0.26, 0.12, 0.29, P.topDark, 0.05); cuff.position.y = -0.32; elbow.add(cuff);
    const hand = rbox(0.24, 0.24, 0.26, P.skin, 0.09); hand.position.y = -0.46; elbow.add(hand);
    // v70 (role: hand/prop contact director): a thumb nub on the inner-front
    // edge so a grip reads as fingers wrapping the prop, not a skin cube
    // butting against it; palm orientation is set per grip in applyGrip.
    const thumb = rbox(0.09, 0.17, 0.10, P.skin, 0.04);
    thumb.position.set(-0.13 * side, -0.44, 0.13); thumb.rotation.z = 0.35 * side; elbow.add(thumb);
    elbow.userData.hand = hand;
    elbow.rotation.x = -0.12; // slight natural bend
    sh.rotation.z = 0.10 * side;
    sh.userData.elbow = elbow;
    body.add(sh); return sh;
  };
  const armL = mkArm(-1), armR = mkArm(1);

  // head: rounded cube + face decal + hair
  const headG = new THREE.Group(); headG.position.y = 1.92; body.add(headG);
  const head = rbox(0.78, 0.74, 0.74, P.skin, 0.13); head.position.y = 0.37; headG.add(head);
  const skinCss = '#' + P.skin.toString(16).padStart(6, '0');
  // v54 lighting/colour: emissive floor (emissiveMap = same decal, transparent
  // canvas is black there so no halo) keeps ink/shine/blush readable in night
  // and lamp-off scenes; matte roughness kills the point-light specular wash
  // across the eyes. Ink is dark so the lift lands on shine/blush/tear.
  const faceMat = () => new THREE.MeshStandardMaterial({ roughness: 0.85, transparent: true,
    emissive: 0x5a4638, // v75 warm emissive floor (was neutral grey wash)
    depthWrite: false, polygonOffset: true, polygonOffsetFactor: -2 });
  // v53 avatar decal wraps the head: cylinder segment, not a flat mask.
  // r=0.935 centre z=-0.55 -> front z=0.385, eye x=+-0.13 z=0.376 (proud of
  // the 0.37 head front), edge x=+-0.34 z=0.321 wrapping toward the ears.
  const faceGeo = (dz) => new THREE.CylinderGeometry(0.935, 0.935, 0.69, 24, 1, true, -0.373, 0.746)
    .translate(0, 0, -0.55 + dz);
  const face = new THREE.Mesh(faceGeo(0), faceMat());
  face.material.map = face.material.emissiveMap = faceTexture(expr, skinCss, { kind });
  face.position.set(0, 0.37, 0); face.renderOrder = 3; headG.add(face);
  const facePrev = new THREE.Mesh(faceGeo(0.002), faceMat());
  facePrev.position.set(0, 0.37, 0); facePrev.renderOrder = 4; facePrev.visible = false; headG.add(facePrev);
  // v53 neck: head no longer floats above the torso (static in body so a
  // head tilt pivots over it instead of tearing away)
  const neck = new THREE.Mesh(new THREE.CylinderGeometry(0.155, 0.17, 0.20, 16),
    mat(new THREE.Color(P.skin).multiplyScalar(0.93).getHex(), 0.65));
  neck.position.set(0, 1.87, 0); neck.castShadow = true; body.add(neck);
  // v43 ears: a head without ears is a block, not a person (folk-tale role)
  const earCol = new THREE.Color(P.skin).multiplyScalar(0.92).getHex();
  for (const s of [-1, 1]) {
    const ear = rbox(0.10, kind === 'emBe' ? 0.16 : 0.21, 0.17, earCol, 0.045);
    ear.position.set(0.415 * s, 0.34, 0.04); headG.add(ear);
  }
  const hairMat = P.hair;
  let hairPivot = null;
  // v77 fringe/hairline director: fringe pieces hang from a pivot at the
  // hairline so they lag a head turn instead of being welded to the skull;
  // side/back hair stays skull-fixed. Pivot y=0.80, z=0.30 (hairline top).
  const fringePivot = new THREE.Group(); fringePivot.position.set(0, 0.80, 0.30); headG.add(fringePivot);
  const addFringe = (m) => { m.position.y -= 0.80; m.position.z -= 0.30; fringePivot.add(m); return m; };
  if (P.hairStyle === 'spiky') {
    const cap = rbox(0.86, 0.30, 0.82, hairMat, 0.13); cap.position.set(0, 0.70, -0.03); headG.add(cap);
    const shades = [hairMat, new THREE.Color(hairMat).multiplyScalar(1.25).getHex(), new THREE.Color(hairMat).multiplyScalar(0.8).getHex()];
    for (let i = 0; i < 6; i++) {
      const spike = new THREE.Mesh(new THREE.ConeGeometry(0.17, 0.52 - Math.abs(i - 2.5) * 0.06, 5), mat(shades[i % 3], 0.55));
      spike.position.set(-0.36 + i * 0.145, 0.98, 0.16 - Math.abs(i - 2.5) * 0.05);
      spike.rotation.z = (i - 2.5) * -0.22; spike.rotation.x = -0.25; spike.castShadow = true; headG.add(spike);
    }
    for (let i = 0; i < 5; i++) {
      const fringe = rbox(0.19, 0.20 - (i % 2) * 0.05, 0.13, shades[i % 3], 0.05);
      fringe.position.set(-0.34 + i * 0.17, 0.70 - (i % 2) * 0.03, 0.37);
      fringe.rotation.z = (i - 2) * 0.12; addFringe(fringe);
    }
    for (const s of [-1, 1]) {
      const side = rbox(0.12, 0.44, 0.7, hairMat, 0.05); side.position.set(0.41 * s, 0.5, -0.02); headG.add(side);
    }
    const back = rbox(0.8, 0.52, 0.13, hairMat, 0.06); back.position.set(0, 0.44, -0.38); headG.add(back);
  } else if (P.hairStyle === 'bacon') {
    // layered shaggy strips, two brown shades (existing Bacon Hair archetype)
    const shades = [hairMat, 0x96603a, 0x6b4022, 0xa87244];
    const cap = rbox(0.86, 0.34, 0.82, hairMat, 0.13); cap.position.set(0, 0.70, -0.03); headG.add(cap);
    for (let i = 0; i < 5; i++) {
      const strip = rbox(0.20, 0.34 - (i % 2) * 0.09, 0.13, shades[i % 4], 0.05);
      strip.position.set(-0.34 + i * 0.17, 0.56 - (i % 2) * 0.045, 0.37);
      strip.rotation.z = (i - 2) * 0.10; addFringe(strip);
    }
    for (const s of [-1, 1]) {
      for (let i = 0; i < 3; i++) {
        const strip = rbox(0.12, 0.40 - i * 0.07, 0.24, shades[(i + (s > 0 ? 1 : 0)) % 4], 0.05);
        strip.position.set(0.41 * s, 0.52 - i * 0.03, 0.22 - i * 0.24); headG.add(strip);
      }
      const back = rbox(0.80, 0.55, 0.13, hairMat, 0.06); back.position.set(0, 0.42, -0.38); headG.add(back);
    }
  } else if (P.hairStyle === 'fringe') {
    const cap = rbox(0.84, 0.30, 0.80, hairMat, 0.12); cap.position.set(0, 0.72, -0.02); headG.add(cap);
    for (const sd of [-1, 1]) {
      const fringe = rbox(0.42, kind === 'emBe' ? 0.14 : 0.24, 0.14, hairMat, 0.06);
      fringe.position.set(0.21 * sd, kind === 'emBe' ? 0.74 : 0.62, 0.36);
      fringe.rotation.z = 0.10 * sd; addFringe(fringe);
    }
    const sweep = rbox(kind === 'emBe' ? 0.26 : 0.40, 0.16, 0.14, hairMat, 0.06); sweep.position.set(0.28, kind === 'emBe' ? 0.70 : 0.57, 0.37); sweep.rotation.z = kind === 'emBe' ? -0.22 : -0.35; addFringe(sweep); // v53 add() was inside the v46 comment; npc sweep raised off the brow
    for (const s of [-1, 1]) { const side = rbox(0.12, 0.42, 0.72, hairMat, 0.05); side.position.set(0.40 * s, 0.52, -0.02); headG.add(side); }
    if (kind === 'emBe') { // v52 baby tuft: reads 'baby' from side/back at 0.55 scale
      const tuft = new THREE.Mesh(new THREE.ConeGeometry(0.15, 0.40, 8), mat(hairMat, 0.55));
      tuft.position.set(0.10, 1.00, 0.14); tuft.rotation.z = -0.45; tuft.rotation.x = -0.3;
      tuft.castShadow = true; headG.add(tuft);
    }
  } else if (P.hairStyle === 'long') {
    const cap = rbox(0.86, 0.34, 0.82, hairMat, 0.13); cap.position.set(0, 0.70, -0.03); headG.add(cap);
    // v26 secondary: tóc sau + tóc bên treo pivot ở đỉnh đầu, vung trễ 0,1-0,2s
    hairPivot = new THREE.Group(); hairPivot.position.set(0, 0.62, -0.10); headG.add(hairPivot);
    const back = rbox(0.80, 1.05, 0.18, hairMat, 0.08); back.position.set(0, -0.57, -0.26); hairPivot.add(back);
    for (const s of [-1, 1]) {
      const side = rbox(0.12, 0.85, 0.30, hairMat, 0.06); side.position.set(0.44 * s, -0.34, 0.09); hairPivot.add(side);
      const tip = rbox(0.09, 0.30, 0.22, hairMat, 0.04); tip.position.set(0.44 * s, -0.86, 0.09); tip.rotation.z = -0.08 * s; hairPivot.add(tip);
    }
    for (const sd of [-1, 1]) {
      const fringe = rbox(0.40, 0.19, 0.12, hairMat, 0.06);
      fringe.position.set(0.20 * sd, 0.70, 0.37); fringe.rotation.z = 0.13 * sd; addFringe(fringe);
    }
    if (P.clip) {
      const star = new THREE.Mesh(new THREE.OctahedronGeometry(0.095), // v52 marker; v60 off the forehead, dimmer
        new THREE.MeshStandardMaterial({ color: 0xffd23e, roughness: 0.3, emissive: 0x332600 }));
      star.position.set(0.42, 0.60, 0.28); star.scale.z = 0.45; headG.add(star);
    }
  } else if (P.hairStyle === 'bun') {
    const cap = rbox(0.84, 0.32, 0.80, hairMat, 0.12); cap.position.set(0, 0.70, -0.03); headG.add(cap);
    const bun = new THREE.Mesh(new THREE.SphereGeometry(0.23, 24, 18), mat(hairMat));
    bun.position.set(0, 1.00, -0.10); bun.castShadow = true; headG.add(bun);
    for (const sd of [-1, 1]) {
      const fringe = rbox(0.40, 0.17, 0.12, hairMat, 0.06);
      fringe.position.set(0.20 * sd, 0.72, 0.37); fringe.rotation.z = 0.11 * sd; addFringe(fringe);
    }
    for (const s of [-1, 1]) { const wisp = rbox(0.11, 0.52, 0.20, hairMat, 0.05); wisp.position.set(0.42 * s, 0.42, 0.22); headG.add(wisp); }
    if (kind === 'me') { // v52 silver streak: age reads in the first 3 seconds, no skull lines
      const streak = rbox(0.09, 0.20, 0.15, 0x9a9286, 0.04);
      streak.position.set(-0.24, 0.72, 0.37); streak.rotation.z = 0.18; addFringe(streak);
      const streak2 = rbox(0.08, 0.30, 0.13, 0x8f8678, 0.04);
      streak2.position.set(-0.40, 0.56, 0.24); streak2.rotation.z = 0.10; headG.add(streak2);
    }
  } else if (P.hairStyle === 'cap') {
    const capTop = rbox(0.86, 0.20, 0.82, 0x5a5f6b, 0.09); capTop.position.set(0, 0.76, -0.02); headG.add(capTop);
    const brim = rbox(0.70, 0.07, 0.26, 0x4a4f5a, 0.03); brim.position.set(0, 0.73, 0.46); headG.add(brim);
    const band = rbox(0.88, 0.07, 0.84, 0x3a653f, 0.03); band.position.set(0, 0.67, -0.02); headG.add(band);
    const button = new THREE.Mesh(new THREE.SphereGeometry(0.07, 14, 10), mat(0x4a4f5a, 0.6));
    button.position.set(0, 0.87, -0.02); button.scale.y = 0.6; headG.add(button);
    for (const s of [-1, 1]) { const side = rbox(0.10, 0.30, 0.66, hairMat, 0.04); side.position.set(0.40 * s, 0.48, -0.04); headG.add(side); }
  }
  // v77 temple corners: fringe slabs end at x=+-0.40/z~0.37 while side hair
  // fronts sit at z=0.24-0.34, so a head turn (eyeline yaw to ~41deg) opened
  // a skin notch at each temple and the hairline read as a flat helmet edge.
  // Angled corner wedges bridge fringe->side hair; a tapered sideburn point
  // in front of the ear gives the hairline a shaped end instead of a slab cut.
  {
    const templeCol = new THREE.Color(hairMat).multiplyScalar(0.88).getHex();
    const ty = P.hairStyle === 'cap' ? 0.56 : kind === 'emBe' ? 0.66 : 0.60;
    for (const sd of [-1, 1]) {
      const wedge = rbox(0.16, 0.30, 0.16, templeCol, 0.06);
      wedge.position.set(0.40 * sd, ty, 0.30); wedge.rotation.y = -0.62 * sd;
      wedge.rotation.z = 0.10 * sd; headG.add(wedge);
      if (P.hairStyle !== 'long' && P.hairStyle !== 'bun') { // long/bun wisps already frame the ear
        const burn = rbox(0.09, kind === 'emBe' ? 0.18 : 0.26, 0.13, templeCol, 0.04);
        burn.position.set(0.425 * sd, ty - 0.24, 0.20); burn.rotation.z = 0.16 * sd;
        burn.rotation.y = -0.35 * sd; headG.add(burn);
      }
    }
  }
  if (P.beard) { // v43 rounded beard mass + moustache framing the mouth
    const beardMat = mat(0xdcdcdc, 0.85);
    const beard = new THREE.Mesh(new THREE.SphereGeometry(1, 20, 16), beardMat);
    beard.scale.set(0.27, 0.165, 0.10); beard.position.set(0, -0.095, 0.30); beard.castShadow = true; headG.add(beard); // v57 top y=0.07 clears smile arc
    const beardTip = new THREE.Mesh(new THREE.SphereGeometry(1, 18, 14), mat(0xcfcfcf, 0.85));
    beardTip.scale.set(0.19, 0.155, 0.09); beardTip.position.set(0, -0.16, 0.295); // v57 lowered with beard; v44 overlaps main mass
    beardTip.castShadow = true; headG.add(beardTip);
    for (const s of [-1, 1]) {
      const mo = new THREE.Mesh(new THREE.SphereGeometry(1, 16, 12), beardMat);
      mo.scale.set(0.115, 0.04, 0.05); mo.position.set(0.105 * s, 0.262, 0.37);
      mo.rotation.z = -0.28 * s; mo.castShadow = true; headG.add(mo);
    }
  }

  // ---- job accessories (opts.job) ----
  const job = opts.job;
  if (job === 'vendor') {
    const apron = rbox(0.66, 0.78, 0.05, 0x2fa39a, 0.03); apron.position.set(0, 0.42, 0.29); torso.add(apron);
    const capTop = rbox(0.84, 0.18, 0.80, 0xe85e6e, 0.08); capTop.position.set(0, 0.80, -0.02); headG.add(capTop);
    const brim = rbox(0.66, 0.06, 0.28, 0xc84a58, 0.03); brim.position.set(0, 0.78, 0.48); brim.rotation.x = -0.12; brim.name = 'faceShade'; headG.add(brim); // v60 no shadow band on brows
  } else if (job === 'guard' || job === 'police') {
    const capTop = rbox(0.86, 0.24, 0.82, job === 'police' ? 0x1a3f7a : 0x1e2c48, 0.09); capTop.position.set(0, 0.80, -0.02); headG.add(capTop);
    const band = rbox(0.88, 0.09, 0.84, 0xf2b41f, 0.04); band.position.set(0, 0.69, -0.02); headG.add(band);
    const brim = rbox(0.68, 0.06, 0.27, 0x14141c, 0.03); brim.position.set(0, 0.75, 0.48); brim.rotation.x = -0.12; brim.name = 'faceShade'; headG.add(brim); // v60 was y=0.66 over the brows
    const badge = new THREE.Mesh(new THREE.OctahedronGeometry(0.09),
      new THREE.MeshStandardMaterial({ color: 0xffd23e, roughness: 0.3, emissive: 0x664d00 }));
    badge.position.set(-0.24, 0.66, 0.30); badge.scale.z = 0.4; torso.add(badge);
    const belt = rbox(0.90, 0.13, 0.56, 0x14141c, 0.04); belt.position.y = 0.10; torso.add(belt);
  } else if (job === 'doctor') {
    const coatL = rbox(0.30, 0.86, 0.05, 0xffffff, 0.03); coatL.position.set(-0.27, 0.44, 0.29); torso.add(coatL);
    const coatR = coatL.clone(); coatR.position.x = 0.27; torso.add(coatR);
    const crossV = box(0.10, 0.30, 0.03, 0xe83e4e); crossV.position.set(0.27, 0.68, 0.33); torso.add(crossV);
    const crossH = box(0.26, 0.10, 0.03, 0xe83e4e); crossH.position.set(0.27, 0.68, 0.33); torso.add(crossH);
    // v60 mask rests under the chin on ear straps: mouth/expression visible,
    // red cross + coat still read doctor (mask was covering the mouth outright)
    const mask = rbox(0.50, 0.20, 0.06, 0xb8e0f0, 0.05); mask.position.set(0, -0.07, 0.34); mask.rotation.x = 0.25; headG.add(mask);
    for (const s of [-1, 1]) {
      const strap = box(0.03, 0.03, 0.34, 0xd8ecf4);
      strap.position.set(0.30 * s, 0.02, 0.20); strap.rotation.y = 0.35 * s; headG.add(strap);
    }
  } else if (job === 'teacher') {
    // v60 lenses centred on the eyes (x=+-0.128, y=0.365), temple arms to ears
    for (const s of [-1, 1]) {
      const lens = new THREE.Mesh(new THREE.TorusGeometry(0.115, 0.022, 8, 24), mat(0x2a211c, 0.4));
      lens.position.set(0.135 * s, 0.375, 0.40); headG.add(lens);
      const temple = box(0.03, 0.03, 0.36, 0x2a211c);
      temple.position.set(0.33 * s, 0.42, 0.22); temple.rotation.y = 0.28 * s; headG.add(temple);
    }
    const bridge = box(0.08, 0.035, 0.04, 0x2a211c); bridge.position.set(0, 0.40, 0.40); headG.add(bridge);
    const book = rbox(0.42, 0.56, 0.09, 0xe85e6e, 0.03); book.position.set(0, -0.52, 0.15); book.rotation.x = -0.15; armL.userData.elbow.add(book); // v60 in the hand, not floating by the arm
  } else if (job === 'farmer') {
    const brim = new THREE.Mesh(new THREE.CylinderGeometry(0.64, 0.68, 0.07, 24), mat(0xe8c85e, 0.9));
    brim.position.set(0, 0.80, 0); brim.name = 'faceShade'; headG.add(brim); // v60 smaller/raised, no face shadow
    const crown = new THREE.Mesh(new THREE.CylinderGeometry(0.40, 0.46, 0.30, 24), mat(0xdcb84e, 0.9));
    crown.position.set(0, 0.90, 0); crown.castShadow = true; headG.add(crown);
  } else if (job === 'chef') {
    const band = new THREE.Mesh(new THREE.CylinderGeometry(0.46, 0.48, 0.26, 24), mat(0xffffff, 0.8));
    band.position.set(0, 0.82, 0); band.castShadow = true; headG.add(band);
    const puff = new THREE.Mesh(new THREE.SphereGeometry(0.48, 20, 16), mat(0xffffff, 0.85));
    puff.position.set(0, 1.10, 0); puff.scale.y = 0.78; puff.castShadow = true; headG.add(puff);
    const scarf = rbox(0.50, 0.16, 0.06, 0xe85e6e, 0.04); scarf.position.set(0, 0.86, 0.28); torso.add(scarf);
  } else if (job === 'student') {
    const scarf = new THREE.Mesh(new THREE.ConeGeometry(0.26, 0.52, 4), mat(0xe83e4e, 0.7));
    scarf.rotation.x = Math.PI; scarf.rotation.y = Math.PI / 4; scarf.scale.z = 0.35;
    scarf.position.set(0, 0.62, 0.30); scarf.castShadow = true; torso.add(scarf);
  }

  root.userData = { body, torso, headG, armL, armR, legL, legR,
    elbowL: armL.userData.elbow, elbowR: armR.userData.elbow,
    handL: armL.userData.elbow.userData.hand, handR: armR.userData.elbow.userData.hand,
    kneeL: legL.userData.knee, kneeR: legR.userData.knee,
    face, facePrev, skinCss, kind, job: job || null, hairPivot, fringePivot, skirtPivot, contactShadow, dustPuffs, exprNow: expr, faceCache: new Map(), faceKey: '',
    hem, waistFold, elbowFoldL: armL.userData.elbowFold, elbowFoldR: armR.userData.elbowFold,
    kneeFoldL: legL.userData.kneeFold, kneeFoldR: legR.userData.kneeFold };
  root.traverse(o => { if (o.isMesh && o !== contactShadow && !dustPuffs.includes(o)) { o.castShadow = o.name !== 'faceShade'; o.receiveShadow = true; } }); // v60 brims must not shadow the face
  // v100 contour hull: fresnel alone measured almost nothing (lowFrac
  // 0.234 -> 0.232) because a blocky figure's silhouette pixels are mostly
  // its FRONT faces (normal toward camera, fresnel ~0); the grazing side
  // faces are a sliver. A back-face hull displaced 0.016u along normals
  // (~5px at the 1080 framebuffer) puts a real dark contour around every
  // solid part -- the toon separation the probe says is missing -- while
  // identity colours, face decal and small/thin detail (buttons, zip,
  // pleats, glasses) stay untouched. Crowd opts out (opts.outline=false):
  // backdrop figures keep the v26 haze separation and half the draw calls.
  let outlineCount = 0;
  if (opts.outline !== false) {
    const parts = [];
    root.traverse(o => { if (o.isMesh) parts.push(o); });
    for (const o of parts) {
      if (o === contactShadow || o === face || o === facePrev || dustPuffs.includes(o)) continue;
      const mt = o.material;
      if (!mt || !mt.isMeshStandardMaterial || mt.transparent) continue;
      o.geometry.computeBoundingBox();
      const sz = o.geometry.boundingBox.getSize(new THREE.Vector3());
      if (Math.max(sz.x, sz.y, sz.z) < 0.18 || Math.min(sz.x, sz.y, sz.z) < 0.035) continue;
      const hull = new THREE.Mesh(o.geometry, OUTLINE_MAT);
      hull.name = 'contourHull';
      o.add(hull);
      outlineCount++;
    }
  }
  root.userData.outlineCount = outlineCount;
  return root;
}

// ---- dynamic face: cached textures per expr|blink|mouth bucket (no per-frame canvas) ----
// v44 acting timing: fade runs on SCENE time (tSec), never wall clock, so a
// render/scrub is deterministic and no ghost double-face lingers. Duration
// by target emotion: shock/scared/scream/laugh/cry snap (reaction), sad/
// sleepy/blank dissolve slowly (thought), the rest in between. A time jump
// >0.5s is a cut/scrub: no fade at all. Actors blink on a thought-change,
// except wide-eyed shock/scared/scream which must stare.
const FACE_FADE = { shock: 0.07, scream: 0.07, scared: 0.09, laugh: 0.09, cry: 0.10,
  angry: 0.11, grin: 0.12, sad: 0.32, sleepy: 0.34, blank: 0.28, embarrassed: 0.22,
  worried: 0.26, hesitant: 0.18, tender: 0.30, bittersweet: 0.34 }; // v50 beat registers dissolve like thoughts
export function setFaceState(char, expr, blink = 0, mouth = 0, tSec, gazeX = 0, gazeY = 0, meta = null) {
  const u = char.userData;
  const t = (tSec !== undefined && tSec !== null) ? tSec : (u.faceT ?? 0);
  const dt = t - (u.faceT ?? t);
  const cut = Math.abs(dt) > 0.5;
  u.faceT = t;
  // v98 (role: expression-timeline director): the fade/thought-blink used
  // to start when a setTime call first OBSERVED the expression change, so
  // the same T showed a different face depending on scrub history
  // (probe: 5/100 samples differed direct-vs-sequential, incl. a ghost
  // fade present in one and absent in the other) and a chunked render
  // restarting mid-scene would re-time every beat. Player now passes the
  // authored change time + previous expression (meta), making fade and
  // thought-blink pure functions of scene time. Legacy callers without
  // meta keep the observed-change behaviour.
  const pure = meta && meta.changeT !== undefined && meta.prevExpr && meta.prevExpr !== expr;
  const prevExpr = pure ? meta.prevExpr : u.exprNow;
  const exprChanged = prevExpr && prevExpr !== expr && u.face.material.map;
  if (pure || exprChanged) {
    u.faceChangeT = pure ? meta.changeT : t;
    u.faceFadeDur = FACE_FADE[expr] ?? 0.16;
    // v48 valence flip needs an appraisal beat: sad->joy / fear->resolve /
    // joy->sad hold the thought-blink longer, same-valence swaps stay snappy
    const NEG = ['sad', 'cry', 'scared', 'shock', 'scream', 'angry', 'worried', 'hesitant'];
    const POS = ['smile', 'grin', 'laugh', 'proud', 'love', 'tender', 'bittersweet'];
    const flip = (NEG.includes(prevExpr) && (POS.includes(expr) || expr === 'determined'))
      || (POS.includes(prevExpr) && NEG.includes(expr));
    u.faceBlinkDur = flip ? 0.20 : 0.16; // v59 shorter hold: eyes reopen while fade finishes
    if (flip) u.faceFadeDur = Math.max(u.faceFadeDur, 0.26);
  }
  // blink on the thought-change (first ~140ms), never over wide eyes
  let bl = blink;
  if (['shock', 'scared', 'scream'].includes(expr)) bl *= 0.2;
  else if ((pure || !cut) && u.faceChangeT !== undefined) {
    const e = t - u.faceChangeT, bd = u.faceBlinkDur || 0.14;
    if (e >= 0 && e < bd) { const q = e / bd; bl = Math.max(bl, Math.sin(Math.pow(q, 0.72) * Math.PI)); } // v59 peak ~35%, open early
  }
  const b = Math.round(Math.max(0, Math.min(1, bl)) * 4) / 4;
  const m = Math.round(Math.max(0, Math.min(1, mouth)) * 12) / 12; // v59 finer talk steps, no stepping at 2x
  const gx = Math.round(Math.max(-1, Math.min(1, gazeX)) * 2) / 2; // v69 iris theo eyeline, bucket 0.5
  const gy = Math.round(Math.max(-1, Math.min(1, gazeY)) * 2) / 2;
  const key = `${expr}|${b}|${m}|${gx}|${gy}`;
  const texFor = (ex, bb, mm) => {
    const k2 = `${ex}|${bb}|${mm}|${gx}|${gy}`;
    if (!u.faceCache.has(k2)) {
      if (u.faceCache.size > 192) { for (const tx of u.faceCache.values()) tx.dispose(); u.faceCache.clear(); }
      u.faceCache.set(k2, faceTexture(ex, u.skinCss, { kind: u.kind, blink: bb, mouth: mm, lookX: gx, lookY: gy }));
    }
    return u.faceCache.get(k2);
  };
  if (pure && u.facePrev) {
    // ghost of the authored previous expression, opacity from T alone
    const k = (t - meta.changeT) / (u.faceFadeDur || 0.16);
    if (k >= 0 && k < 1) {
      const q = Math.min(1, k * 1.25);
      u.facePrev.material.map = u.facePrev.material.emissiveMap = texFor(meta.prevExpr, 0, 0);
      u.facePrev.material.opacity = 1 - q * q * (3 - 2 * q); // v59 front-loaded
      u.facePrev.visible = true; u.facePrev.material.needsUpdate = true;
    } else { u.facePrev.visible = false; u.facePrev.material.opacity = 0; }
  } else if (u.facePrev && u.facePrev.visible) {
    const k = cut ? 1 : (t - (u.faceFadeT ?? t)) / (u.faceFadeDur || 0.16);
    if (k >= 1 || k < 0) { u.facePrev.visible = false; u.facePrev.material.opacity = 0; }
    else { const q = Math.min(1, k * 1.25); u.facePrev.material.opacity = 1 - q * q * (3 - 2 * q); }
  }
  if (u.faceKey === key) { u.exprNow = expr; return; }
  u.faceKey = key; u.exprNow = expr;
  const tex = texFor(expr, b, m);
  if (!pure && exprChanged && u.facePrev && !cut) {
    u.facePrev.material.map = u.facePrev.material.emissiveMap = u.face.material.map;
    u.facePrev.material.opacity = 1; u.facePrev.visible = true;
    u.facePrev.material.needsUpdate = true; u.faceFadeT = t;
  } else if (!pure && cut && u.facePrev) { u.facePrev.visible = false; u.facePrev.material.opacity = 0; }
  u.face.material.map = u.face.material.emissiveMap = tex;
  u.face.material.needsUpdate = true;
}
export function setExpr(char, expr) { setFaceState(char, expr, 0, 0); }

// Easing: anime.js + wobble spring via motion.js (no elastic/bounce jitter)
const clamp01 = v => Math.max(0, Math.min(1, v));
const seg = (t, a, b) => clamp01((t - a) / Math.max(1e-6, b - a)); // timeline segment 0..1
const pulse = (t, a, b) => { const x = seg(t, a, b); return Math.sin(Ease.smoother(x) * Math.PI); }; // smootherstep blend        // 0->1->0 inside [a,b]

// v78 (role: breath/blink director in silence): blink was a metronome --
// one fixed period per seed forever, double-blink every 4th cycle, same
// rate in shock as in calm, and poseRest had no breath at all (v4 removed
// it), so long idle holds read as statues that blink on schedule.
// Fix: per-cycle hashed intervals (2.2-5.0s), hashed double-blinks, and
// emotion-aware rate/depth/duration; breath returns as a slow cycle with
// inhale/hold/exhale/REST (flat pause = rest->action->stop safe, amp is
// ~1cm/0.01rad, no continuous shake), sighs for sad/cry, shallow-fast
// for scared, near-held for shock. Deterministic in T: renders repeat.
const hash01 = (n) => { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); };
export function blinkAt(T, seed = 0, expr = '') {
  const wide = expr === 'shock' || expr === 'scream';
  const scale = wide ? 1.9 : expr === 'scared' ? 0.62 : (expr === 'sad' || expr === 'cry') ? 1.3
    : expr === 'sleepy' ? 0.8 : 1;
  const dur = (expr === 'sad' || expr === 'cry') ? 0.28 : expr === 'sleepy' ? 0.34 : 0.18; // v59 base survives 2x
  const amp = wide ? 0.22 : expr === 'scared' ? 0.5 : ['laugh','grin','love'].includes(expr) ? 0.55 : 1;
  const one = (x) => { const ph = x / dur;
    return (ph < 0 || ph >= 1) ? 0 : ph < 0.32 ? ph / 0.32 : 1 - (ph - 0.32) / 0.68; };
  let start = 0.5 + hash01(seed * 13 + 999) * 1.9; // no blink glued to the scene cut
  for (let i = 0; i < 240; i++) {
    const local = T - start;
    if (local < -0.01) return 0;
    if (local < dur + 0.55) {
      let v = one(local);
      if (hash01(seed * 31 + i * 17 + 7) < 0.16) v = Math.max(v, one(local - dur - 0.14) * 0.8);
      return v * amp;
    }
    start += (2.2 + hash01(seed * 31 + i * 17) * 2.8) * scale;
    if (start > T + 6) return 0;
  }
  return 0;
}
// breath cycle: returns {k: chest rise 0..1, sigh: 0..1 exhale-drop}
export function breathAt(T, seed = 0, expr = '') {
  const base = expr === 'sleepy' ? 5.2 : (expr === 'sad' || expr === 'cry') ? 4.6
    : expr === 'scared' ? 1.9 : (expr === 'shock' || expr === 'scream') ? 2.6
    : (expr === 'angry' || expr === 'determined') ? 2.9 : expr === 'laugh' ? 2.3 : 3.9;
  const amp = (expr === 'shock' || expr === 'scream') ? 0.25 : expr === 'scared' ? 0.5
    : expr === 'sleepy' ? 1.3 : (expr === 'sad' || expr === 'cry') ? 1.1 : expr === 'laugh' ? 0.7 : 1;
  let start = -hash01(seed * 7 + 41) * base; // cast out of phase with each other
  for (let i = 0; i < 240; i++) {
    const cyc = base * (0.82 + hash01(seed * 19 + i * 23) * 0.42);
    if (T < start + cyc) {
      const ph = (T - start) / cyc;
      const sm = (x) => { x = Math.max(0, Math.min(1, x)); return x * x * (3 - 2 * x); };
      let k = ph < 0.38 ? sm(ph / 0.38) : ph < 0.48 ? 1 : ph < 0.82 ? 1 - sm((ph - 0.48) / 0.34) : 0;
      let sigh = 0;
      if ((expr === 'sad' || expr === 'cry' || expr === 'bittersweet') && hash01(seed * 19 + i * 23 + 5) < 0.32 && ph >= 0.48 && ph < 0.95)
        sigh = Math.sin(sm((ph - 0.48) / 0.47) * Math.PI);
      return { k: k * amp, sigh };
    }
    start += cyc;
  }
  return { k: 0, sigh: 0 };
}
// v79 (role: weight-shift / standing-leg director): poseRest leaned on
// one leg chosen by seed parity and kept that exact lean, bent knee and
// busy arm for the whole scene -- nobody standing through a long hold
// (queue, crowd, listening) ever shifts weight, so idle reads as a
// mannequin bolted to one foot. Fix: hashed dwell 5.5-10.5s on one leg,
// then a 0.95s smootherstep transfer to the other (22% of cycles stay,
// so it is not a metronome), flat hold between transfers
// (rest->action->stop, no sway loop). Tense expressions plant both feet
// (amp 0.35, longer dwell), sad shifts rarely/small, sleepy drifts wider.
// Deterministic in T. Feet stay planted: poseRest counter-rotates the
// legs in z by -dx/legLen so the hips travel between fixed shoes.
export function weightShiftAt(T, seed = 0, expr = '') {
  const tense = ['shock','scream','scared','angry','determined'].includes(expr);
  const amp = tense ? 0.35 : (expr === 'sad' || expr === 'cry') ? 0.6
    : expr === 'sleepy' ? 1.15 : 1;
  const dwellScale = tense ? 1.6 : (expr === 'sad' || expr === 'cry' || expr === 'sleepy') ? 1.4 : 1;
  let side = (seed % 2) ? 1 : -1; // matches the old v21 lean at scene start
  let start = 2.5 + hash01(seed * 41 + 13) * 4; // no transfer glued to the cut
  for (let i = 0; i < 120; i++) {
    const dwell = (5.5 + hash01(seed * 41 + i * 29) * 5) * dwellScale;
    if (T < start) return { w: side * amp, wn: side, move: 0 };
    const next = hash01(seed * 41 + i * 29 + 7) < 0.22 ? side : -side;
    const tr = 0.95;
    if (T < start + tr) {
      const x = (T - start) / tr, s = x * x * x * (x * (x * 6 - 15) + 10);
      const wn = side + (next - side) * s;
      return { w: wn * amp, wn, move: Math.sin(x * Math.PI) * (next === side ? 0 : 1) };
    }
    side = next; start += tr + dwell;
    if (start > T + 30) return { w: side * amp, wn: side, move: 0 };
  }
  return { w: side * amp, wn: side, move: 0 };
}
// v44 talk mouth closes fully between syllable beats (was 0.3 floor: the
// mouth never shut, ventriloquist dummy).
// v56 sound-image: speech is phrases, not a metronome -- ~4 syllable pulses
// per second with per-syllable amplitude (some syllables barely open), a
// breath pause between phrases, and soft phrase attack/release, all
// deterministic in T so renders repeat exactly.
export function talkMouthAt(T, seed = 0, cue = null) {
  // v80 (role: mouth/subtitle sync engineer, visual only): the free-running
  // phrase cycle knew nothing about the subtitle cue on screen -- its 22%
  // breath pause could land mid-line while the cue was still being read,
  // its fixed 4.2 syl/s ignored cue density (ep101 cues run 1.3-12.7
  // words/s on display timing), and the mouth could be mid-open at the
  // cue cut. With a cue, T is cue-local seconds: one pulse per subtitle
  // word (Vietnamese word ~ one syllable) at the cue's own rate clamped
  // 0.20-0.32s/syl (no 2x flap, no slow-motion chew), pauses only where
  // the text punctuates, attack at cue start, mouth shut by cue end.
  if (cue && cue.dur > 0) {
    if (T < 0 || T > cue.dur) return 0;
    const words = Math.max(1, cue.words || 1);
    const syl = Math.max(0.20, Math.min(0.32, cue.dur / words));
    const idx = Math.floor(T / syl);
    if (idx >= words) return 0; // words done before cue end: mouth rests
    const ph = (T % syl) / syl;
    const brk = (cue.breaks || []).find(b => b[0] === idx);
    if (brk && ph > (brk[1] >= 1 ? 0.42 : 0.58)) return 0; // punctuation breath
    const hash = Math.abs(Math.sin((idx + seed * 17 + (cue.idx || 0) * 131) * 12.9898) * 43758.5453) % 1;
    let amp = 0.55 + 0.45 * hash;
    if (idx === words - 1) amp *= 0.78; // sentence-final syllable settles
    const pulse = Math.pow(Math.sin(ph * Math.PI), 1.2);
    const edge = Math.min(1, T / 0.10, (cue.dur - T) / 0.18);
    return Math.max(0, Math.min(1, amp * pulse * Math.max(0, edge)));
  }
  const phrase = 2.3 + ((seed * 29) % 10) / 10 * 0.7; // 2.3-2.93s per phrase
  const pt = ((T + seed * 0.83) % phrase + phrase) % phrase;
  const speak = phrase * 0.78;
  if (pt > speak) return 0; // breath pause between phrases
  const syl = 0.24; // ~4.2 syllables/sec
  const idx = Math.floor((T + seed * 0.83) / syl);
  const ph = (pt % syl) / syl;
  const hash = Math.abs(Math.sin((idx + seed * 17) * 12.9898) * 43758.5453) % 1;
  const amp = 0.55 + 0.45 * hash; // v59 less amplitude variance: no flap contrast at 2x
  const pulse = Math.pow(Math.sin(ph * Math.PI), 1.2); // v59 broader pulse, still closed at syllable edges
  const edge = Math.min(1, pt / 0.18, (speak - pt) / 0.25); // phrase attack/release
  return Math.max(0, Math.min(1, amp * pulse * Math.max(0, edge)));
}

// reset all joints to neutral (player calls before poseCharacter each frame)
export function resetPose(char) {
  const u = char.userData;
  u.armL.rotation.set(0, 0, -0.10); u.armR.rotation.set(0, 0, 0.10);
  u.elbowL.rotation.set(-0.12, 0, 0); u.elbowR.rotation.set(-0.12, 0, 0);
  u.legL.rotation.set(0, 0, 0); u.legR.rotation.set(0, 0, 0);
  u.kneeL.rotation.set(0, 0, 0); u.kneeR.rotation.set(0, 0, 0);
  u.headG.rotation.set(0, 0, 0); u.headG.position.y = 1.92;
  u.torso.rotation.set(0, 0, 0);
  u.body.position.y = 0; u.body.position.x = 0; u.body.rotation.set(0, 0, 0); u.body.scale.set(1, 1, 1);
  if (u.hairPivot) u.hairPivot.rotation.set(0, 0, 0);
  if (u.fringePivot) u.fringePivot.rotation.set(0, 0, 0); // v77
  if (u.skirtPivot) u.skirtPivot.rotation.set(0, 0, 0);
}

// squash & stretch keeping volume: scale.xz = 1/sqrt(scale.y)
function squash(u, sy) { u.body.scale.set(1 / Math.sqrt(sy), sy, 1 / Math.sqrt(sy)); }

// procedural animation helpers; phase in radians (kept for compatibility)
// Two-bone IK (hip->knee->foot, L1=L2=0.42) with foot-lock gait:
// stance foot planted (moves linearly backward rel. body), swing foot arcs forward.
function solveLegIK(hip, knee, footZ, footY) {
  const L1 = 0.42, L2 = 0.42;
  const dy = footY + 0.22 - 0.92; // shoe-centre height + slight hip drop, within leg reach 0.84
  let d = Math.hypot(footZ, dy); d = Math.min(d, (L1 + L2) * 0.999);
  const phi = Math.atan2(footZ, -dy);
  const A = Math.acos(Math.max(-1, Math.min(1, (L1*L1 + d*d - L2*L2) / (2 * L1 * d))));
  const phiT = phi + A; // knee forward
  const kz = L1 * Math.sin(phiT), ky = -L1 * Math.cos(phiT);
  const phiS = Math.atan2(footZ - kz, -(dy - ky));
  hip.rotation.x = -phiT; knee.rotation.x = phiT - phiS;
}
// v91 gait theo quãng đường: một chu kỳ bước thân đi 2*stride/0,6 (chân trụ
// quét 2*stride trong 60% chu kỳ) nên pha suy từ gaitDist thì chân trụ đứng
// yên trên mặt đất bất kể thân đi nhanh/chậm; trước đây pha theo đồng hồ
// (lt*5) trong khi thân dịch ease theo span riêng -> chân trượt rõ ở cảnh
// đi ngắn/chạy chậm (s17 chạy thân 0,43u/s mà chân quét 1,31u/s).
export function gaitPhaseOf(o, amp) {
  if (o.gaitDist === undefined || o.gaitDist === null) return null;
  return o.gaitDist / (2 * 0.26 * amp / 0.6) * Math.PI * 2;
}
function gaitEnvelope(o) { // bước nhỏ dần lúc xuất phát/tới nơi: rest->action->stop
  if (!o.gaitTotal) return 1;
  const r = clamp01(o.gaitDist / o.gaitTotal);
  const ss = (a, b, x) => { const k = clamp01((x - a) / (b - a)); return k * k * (3 - 2 * k); };
  return ss(0, 0.16, r) * (1 - ss(0.84, 1, r));
}
export function poseWalk(char, phase, amp = 1) {
  const u = char.userData, s = Math.sin(phase);
  const stride = 0.26 * amp, lift = 0.13 * amp;
  for (const [hip, knee, off] of [[u.legL, u.kneeL, 0], [u.legR, u.kneeR, 0.5]]) {
    const cyc = ((phase / (Math.PI * 2) + off) % 1 + 1) % 1;
    let fz, fy;
    if (cyc < 0.6) { const k = cyc / 0.6; fz = stride * (1 - 2 * k); fy = 0; }        // stance: foot locked
    else { const k = Ease.smoother((cyc - 0.6) / 0.4); fz = stride * (2 * k - 1); fy = Math.sin(k * Math.PI) * lift; } // swing
    solveLegIK(hip, knee, fz, fy);
  }
  u.armL.rotation.x = -s * 0.38 * amp; u.armR.rotation.x = s * 0.38 * amp;
  u.elbowL.rotation.x = -0.3 - Math.max(0, s) * 0.35 * amp;
  u.elbowR.rotation.x = -0.3 - Math.max(0, -s) * 0.35 * amp;
  u.body.position.y = Math.abs(Math.cos(phase)) * 0.028 * amp;
  u.body.position.x = s * 0.03 * amp;                 // weight over stance foot
  u.body.rotation.z = s * 0.035 * amp;
  u.torso.rotation.y = s * 0.08 * amp;
  u.headG.rotation.y = -s * 0.05 * amp;               // head counter-rotates
  u.headG.rotation.z = -u.body.rotation.z * 0.8;
}
export function poseIdle(char, T, breathe = 1) {
  // v4 REST: standing still. No breathing bob, no weight sway, no head drift.
  // Only blinking (face layer) may change. T/breathe kept for API compatibility.
  const u = char.userData;
  u.body.position.set(0, 0, 0); u.body.rotation.set(0, 0, 0); u.body.scale.set(1, 1, 1);
  u.torso.rotation.set(0, 0, 0);
  u.headG.rotation.set(0, 0, 0); u.headG.position.y = 1.92;
  u.armL.rotation.set(0, 0, -0.10); u.armR.rotation.set(0, 0, 0.10);
  u.elbowL.rotation.set(-0.14, 0, 0); u.elbowR.rotation.set(-0.14, 0, 0);
  u.legL.rotation.set(0, 0, 0); u.legR.rotation.set(0, 0, 0);
  u.kneeL.rotation.set(0, 0, 0); u.kneeR.rotation.set(0, 0, 0);
}

// Event effect -> comic reaction (only when scene action is idle/none: reaction serves the event)
export const EVENT_REACTION = {
  shake: 'recoil', swap: 'headshake', glow: 'point', vanish: 'flail', appear: 'shockjump',
  grow: 'back_away', shrink: 'peek', move: 'point', count: 'point', rain: 'shrug',
  fall: 'duck', float: 'cheer', spin: 'dizzy', open: 'peek', close: 'recoil',
};

/**
 * poseCharacter(char, o) — one deterministic pose f(time). o:
 * { action, lt (scene seconds), t (scene 0..1), lt2 (action progress 0..1),
 *   expr, talk (mouth moves), seed, lookYaw, lookPitch (head look-at prop, radians),
 *   eventEffect, lead (first char reacts bigger) }
 * Timing recipe: anticipation 4-6f, action, land squash 2-3f, overlap head/arms lag 2-4f.
 */
function poseCharacterAction(char, o = {}) {
  const u = char.userData;
  const lt = o.lt ?? 0, t = o.t ?? 0, p = clamp01(o.lt2 ?? 1);
  const seed = o.seed ?? 0, amp = o.lead === false ? 0.8 : 1;
  let act = o.action || 'idle';
  if ((act === 'idle' || act === 'none') && o.eventEffect && EVENT_REACTION[o.eventEffect] && t > 0.42)
    act = EVENT_REACTION[o.eventEffect];
  // overlap: head/arms read a slightly older clock (lag 2-4 frames)
  const lag = 0.10, ltH = Math.max(0, lt - lag), pH = clamp01(p - lag * 0.6);
  const anti = pulse(p, 0, 0.16);            // anticipation crouch
  const land = pulse(p, 0.78, 0.92);         // settle/land squash window
  poseIdle(char, lt + seed * 0.7, 0);
  const S = Math.sin, C = Math.cos;
  switch (act) {
    case 'walk': case 'run': {
      const f = act === 'run' ? 7.6 : 5.0, a = act === 'run' ? 1.25 : 1;
      if (p > 0 && p < 1) { const gp = gaitPhaseOf(o, a), phase = gp ?? lt * f;
        poseWalk(char, phase, a * (gp === null ? 1 : gaitEnvelope(o)));
        u.torso.rotation.x = act === 'run' ? 0.22 : 0.08;
        // v28 squash đáp chân 3-5%: nén xuống đúng nhịp chân chạm đất
        // (cos=±1), giãn nhẹ giữa hai bước — trọng lượng đọc được.
        const foot = Math.pow(Math.abs(C(phase)), 3);
        squash(u, 1 - foot * (act === 'run' ? 0.045 : 0.03) + (1 - foot) * 0.012); }
      break; }
    case 'march': { const gp = gaitPhaseOf(o, 1.1);
      poseWalk(char, gp ?? lt * 5.2, 1.1 * (gp === null ? 1 : gaitEnvelope(o))); }
      u.legL.rotation.x *= 1.3; u.legR.rotation.x *= 1.3;
      u.kneeL.rotation.x *= 1.6; u.kneeR.rotation.x *= 1.6; u.headG.rotation.x = -0.08; break;
    case 'sneak': { const gp = gaitPhaseOf(o, 0.5);
      poseWalk(char, gp ?? lt * 3.6, 0.5 * (gp === null ? 1 : gaitEnvelope(o))); }
      u.body.position.y -= 0.16; u.torso.rotation.x = 0.34; u.headG.rotation.x = -0.22;
      u.armL.rotation.z = -0.55; u.armR.rotation.z = 0.55; break;
    case 'tremble': case 'scared': {
      const k = Ease.out(p) * amp;
      // tremble OFF (v3): crouch + hands only, no oscillation
      u.armL.rotation.x = -0.85 * k; u.armR.rotation.x = -0.85 * k;
      u.elbowL.rotation.x = -1.15 * k; u.elbowR.rotation.x = -1.15 * k; // hands up near face
      u.body.position.y -= 0.05 * k;
      squash(u, 1 - 0.05 * k); break; }
    case 'point': {
      const k = Ease.gsapPose(seg(p, 0.05, 0.45)) * amp;
      u.armR.rotation.x = -1.5 * k; u.elbowR.rotation.x = -0.05;
      u.armL.rotation.x = 0.35 * k; u.elbowL.rotation.x = -0.7 * k;
      u.torso.rotation.y = -0.22 * k; u.headG.rotation.y = 0.18 * k;
      u.body.position.y += pulse(p, 0.05, 0.45) * 0.06; break; }
    case 'wave': {
      const k = Ease.gsapPose(seg(p, 0, 0.4));
      u.armR.rotation.z = 2.65 * k; u.elbowR.rotation.z = osc(ltH, 0.9) * 0.38 * k;
      u.armL.rotation.x = 0.28 * k; u.elbowL.rotation.x = -0.62 * k; // v74 tay phụ chống hông đối trọng
      u.headG.rotation.z = 0.12 * k + osc(ltH, 0.9) * 0.025;
      u.body.position.y += Math.abs(osc(lt, 0.9)) * 0.025 * k; break; }
    case 'cheer': case 'celebrate': {
      const j = Math.abs(osc(lt, 0.85, seed)); // one happy hop ~1.2s
      u.body.position.y += j * 0.16 * amp; squash(u, 1 + j * 0.03 - (1 - j) * 0.03);
      u.armL.rotation.z = -2.7 + osc(ltH, 0.85, seed) * 0.16; u.armR.rotation.z = 2.7 - osc(ltH, 0.85, seed) * 0.16;
      u.elbowL.rotation.x = -0.3 + osc(ltH, 0.85, seed) * 0.18; u.elbowR.rotation.x = -0.3 - osc(ltH, 0.85, seed) * 0.18;
      u.legL.rotation.x = osc(lt, 0.85, seed) * 0.2; u.legR.rotation.x = -osc(lt, 0.85, seed) * 0.2;
      u.kneeL.rotation.x = j * 0.3; u.kneeR.rotation.x = (1 - j) * 0.3;
      u.headG.rotation.z = osc(ltH, 0.85, seed) * 0.06; break; }
    case 'jump': case 'shockjump': {
      const up = pulse(p, 0.12, 0.72);
      u.body.position.y += up * (act === 'shockjump' ? 0.42 : 0.34) * amp;
      squash(u, 1 - anti * 0.07 + up * 0.05 - land * 0.06);
      const k = Ease.back(seg(p, 0.12, 0.5));
      u.armL.rotation.z = -2.5 * k; u.armR.rotation.z = 2.5 * k;
      u.elbowL.rotation.x = -0.4 * k; u.elbowR.rotation.x = -0.4 * k;
      u.legL.rotation.x = 0.45 * up; u.legR.rotation.x = -0.3 * up;
      u.kneeL.rotation.x = 0.7 * up; u.kneeR.rotation.x = 0.9 * up;
      u.headG.rotation.x = -0.16 * up; break; }
    case 'flail': { // panic comic: arms windmill, knees bounce, head wobble
      const k = Ease.out(seg(p, 0, 0.25)) * amp;
      u.armL.rotation.x = osc(lt, 1.15, seed) * 1.7 * k; u.armR.rotation.x = osc(lt, 1.15, seed + Math.PI) * 1.7 * k;
      u.armL.rotation.z = -0.7 * k; u.armR.rotation.z = 0.7 * k;
      u.elbowL.rotation.x = -0.6 + osc(ltH, 1.15) * 0.45 * k; u.elbowR.rotation.x = -0.6 - osc(ltH, 1.15) * 0.45 * k;
      u.body.position.y += Math.abs(osc(lt, 1.15)) * 0.07 * k;
      u.kneeL.rotation.x = Math.abs(osc(lt, 1.15)) * 0.4 * k; u.kneeR.rotation.x = Math.abs(osc(lt, 1.15, Math.PI/2)) * 0.4 * k;
      u.headG.rotation.z = osc(ltH, 1.15) * 0.08 * k; squash(u, 1 + osc(lt, 1.15) * 0.015 * k); break; }
    case 'recoil': { // startled step-back lean, hands up
      const k = Ease.spring(seg(p, 0.05, 0.85)) * amp;
      u.torso.rotation.x = -0.26 * k; u.headG.rotation.x = -0.20 * k;
      u.armL.rotation.x = -1.15 * k; u.armR.rotation.x = -1.15 * k;
      u.elbowL.rotation.x = -0.55 * k; u.elbowR.rotation.x = -0.55 * k;
      u.legL.rotation.x = 0.4 * k; u.kneeL.rotation.x = 0.5 * k;
      squash(u, 1 - 0.06 * pulse(p, 0.05, 0.4)); break; }
    case 'duck': {
      const k = Ease.gsapPose(seg(p, 0.05, 0.45)) * amp;
      u.body.position.y -= 0.34 * k; squash(u, 1 - 0.08 * k);
      u.torso.rotation.x = 0.38 * k; u.headG.rotation.x = 0.3 * k;
      u.armL.rotation.x = -2.4 * k; u.armR.rotation.x = -2.4 * k; // cover head
      u.elbowL.rotation.x = -1.5 * k; u.elbowR.rotation.x = -1.5 * k;
      u.kneeL.rotation.x = 0.9 * k; u.kneeR.rotation.x = 0.9 * k; break; }
    case 'kick': {
      const k = pulse(p, 0.15, 0.75);
      u.legR.rotation.x = -1.65 * Ease.back(seg(p, 0.15, 0.5)) * (p > 0.62 ? 1 - seg(p, 0.62, 0.85) : 1);
      u.kneeR.rotation.x = 0.9 * anti + 0.05;
      u.torso.rotation.x = -0.18 * k; u.armL.rotation.x = -0.9 * k; u.armR.rotation.x = 0.7 * k;
      u.body.position.y += k * 0.08; break; }
    case 'dance': {
      const b = osc(lt, 0.7, seed);
      u.body.position.y += Math.abs(osc(lt, 0.7, seed + Math.PI/2)) * 0.06; u.body.rotation.z = b * 0.09;
      u.torso.rotation.y = b * 0.35; u.headG.rotation.z = -b * 0.14; u.headG.rotation.y = b * 0.2;
      u.armL.rotation.z = -1.9 + b * 0.7; u.armR.rotation.z = 1.9 + b * 0.7;
      u.elbowL.rotation.x = -0.5 + osc(ltH, 0.7, Math.PI/2) * 0.4; u.elbowR.rotation.x = -0.5 - osc(ltH, 0.7, Math.PI/2) * 0.4;
      u.legL.rotation.x = Math.max(0, b) * 0.5; u.legR.rotation.x = Math.max(0, -b) * 0.5;
      u.kneeL.rotation.x = Math.max(0, -b) * 0.7; u.kneeR.rotation.x = Math.max(0, b) * 0.7;
      squash(u, 1 + Math.abs(b) * 0.02); break; }
    case 'clap': {
      const k = Ease.out(seg(p, 0, 0.3)), hit = Math.abs(osc(lt, 1.0));
      u.armL.rotation.x = -1.15 * k; u.armR.rotation.x = -1.15 * k;
      u.armL.rotation.z = (-0.55 + hit * 0.42) * k; u.armR.rotation.z = (0.55 - hit * 0.42) * k;
      u.elbowL.rotation.x = -0.25; u.elbowR.rotation.x = -0.25;
      u.headG.rotation.x = (hit - 0.5) * 0.10; u.body.position.y += hit * 0.035; break; }
    case 'laugh': {
      const k = Ease.out(seg(p, 0, 0.3)) * amp, b = osc(lt, 1.05, seed);
      u.torso.rotation.x = 0.18 * k + b * 0.04 * k; u.headG.rotation.x = -0.2 * k + b * 0.035;
      u.armL.rotation.x = -0.55 * k; u.armR.rotation.x = -0.55 * k;
      u.elbowL.rotation.x = -1.25 * k; u.elbowR.rotation.x = -1.25 * k; // hold belly
      u.body.position.y += Math.abs(b) * 0.03 * k; squash(u, 1 + b * 0.015 * k); break; }
    case 'cry': {
      const k = Ease.out(seg(p, 0, 0.35)) * amp, b = osc(lt, 0.65, seed);
      u.headG.rotation.x = 0.34 * k; u.torso.rotation.x = 0.16 * k;
      u.armL.rotation.x = -2.15 * k; u.armR.rotation.x = -2.15 * k; // rub eyes
      u.elbowL.rotation.x = -1.35 * k + b * 0.14; u.elbowR.rotation.x = -1.35 * k - b * 0.14;
      u.body.position.y += b * 0.02 * k; squash(u, 1 - 0.04 * k); break; }
    case 'shrug': {
      const k = pulse(p, 0.08, 0.9) * amp;
      u.armL.rotation.z = -1.05 * k; u.armR.rotation.z = 1.05 * k;
      u.elbowL.rotation.x = -0.85 * k; u.elbowR.rotation.x = -0.85 * k;
      u.headG.rotation.z = 0.17 * k; u.headG.position.y = 1.92 - 0.07 * k; // shoulders up, head sinks
      u.torso.rotation.z = 0.05 * k; break; }
    case 'facepalm': {
      const k = Ease.back(seg(p, 0.08, 0.45)) * amp;
      u.armR.rotation.x = -1.9 * k; u.elbowR.rotation.x = -1.65 * k;
      u.headG.rotation.x = 0.30 * k; u.headG.rotation.z = 0.10 * k;
      u.torso.rotation.x = 0.14 * k; u.armL.rotation.x = 0.25 * k; break; }
    case 'think': {
      const k = Ease.out(seg(p, 0, 0.35));
      u.armR.rotation.x = -0.75 * k; u.elbowR.rotation.x = -2.05 * k; // hand to chin
      u.armL.rotation.x = -0.45 * k; u.elbowL.rotation.x = -1.5 * k;
      u.headG.rotation.z = 0.16 * k; u.headG.rotation.x = 0.14 * k;
      u.legR.rotation.x = -0.12 * k; u.kneeR.rotation.x = 0.18 * k; break; }
    case 'bow': {
      const k = pulse(p, 0.08, 0.92) * amp;
      u.torso.rotation.x = 0.62 * k; u.headG.rotation.x = 0.35 * k;
      u.armL.rotation.x = 0.45 * k; u.armR.rotation.x = 0.45 * k;
      u.body.position.y -= 0.10 * k; break; }
    case 'nod': { const nk = Ease.out(seg(p, 0, 0.25)) * (1 - seg(p, 0.85, 1) * 0.5);
      u.headG.rotation.x = Math.abs(osc(lt, 0.75, seed)) * 0.26 * nk;
      // v74 hai tay chắp trước bụng, nhún nhẹ cùng nhịp gật (trước: 1 khuỷu cứng -0.6, tay kia chết)
      const nb = Math.abs(osc(ltH, 0.75, seed)) * 0.07 * nk;
      u.armL.rotation.x = -0.42 * nk; u.armR.rotation.x = -0.42 * nk;
      u.armL.rotation.z = 0.30 * nk; u.armR.rotation.z = -0.30 * nk;
      u.elbowL.rotation.x = (-0.95 - nb) * nk; u.elbowR.rotation.x = (-0.95 - nb) * nk; break; }
    case 'headshake': {
      const k = Ease.out(seg(p, 0, 0.2)) * (1 - seg(p, 0.8, 1) * 0.6);
      u.headG.rotation.y = osc(ltH, 0.95, seed) * 0.38 * k;
      u.armL.rotation.x = -0.5 * k; u.armR.rotation.x = -0.5 * k;
      u.elbowL.rotation.x = -0.9 * k; u.elbowR.rotation.x = -0.9 * k; break; }
    case 'peek': {
      const k = Ease.back(seg(p, 0.05, 0.5)) * amp;
      u.torso.rotation.z = 0.24 * k; u.headG.rotation.z = -0.20 * k;
      u.headG.rotation.y = 0.35 * k; u.body.position.y -= 0.08 * k;
      u.armL.rotation.x = -0.8 * k; u.elbowL.rotation.x = -1.1 * k;
      u.armR.rotation.x = -0.38 * k; u.elbowR.rotation.x = -0.95 * k; break; } // v74 tay phụ bám mép/chống ngực
    case 'spin': case 'dizzy': {
      const k = Ease.inOut(seg(p, 0.05, 0.8));
      char.rotation.y += k * Math.PI * 2;
      u.armL.rotation.z = -1.5; u.armR.rotation.z = 1.5;
      u.headG.rotation.z = S(ltH * 5) * 0.18 * seg(p, 0.7, 1);
      u.body.position.y += pulse(p, 0.05, 0.8) * 0.10; break; }
    case 'fall': { // v36: mất thăng bằng (khụy+vung tay) -> ngã -> tay chống đất, nảy settle
      const anti = pulse(p, 0.02, 0.30);              // anticipation: khụy gối, tay vung tìm thăng bằng
      const k = Ease.gentle(seg(p, 0.28, 0.78));      // thân đổ sau khi đã mất thăng bằng
      const brace = Ease.out(seg(p, 0.62, 0.9));      // tay phải chống xuống sàn đỡ trọng lượng
      u.body.rotation.x = -1.18 * k + 0.10 * anti;
      u.body.position.y = -0.52 * k - 0.10 * anti + pulse(p, 0.72, 0.92) * 0.05;
      u.body.position.x = 0.06 * k;                   // trọng lượng dồn sang phía tay chống
      u.armL.rotation.z = -2.2 * k - 0.9 * anti; u.armL.rotation.x = -0.6 * anti;
      u.armR.rotation.z = 2.2 * k * (1 - brace) + 0.55 * brace;
      u.armR.rotation.x = -0.9 * brace; u.elbowR.rotation.x = -0.25 * brace;
      u.legL.rotation.x = 0.55 * k - 0.35 * anti; u.legR.rotation.x = -0.30 * k - 0.2 * anti;
      u.kneeL.rotation.x = 0.85 * k + 0.5 * anti; u.kneeR.rotation.x = 0.45 * k + 0.4 * anti;
      u.headG.rotation.x = -0.25 * k; squash(u, 1 - land * 0.08); break; }
    case 'phone': { // v74 cuộn màn hình theo đợt ~1,6s (không rung liên tục), đầu gật theo đợt cuộn
      const sc = pulse((lt % 1.6) / 1.6, 0.55, 0.8);
      u.armR.rotation.x = -0.95; u.elbowR.rotation.x = -0.55 - sc * 0.10;
      u.armL.rotation.x = -0.8; u.elbowL.rotation.x = -0.8 - sc * 0.05;
      u.headG.rotation.x = 0.32 + sc * 0.045; u.headG.rotation.z = osc(ltH, 0.4, seed) * 0.02; break; }
    case 'knock': { const kb = (p > 0 && p < 1) ? Math.abs(osc(lt, 1.1)) : 0;
      u.armR.rotation.x = -1.25; u.elbowR.rotation.x = -0.25 - kb * 0.6;
      // v74 tay phụ + thân đối trọng nhịp gõ (trước: tay trái chết, thân đứng yên)
      u.armL.rotation.x = 0.30 + kb * 0.08; u.elbowL.rotation.x = -0.55;
      u.torso.rotation.x = 0.07 + kb * 0.035; u.headG.rotation.z = 0.03; break; }
    case 'turn': u.torso.rotation.y = S(p * Math.PI) * 0.25;
      u.armL.rotation.x = S(p * Math.PI) * 0.5; u.armR.rotation.x = -S(p * Math.PI) * 0.5; break;
    case 'sit':
      u.legL.rotation.x = -1.5; u.legR.rotation.x = -1.5;
      u.kneeL.rotation.x = 1.45; u.kneeR.rotation.x = 1.45;
      u.armL.rotation.x = -0.58; u.armR.rotation.x = -0.58; // v74 tay đặt lên đùi (trước lơ lửng trước bụng)
      u.elbowL.rotation.x = -0.32; u.elbowR.rotation.x = -0.32;
      u.torso.rotation.x = 0.08; break;
    case 'back_away': {
      if (p > 0 && p < 1) poseWalk(char, lt * 7, 0.55);
      const k = Ease.out(p);
      u.armL.rotation.x = -0.85 * k; u.armR.rotation.x = -0.85 * k;
      u.elbowL.rotation.x = -0.6 * k; u.elbowR.rotation.x = -0.6 * k;
      u.torso.rotation.x = -0.14 * k; u.headG.rotation.x = -0.10 * k; break; }
    case 'freeze': squash(u, 1); break;
    case 'appear': { const k = Ease.spring(seg(p, 0, 0.6)); squash(u, Math.max(0.2, k)); break; }
    case 'vanish': { const k = 1 - Ease.out(seg(p, 0.4, 1)); squash(u, Math.max(0.05, k)); break; }
    case 'talk': {
      u.armR.rotation.x = -0.55 + osc(lt, 0.55, seed) * 0.22;
      u.elbowR.rotation.x = -0.75 + osc(ltH, 0.55, Math.PI/2) * 0.25;
      u.armL.rotation.x = -0.35 + osc(lt, 0.45, Math.PI/2) * 0.16;
      u.elbowL.rotation.x = -0.55 + osc(ltH, 0.45, Math.PI) * 0.18; // v74 khuỷu tay phụ sống, ngược pha tay chính
      u.headG.rotation.x = Math.abs(osc(ltH, 0.55)) * 0.06;
      u.headG.rotation.z = osc(ltH, 0.35) * 0.04; break; }

    case 'cover_mirror': case 'pull_cloth': { // both hands grab cloth top, pull down over mirror, pat flat
      const grab=Ease.gsapPose(seg(p,0.02,0.38)), pull=Ease.inOut(seg(p,0.38,0.86)), pat=pulse(p,0.86,1);
      u.torso.rotation.x=0.12*grab+0.2*pull; u.headG.rotation.x=-0.28*grab+0.32*pull;
      u.armL.rotation.x=-(2.75*grab-1.15*pull); u.armR.rotation.x=-(2.75*grab-1.15*pull);
      u.armL.rotation.z=-0.62; u.armR.rotation.z=0.62; // hands at cloth edges
      u.elbowL.rotation.x=-0.18-0.5*pull-0.1*pat;
      u.elbowR.rotation.x=-0.18-0.5*pull-0.1*pat;
      u.body.position.y+=0.14*grab-0.1*pull;
      u.legL.rotation.x=-0.18*pull; u.legR.rotation.x=0.22*pull; u.kneeL.rotation.x=0.25*pull;
      squash(u,1+0.05*grab-0.04*pull); break; }
    case 'tuck_blanket': { // v36: hai tay ÉP mép chăn, mỗi nhịp vỗ thân dồn trọng lượng qua tay
      const reach=Ease.inOut(seg(p,0.02,0.4));
      const pat1=pulse(p,0.45,0.65), pat2=pulse(p,0.7,0.92), pat=pat1+pat2;
      u.torso.rotation.x=0.38*reach+0.07*pat; u.headG.rotation.x=0.3*reach+0.05*pat;
      u.armL.rotation.x=-0.95*reach-0.08*pat1; u.armR.rotation.x=-0.95*reach-0.08*pat2; // v37 tay ép xuống mép chăn ngang đùi, không giơ ngang ngực
      u.armL.rotation.z=-0.34*reach; u.armR.rotation.z=0.34*reach; // tay xòe hai điểm ép trên mép chăn
      u.elbowL.rotation.x=-0.18*reach; u.elbowR.rotation.x=-0.18*reach; // khuỷu gần thẳng = truyền lực ép
      u.body.position.y-=0.06*reach+0.035*pat;      // thân hạ xuống theo lực ép
      u.body.position.x=0.045*(pat1-pat2);           // trọng lượng dồn sang tay đang vỗ
      squash(u,1-0.02*reach-0.015*pat); break; }
    case 'touch_mirror': { const k=Ease.inOut(seg(p,0.05,0.55));
      u.armR.rotation.x=-1.62*k; u.elbowR.rotation.x=-0.04; u.armL.rotation.x=0.3*k; u.elbowL.rotation.x=-0.8*k;
      u.torso.rotation.y=-0.28*k; u.headG.rotation.y=0.22*k; u.headG.rotation.x=-0.08*k;
      u.body.position.y+=Math.sin(p*Math.PI)*0.04; break; }
    case 'raise_hand': { const k=Ease.back(seg(p,0.05,0.4));
      u.armR.rotation.x=-2.55*k; u.armR.rotation.z=0.55*k; u.elbowR.rotation.x=-0.05; // straight up, readable
      u.armL.rotation.x=0.25*k; u.elbowL.rotation.x=-0.7*k; u.headG.rotation.z=0.1*k; u.body.position.y+=0.05*k; break; }
    case 'hug': { const k=Ease.inOut(seg(p,0.08,0.6));
      u.armL.rotation.x=-1.45*k; u.armR.rotation.x=-1.45*k;
      u.armL.rotation.z=(-0.75+1.25*k); u.armR.rotation.z=(0.75-1.25*k); // arms wrap inward
      u.elbowL.rotation.x=-1.05*k; u.elbowR.rotation.x=-1.05*k;
      u.torso.rotation.x=0.22*k; u.headG.rotation.x=0.18*k; u.headG.rotation.z=0.14*k;
      break; }
    case 'sing': { const b=osc(lt,0.65,seed);
      u.armR.rotation.x=-1.35; u.elbowR.rotation.x=-2.15; u.armR.rotation.z=0.25; // hand/mic to mouth
      u.armL.rotation.z=-1.7+b*0.45; u.elbowL.rotation.z=b*0.3;
      u.torso.rotation.z=b*0.12; u.torso.rotation.y=b*0.18; u.headG.rotation.z=-b*0.14; u.headG.rotation.x=-0.12;
      u.body.position.y+=Math.abs(osc(lt,0.65,Math.PI/2))*0.04; u.legL.rotation.x=b*0.18; u.legR.rotation.x=-b*0.18; break; }
    case 'heart_hands': { const k=Ease.back(seg(p,0.05,0.45)), b=0;
      u.armL.rotation.x=-2.15*k; u.armR.rotation.x=-2.15*k;
      u.armL.rotation.z=(-0.75+0.5*k); u.armR.rotation.z=(0.75-0.5*k);
      u.elbowL.rotation.x=-0.95*k+b; u.elbowR.rotation.x=-0.95*k-b;
      u.headG.rotation.z=0.14*k; u.body.position.y+=0.025*k; break; }
    case 'hold_dress': { const k=Ease.out(seg(p,0,0.4));
      u.armR.rotation.x=-1.05*k; u.armR.rotation.z=0.85*k; u.armL.rotation.x=-0.55*k; u.armL.rotation.z=-0.3*k; // right hand on dress
      u.elbowL.rotation.x=-0.35*k; u.elbowR.rotation.x=-0.35*k;
      u.torso.rotation.y=0.18*k; u.headG.rotation.z=0.06*k; break; }
    case 'kneel_look': { const k=Ease.inOut(seg(p,0.05,0.55));
      u.body.position.y-=0.52*k; u.legL.rotation.x=-1.45*k; u.kneeL.rotation.x=1.45*k;
      u.legR.rotation.x=0.42*k; u.kneeR.rotation.x=1.95*k;
      u.torso.rotation.x=0.42*k; u.headG.rotation.x=0.34*k;
      u.armL.rotation.x=-0.75*k; u.armR.rotation.x=-0.75*k; u.elbowL.rotation.x=-0.25*k; u.elbowR.rotation.x=-0.25*k; break; }
    default: break; // idle life layer already applied
  }

  // EMOTION-BODY CONGRUENCE (Ken 2026-12-13, pipeline standard): face expr drives whole body.
  // Additive layer so task actions (cover/hug/point) still read, emotion colours them.
  {
    const ex=o.expr||u.exprNow||'smile', strong=['cover_mirror','pull_cloth','tuck_blanket','hug','kneel_look','fall','sit','raise_hand','touch_mirror','sing','hold_dress','point'].includes(act)?0.3:1;
    if(['laugh','love','grin','proud'].includes(ex)){
      u.body.position.y+=0.025*strong;
      u.armL.rotation.z-=0.35*strong; u.armR.rotation.z+=0.35*strong;
      u.headG.rotation.z+=0.04; squash(u,1.01);
    } else if(['smile','wink','smug','tender','bittersweet'].includes(ex)){
      u.body.position.y+=0.01*strong; u.headG.rotation.z+=0.06;
      u.armL.rotation.z-=0.14*strong; u.armR.rotation.z+=0.14*strong;
    } else if(ex==='scared'){
      const k=strong; u.body.position.y-=0.09*k; u.torso.rotation.x+=0.18*k; u.headG.rotation.x+=0.14*k;
      u.armL.rotation.x-=0.55*k; u.armR.rotation.x-=0.55*k; u.elbowL.rotation.x-=0.7*k; u.elbowR.rotation.x-=0.7*k;
      squash(u,0.98); // tremble OFF (v3)
    } else if(['angry','determined'].includes(ex)){
      u.legR.rotation.x-=0.12*strong; u.kneeR.rotation.x+=0.14*strong;
      u.torso.rotation.x+=0.1*strong; u.headG.rotation.x+=0.12*strong;
      u.armL.rotation.z-=0.55*strong; u.elbowL.rotation.x-=1.15*strong; // hand on hip
      u.armR.rotation.x-=0.35*strong; squash(u,0.99);
     } else if(ex==='worried'){ // v50 mild slump, not full grief
      u.body.position.y-=0.035*strong; u.torso.rotation.x+=0.1*strong; u.headG.rotation.x+=0.16*strong;
      u.armL.rotation.z+=0.1*strong; u.armR.rotation.z-=0.1*strong; squash(u,0.985);
    } else if(ex==='hesitant'){ // v50 weight shift + head tilt toward the board
      u.torso.rotation.z+=0.05*strong; u.headG.rotation.z-=0.07; u.headG.rotation.y+=0.12*strong;
      u.armL.rotation.z+=0.22*strong; u.elbowL.rotation.x-=0.5*strong;
    } else if(['sad','cry','embarrassed'].includes(ex)){
      u.body.position.y-=0.07*strong; u.torso.rotation.x+=0.2*strong; u.headG.rotation.x+=0.3*strong;
      u.armL.rotation.z+=0.18*strong; u.armR.rotation.z-=0.18*strong; // shoulders slump inward
      u.elbowL.rotation.x-=0.25*strong; u.elbowR.rotation.x-=0.25*strong; squash(u,0.97);
    } else if(['shock','scream'].includes(ex)){
      const j=pulse(p,0.05,0.45); u.body.position.y+=j*0.16*strong;
      u.armL.rotation.x-=1.5*strong; u.armR.rotation.x-=1.5*strong;
      u.elbowL.rotation.x-=1.25*strong; u.elbowR.rotation.x-=1.25*strong; // hands to cheeks
      u.headG.rotation.x-=0.14*strong; squash(u,1+j*0.06);
    } else if(['confused','dizzy'].includes(ex)){
      u.headG.rotation.z+=0.09; u.torso.rotation.z+=0.035;
      if(act!=='raise_hand'){ u.armR.rotation.x-=1.1*strong; u.elbowR.rotation.x-=1.9*strong; } // scratch head
    } else if(ex==='sleepy'){ u.headG.rotation.x+=0.26; u.torso.rotation.x+=0.1; }
  }
  // head look-at prop (overrides idle yaw, lagged for overlap)
  // v69 eyeline: chia yaw thật cho thân (≤26°) + đầu (≤39°) phủ tối đa 58°,
  // phần dư đẩy iris trong texture (gazeX) — trước đây kẹp 41°×0.75 nên
  // ánh mắt trượt khỏi bạn diễn 15–70° ở hầu hết cảnh.
  let gazeX = 0, gazeY = 0;
  if (o.lookYaw !== undefined && act !== 'spin' && act !== 'dizzy') {
    const k = Ease.out(seg(t, 0.08, 0.35)) * (o.lookWeight ?? 1);
    let cover = Math.max(-1.02, Math.min(1.02, o.lookYaw * 0.92));
    // glance-away phá stare: ~0.45s mỗi ~4.3s lệch pha theo seed, trừ beat căng
    const exNow = o.expr || u.exprNow || 'smile';
    if (!['shock', 'scared', 'scream', 'determined', 'angry'].includes(exNow)) {
      const cyc = (lt + seed * 1.37) % 4.3;
      if (cyc < 0.45) cover *= 1 - 0.45 * Math.sin(Math.PI * cyc / 0.45);
    }
    const torsoYaw = Math.max(-0.45, Math.min(0.45, cover * 0.4));
    const headYaw = Math.max(-0.68, Math.min(0.68, cover - torsoYaw));
    u.torso.rotation.y += torsoYaw * k;
    u.headG.rotation.y += (headYaw - u.headG.rotation.y) * k;
    const pitch = Math.max(-0.42, Math.min(0.42, (o.lookPitch || 0) * 0.85));
    u.headG.rotation.x += (pitch - u.headG.rotation.x) * k * 0.8;
    gazeX = Math.max(-1, Math.min(1, (o.lookYaw - cover) * 1.8));
    gazeY = Math.max(-1, Math.min(1, ((o.lookPitch || 0) - pitch) * 1.8));
  }
  // face: blink + mouth by state (talk/laugh/cry/scream), micro pop at action start
  const expr = o.expr || u.exprNow || 'smile';
  let mouth = 0;
  if (o.talk) mouth = talkMouthAt(o.talkCue ? o.talkCue.local : lt, seed, o.talkCue); // v80 cue-synced
  else if (expr === 'laugh') mouth = 0.75;
  else if (expr === 'cry') mouth = 0.55;
  else if (expr === 'scream' || expr === 'shock') mouth = 0.75;
  else if (expr === 'scared') mouth = 0.4;
  setFaceState(char, expr, blinkAt(lt, seed, expr), mouth, o.faceT ?? lt, gazeX, gazeY, o.exprMeta);
  return act;
}

// ---- v4 STATE MACHINE (Ken 2026-12-13): rest -> anticipation -> action -> settle -> rest.
// Character stands still, performs ONE action with a clear start/end, then stops and
// holds the rest pose. Looping actions (wave/cheer/dance/talk...) only run inside the
// action window on a frozen-outside action clock; settle blends back to static rest.
export function actionPhase(p, isEventReaction = false) {
  const start = isEventReaction ? 0.42 : 0.12;
  const antiEnd = isEventReaction ? 0.50 : 0.20;
  const actionEnd = isEventReaction ? 0.78 : 0.72;
  const settleEnd = isEventReaction ? 0.90 : 0.86;
  const q = clamp01((p - start) / (actionEnd - start)); // action progress 0..1
  let phase, w; // w = blend rest(0) -> action pose(1)
  if (p < start) { phase = 'rest'; w = 0; }
  else if (p < antiEnd) { phase = 'anticipation'; w = Ease.smoother(seg(p, start, antiEnd)); }
  else if (p < actionEnd) { phase = 'action'; w = 1; }
  else if (p < settleEnd) { phase = 'settle'; w = 1 - Ease.smoother(seg(p, actionEnd, settleEnd)); }
  else { phase = 'rest'; w = 0; }
  return { phase, w, q, start, antiEnd, actionEnd, settleEnd };
}
const POSE_NODES = ['body','torso','headG','armL','armR','elbowL','elbowR','legL','legR','kneeL','kneeR'];
function capturePose(char) {
  const u = char.userData, out = { ry: char.rotation.y };
  for (const n of POSE_NODES) out[n] = {
    p: u[n].position.toArray(), r: [u[n].rotation.x, u[n].rotation.y, u[n].rotation.z], s: u[n].scale.toArray(),
  };
  return out;
}
function blendPose(char, rest, act, w) {
  const u = char.userData;
  char.rotation.y = rest.ry + (act.ry - rest.ry) * w;
  for (const n of POSE_NODES) for (let i = 0; i < 3; i++) {
    u[n].position.setComponent(i, rest[n].p[i] + (act[n].p[i] - rest[n].p[i]) * w);
    u[n].scale.setComponent(i, rest[n].s[i] + (act[n].s[i] - rest[n].s[i]) * w);
  }
  for (const n of POSE_NODES) {
    u[n].rotation.set(
      rest[n].r[0] + (act[n].r[0] - rest[n].r[0]) * w,
      rest[n].r[1] + (act[n].r[1] - rest[n].r[1]) * w,
      rest[n].r[2] + (act[n].r[2] - rest[n].r[2]) * w);
  }
}
// static rest pose: neutral body + emotion held in posture/face + gaze held on prop
function poseRest(char, o) {
  const u = char.userData;
  resetPose(char); poseIdle(char, 0, 0);
  // v21 cartoon theory: trọng lượng lệch một chân, hông/vai bất đối xứng,
  // một tay có việc (gập khuỷu), đầu lệch hướng thân — hết đứng như tượng.
  // v79: the lean is no longer seed-fixed -- weight transfers leg to leg
  // on a hashed dwell (weightShiftAt); hips travel dx while both legs
  // counter-rotate z by -dx/0.84 so the shoes stay planted (no foot
  // slide), the free knee softens, the busy arm crossfades sides, and
  // the body dips a hair mid-transfer. freeze keeps the old static lean.
  const ex = o.expr || u.exprNow || 'smile';
  const frozen = o.action === 'freeze';
  const sd = (o.seed ?? 1) % 2 ? 1 : -1;
  const ws = frozen ? { w: sd, wn: sd, move: 0 }
    : weightShiftAt(o.lt ?? 0, o.seed ?? 1, ex);
  const dx = ws.w * 0.038;
  u.body.rotation.z += ws.w * 0.024; u.body.position.x += dx;
  u.body.position.y -= ws.move * 0.012;
  u.legL.rotation.z -= dx / 0.84; u.legR.rotation.z -= dx / 0.84; // feet planted
  u.torso.rotation.y += ws.w * 0.06; u.torso.rotation.z -= ws.w * 0.012;
  u.headG.rotation.y -= ws.w * 0.045; u.headG.rotation.z -= ws.w * 0.018;
  const free = Math.abs(ws.wn); // free leg softens, support leg stays locked
  if (ws.wn > 0) { u.legL.rotation.x -= 0.05 * free; u.kneeL.rotation.x += 0.07 * free; }
  else { u.legR.rotation.x -= 0.05 * free; u.kneeR.rotation.x += 0.07 * free; }
  u.elbowR.rotation.x -= 0.38 * (0.5 + 0.5 * ws.wn); u.armR.rotation.x -= 0.12 * (0.5 + 0.5 * ws.wn);
  u.elbowL.rotation.x -= 0.38 * (0.5 - 0.5 * ws.wn); u.armL.rotation.x -= 0.12 * (0.5 - 0.5 * ws.wn);
  if (['laugh','love','grin','proud'].includes(ex)) {
    u.body.position.y += 0.025; u.armL.rotation.z -= 0.35; u.armR.rotation.z += 0.35;
    u.headG.rotation.z += 0.04; squash(u, 1.01);
  } else if (['smile','wink','smug'].includes(ex)) {
    u.body.position.y += 0.01; u.headG.rotation.z += 0.06;
    u.armL.rotation.z -= 0.14; u.armR.rotation.z += 0.14;
  } else if (ex === 'scared') {
    u.body.position.y -= 0.09; u.torso.rotation.x += 0.18; u.headG.rotation.x += 0.14;
    u.armL.rotation.x -= 0.55; u.armR.rotation.x -= 0.55;
    u.elbowL.rotation.x -= 0.7; u.elbowR.rotation.x -= 0.7; squash(u, 0.98);
  } else if (['angry','determined'].includes(ex)) {
    u.legR.rotation.x -= 0.12; u.kneeR.rotation.x += 0.14;
    u.torso.rotation.x += 0.1; u.headG.rotation.x += 0.12;
    u.armL.rotation.z -= 0.55; u.elbowL.rotation.x -= 1.15; u.armR.rotation.x -= 0.35; squash(u, 0.99);
  } else if (['sad','cry','embarrassed'].includes(ex)) {
    u.body.position.y -= 0.07; u.torso.rotation.x += 0.2; u.headG.rotation.x += 0.3;
    u.armL.rotation.z += 0.18; u.armR.rotation.z -= 0.18;
    u.elbowL.rotation.x -= 0.25; u.elbowR.rotation.x -= 0.25; squash(u, 0.97);
  } else if (['shock','scream'].includes(ex)) {
    u.armL.rotation.x -= 1.5; u.armR.rotation.x -= 1.5;
    u.elbowL.rotation.x -= 1.25; u.elbowR.rotation.x -= 1.25;
    u.headG.rotation.x -= 0.14;
  } else if (['confused','dizzy'].includes(ex)) {
    u.headG.rotation.z += 0.09; u.torso.rotation.z += 0.035;
    u.armR.rotation.x -= 1.1; u.elbowR.rotation.x -= 1.9;
  } else if (ex === 'sleepy') { u.headG.rotation.x += 0.26; u.torso.rotation.x += 0.1; }
  let gazeX = 0, gazeY = 0;
  if (o.lookYaw !== undefined) { // v69 cùng chia thân/đầu/iris như poseCharacterAction
    const k = o.lookWeight ?? 1;
    const cover = Math.max(-1.02, Math.min(1.02, o.lookYaw * 0.92));
    const torsoYaw = Math.max(-0.45, Math.min(0.45, cover * 0.4));
    u.torso.rotation.y += torsoYaw * k;
    u.headG.rotation.y += Math.max(-0.68, Math.min(0.68, cover - torsoYaw)) * k;
    const pitch = Math.max(-0.42, Math.min(0.42, (o.lookPitch || 0) * 0.85));
    u.headG.rotation.x += pitch * k * 0.8;
    gazeX = Math.max(-1, Math.min(1, (o.lookYaw - cover) * 1.8));
    gazeY = Math.max(-1, Math.min(1, ((o.lookPitch || 0) - pitch) * 1.8));
  }
  // v78 breath in silence (freeze = time-stop gag: no breath, no blink;
  // v79 freeze also holds the weight lean still, declared above)
  if (!frozen) {
    const br = breathAt(o.lt ?? 0, o.seed ?? 0, ex);
    u.torso.rotation.x -= br.k * 0.012; u.headG.rotation.x -= br.k * 0.008;
    u.headG.position.y += br.k * 0.006; u.body.position.y += br.k * 0.004;
    u.armL.rotation.z -= br.k * 0.012; u.armR.rotation.z += br.k * 0.012;
    if (br.sigh > 0) { u.torso.rotation.x += br.sigh * 0.03; u.headG.rotation.x += br.sigh * 0.05; u.body.position.y -= br.sigh * 0.01; }
  }
  const mouth = ex === 'laugh' ? 0.75 : ex === 'cry' ? 0.55
    : (ex === 'scream' || ex === 'shock') ? 0.75 : ex === 'scared' ? 0.4 : 0;
  setFaceState(char, ex, frozen ? 0 : blinkAt(o.lt ?? 0, o.seed ?? 0, ex), mouth, o.faceT ?? o.lt ?? 0, gazeX, gazeY, o.exprMeta);
}

// v23 grip/contact: tay phải chạm đúng vật đang cầm (bát/giỏ/ví/xe/thùng),
// áp sau blend rest/action để cả lúc đi lẫn đứng yên tay vẫn giữ vật.
function applyGrip(char, grip, o = {}) { // v36 điểm tiếp xúc theo prop + trọng lượng
  if (!grip) return;
  const u = char.userData;
  const walking = ['walk', 'run', 'march', 'sneak'].includes(o.action);
  const stepSway = walking ? Math.sin(o.gaitPhase ?? (o.lt ?? 0) * 5.0) : 0; // v91 theo pha bước thật
  if (grip === 'tray') { // v36 hai bàn tay xòe đỡ DƯỚI vành bát, cẳng tay ngang chịu lực
    // v70: hạ tay xuống ngang hông (trước tay ở y~1,40 cao hơn bát ~0,3 và
    // vươn quá prop ~0,7); lòng bàn tay ngửa đỡ đáy bát, prop neo vào tay ở player.
    u.armL.rotation.set(-0.28, 0, -0.18); u.armR.rotation.set(-0.28, 0, 0.18);
    u.elbowL.rotation.set(-0.95, 0, 0.55); u.elbowR.rotation.set(-0.95, 0, -0.55); // palm-up cradle
    u.torso.rotation.x += 0.07; u.headG.rotation.x += 0.08; // mắt nhìn bát khi trao/nhận
  } else if (grip === 'tray_stoop') { // bưng bát + khom lưng đau, đi chậm dồn trọng lượng từng bước
    u.armL.rotation.set(-0.34, 0, -0.26); u.armR.rotation.set(-0.34, 0, 0.26); // v70 ngang hông như tray
    u.elbowL.rotation.set(-0.95, 0, 0.55); u.elbowR.rotation.set(-0.95, 0, -0.55);
    u.torso.rotation.x += 0.24 + Math.abs(stepSway) * 0.03;
    u.torso.rotation.z += stepSway * 0.045;          // thân lắc theo chân trụ
    u.headG.rotation.x += 0.10; u.headG.rotation.z -= stepSway * 0.03; // đầu bù ngược giữ bát thăng bằng
    u.body.position.y -= 0.06 + Math.abs(stepSway) * 0.02;
    u.body.position.x += stepSway * 0.03;
  } else if (grip === 'basket') { // tay nắm quai giỏ, vai hạ + thân nghiêng bù phía đối diện
    u.armL.rotation.set(-0.12, 0, -0.58); u.elbowL.rotation.set(-0.30, 0, -0.35); // v70 lòng tay ôm quai giỏ
    u.torso.rotation.z += 0.08 + stepSway * 0.02; u.headG.rotation.z -= 0.04;
    u.body.position.y -= 0.02;
  } else if (grip === 'wallet') { // tay phải cầm ví đưa ra, tay trái mở đón/chỉ
    u.armR.rotation.set(-0.85, 0, 0.22); u.elbowR.rotation.set(-0.45, 0, -0.40); // v70 ví nằm trên lòng tay đưa ra
    u.armL.rotation.set(-0.45, 0, -0.30); u.elbowL.rotation.x = -0.55;
    u.torso.rotation.y -= 0.10; // thân xoay theo tay đưa ví
  } else if (grip === 'repair') { // hai tay chạm hai điểm trên xe/thùng, thân dồn lực về trước
    u.armL.rotation.set(-1.05, 0, -0.34); u.armR.rotation.set(-1.05, 0, 0.34);
    u.elbowL.rotation.x = -0.20; u.elbowR.rotation.x = -0.20;
    u.torso.rotation.x += 0.18; u.body.position.y -= 0.03;
  } else if (grip === 'support') { // tay phải dưới khuỷu người kia, thân nghiêng về phía người được dìu
    u.armR.rotation.set(-0.92, 0, 0.42); u.elbowR.rotation.x = -0.68;
    u.torso.rotation.z += 0.06 + stepSway * 0.02;
  } else if (grip === 'phone') { // v36 hai tay ôm hai cạnh điện thoại, đầu cúi nhìn màn hình
    u.armL.rotation.set(-0.95, 0, -0.30); u.armR.rotation.set(-0.95, 0, 0.30);
    u.elbowL.rotation.x = -0.85; u.elbowR.rotation.x = -0.85;
    u.headG.rotation.x += 0.28; u.torso.rotation.x += 0.06;
  } else if (grip === 'box') { // v38 hai bàn tay đỡ hai bên đáy thùng, cẳng tay ngang chịu lực
    u.armL.rotation.set(-0.55, 0, -0.52); u.armR.rotation.set(-0.55, 0, 0.52);
    u.elbowL.rotation.x = -1.05; u.elbowR.rotation.x = -1.05;
    u.torso.rotation.x += 0.16 + Math.abs(stepSway) * 0.02; // thân dồn về trước giữ thùng sát bụng
    u.torso.rotation.z += stepSway * 0.035; u.headG.rotation.x += 0.06;
    u.body.position.y -= 0.05 + Math.abs(stepSway) * 0.02; // gối chùng chịu trọng lượng thùng
  } else if (grip === 'carry') { // hai cẳng tay ngang đỡ dưới lưng/mông em bé, thân nghiêng về phía em
    // v70: tay thấp + rộng hơn, đỡ dưới lưng/mông em bé (trước hug tay y~1,87
    // cao hơn em ~0,7 thành vòng hào quang quanh đầu em).
    u.armL.rotation.set(-0.72, 0, -0.44); u.armR.rotation.set(-0.72, 0, 0.44);
    u.elbowL.rotation.set(-1.15, 0, 0.45); u.elbowR.rotation.set(-1.15, 0, -0.45);
    u.torso.rotation.x += 0.13 + Math.abs(stepSway) * 0.02; u.torso.rotation.z += 0.03 + stepSway * 0.03;
    u.body.position.y -= 0.03; // gối hơi chùng chịu trọng lượng em bé
  }
  // v70 weight settle: a held prop is not welded rigid — arms dip a hair
  // with each step (walking) or breathe once slowly (standing, amp 0.015 rad,
  // rest->action->stop safe, no continuous shake). Hands stay on the prop
  // because player anchors the prop to the hand midpoint.
  const settle = walking ? Math.abs(stepSway) * 0.035
    : Math.sin((o.lt ?? 0) * 1.4 + (o.seed ?? 0)) * 0.015;
  u.elbowL.rotation.x -= settle; u.elbowR.rotation.x -= settle;
  u.torso.rotation.x += settle * 0.4;
}
// v26 secondary motion: tóc dài/váy vung TRỄ nhịp sau đầu/thân (lag ~0,14s),
// biên độ theo hành động; rest = đứng yên hẳn (rest->action->stop, không rung).
function applySecondary(char, o = {}) {
  const u = char.userData;
  if (!u.hairPivot && !u.skirtPivot && !u.fringePivot) return;
  const lt = o.lt ?? 0, act = o.action || 'idle';
  const amp = { run: 0.20, walk: 0.11, march: 0.12, cheer: 0.14, celebrate: 0.14,
    jump: 0.16, shockjump: 0.16, wave: 0.07, headshake: 0.10, recoil: 0.12,
    hug: 0.05, kneel_look: 0.06, point: 0.06 }[act] ?? 0;
  const f = act === 'run' ? 7.6 : act === 'walk' || act === 'march' ? 5.0 : 4.2;
  const sway = Math.sin(lt * f - 1.1) * amp;          // trễ pha sau nhịp thân
  const lift = Math.max(0, Math.sin(lt * f - 1.4)) * amp * 0.8;
  // v27 gió mưa: tóc/váy nghiêng CÙNG hướng vệt mưa xiên (wind=-1: mưa đổ
  // về -x) + gust chậm lệch pha; không gió thì bias=0, rest vẫn đứng yên.
  const wind = o.wind || 0;
  // v72: wind arrives gust-scaled from player (bursts + lulls); per-character
  // seed phase so the whole cast no longer leans in lockstep, skirt lags hair.
  const seedPh = (o.seed || 1) * 1.7;
  const windBias = wind * (0.13 + Math.sin(lt * 2.3 + seedPh) * 0.022);
  const windBiasSkirt = wind * (0.13 + Math.sin(lt * 2.3 + seedPh - 0.7) * 0.022);
  if (u.hairPivot) {
    u.hairPivot.rotation.z = sway - u.headG.rotation.y * 0.30 + windBias;
    u.hairPivot.rotation.x = lift + u.headG.rotation.x * 0.25;
  }
  if (u.fringePivot) { // v77 fringe lags the head turn, settles at rest
    u.fringePivot.rotation.z = sway * 0.35 - u.headG.rotation.y * 0.14 + windBias * 0.5;
    u.fringePivot.rotation.x = lift * 0.4 - u.headG.rotation.x * 0.18;
    u.fringePivot.rotation.y = -u.headG.rotation.y * 0.10;
  }
  if (u.skirtPivot) {
    u.skirtPivot.rotation.z = -sway * 0.8 - u.torso.rotation.y * 0.22 + windBiasSkirt * 0.85;
    u.skirtPivot.rotation.x = lift * 0.7;
  }
}
// v28 bụi chân theo nhịp bước: vệt mới sinh ở gót lúc đáp chân rồi trôi ra
// sau + loang + mờ; chỉ walk/run trong action window, còn lại tắt hẳn.
function applyDust(char, act, phase, active) { // v91: phase = pha bước (rad)
  const puffs = char.userData.dustPuffs; if (!puffs) return;
  const moving = active && (act === 'run' || act === 'walk' || act === 'march');
  puffs.forEach((puff, i) => {
    if (!moving) { puff.material.opacity = 0; return; }
    const k = ((phase / Math.PI) + i / puffs.length) % 1; // một vệt mỗi bước
    puff.position.set((i % 2 ? 0.18 : -0.18), 0.06 + k * 0.10, -0.28 - k * 0.55);
    const s = 0.7 + k * 1.5; puff.scale.set(1.3 * s, 0.55 * s, s);
    puff.material.opacity = (act === 'run' ? 0.34 : 0.20) * (1 - k);
  });
}
// v76 fabric response: fold strips deepen with the actual joint angles
// (pose-driven, deterministic — rest pose keeps folds faint and still, no
// continuous shake); hem lags a hair behind walk/run sway and wind gusts.
function applyFabric(char, o = {}) {
  const u = char.userData; if (!u.hem) return;
  const bend = (r) => Math.min(1, Math.abs(r) / 1.2);
  if (u.elbowFoldL) u.elbowFoldL.scale.y = 0.2 + bend(u.elbowL.rotation.x) * 1.5;
  if (u.elbowFoldR) u.elbowFoldR.scale.y = 0.2 + bend(u.elbowR.rotation.x) * 1.5;
  if (u.kneeFoldL) u.kneeFoldL.scale.y = 0.2 + bend(u.kneeL.rotation.x) * 1.5;
  if (u.kneeFoldR) u.kneeFoldR.scale.y = 0.2 + bend(u.kneeR.rotation.x) * 1.5;
  if (u.waistFold) {
    const b = Math.min(1, Math.abs(u.torso.rotation.x) / 0.45);
    u.waistFold.scale.y = 0.25 + b * 1.6;
    u.waistFold.position.y = 0.16 - b * 0.03;
  }
  const act = o.action || 'idle', lt = o.lt ?? 0;
  const amp = { run: 0.05, walk: 0.032, march: 0.034, jump: 0.06, shockjump: 0.06, cheer: 0.03, celebrate: 0.03 }[act] ?? 0;
  const f = act === 'run' ? 7.6 : 5.0, ph = o.gaitPhase ?? lt * f; // v91 gấu theo bước thật
  u.hem.rotation.z = Math.sin(ph - 1.3) * amp + (o.wind || 0) * 0.03;
  u.hem.rotation.x = Math.max(0, Math.sin(ph - 1.6)) * amp * 0.7;
  u.hem.position.y = 0.05 + Math.abs(Math.sin(ph - 1.3)) * amp * 0.35;
}
export function poseCharacter(char, o = {}) {
  const p = clamp01(o.lt2 ?? 1);
  let act = o.action || 'idle';
  const isEvent = (act === 'idle' || act === 'none') && o.eventEffect && EVENT_REACTION[o.eventEffect];
  if (isEvent) act = EVENT_REACTION[o.eventEffect];
  if (act === 'idle' || act === 'none' || act === 'freeze') { poseRest(char, o); applyGrip(char, o.grip, o); applySecondary(char, { ...o, action: act }); applyFabric(char, { ...o, action: act }); applyDust(char, act, o.lt ?? 0, false); return act; }
  const ph = actionPhase(p, !!isEvent);
  // v8 (101 QC): action trạng thái (ngã/nằm/ôm bế/ngồi) không được tự đứng dậy
  // ở settle/rest. hold='end': vào pose rồi giữ tới hết cảnh (bạn ngã s06);
  // hold='full': đã ở trạng thái đó từ đầu cảnh (ôm em bé, ngồi đắp chăn).
  if (o.hold === 'full') ph.w = 1;
  else if (o.hold === 'end' && p >= ph.actionEnd) ph.w = 1;
  if (ph.w === 0) { poseRest(char, o); applyGrip(char, o.grip, o); applySecondary(char, { ...o, action: 'idle' }); applyFabric(char, { ...o, action: 'idle' }); applyDust(char, act, o.lt ?? 0, false); return act; }
  const actionDur = o.actionDur ?? 3.4;          // seconds of action clock
  const alt = ph.q * actionDur;                  // frozen before/after the window
  const gaitAmp = { run: 1.25, walk: 1, march: 1.1, sneak: 0.5 }[act];
  const gaitPhase = gaitAmp ? gaitPhaseOf(o, gaitAmp) : null; // v91
  if (gaitPhase !== null) o = { ...o, gaitPhase };
  poseCharacterAction(char, {
    ...o, action: act, lt: alt, t: ph.q, lt2: ph.q,
    talk: ph.phase === 'action' ? o.talk : false, faceT: o.lt ?? 0,
    eventEffect: undefined,                      // reaction already resolved above
  });
  const actPose = capturePose(char);
  poseRest(char, o);
  const restPose = capturePose(char);
  blendPose(char, restPose, actPose, ph.w);
  applyGrip(char, o.grip, o); // v36: tay giữ đúng điểm tiếp xúc xuyên suốt action
  applySecondary(char, { ...o, action: act }); // v26 tóc/váy trễ nhịp
  applyFabric(char, { ...o, action: act }); // v76 nếp vải theo góc khớp + gấu trễ nhịp
  applyDust(char, act, gaitPhase ?? alt * (act === 'run' ? 7.6 : 5.0), ph.phase === 'action'); // v28 bụi, v91 theo bước
  if (ph.phase === 'action') { // talk mouth runs only inside the action window
    const ex = o.expr || char.userData.exprNow || 'smile';
    const mouth = o.talk ? talkMouthAt(o.talkCue ? o.talkCue.local : alt, o.seed ?? 0, o.talkCue) // v80 cue-synced
      : ex === 'laugh' ? 0.75 : ex === 'cry' ? 0.55
      : (ex === 'scream' || ex === 'shock') ? 0.75 : ex === 'scared' ? 0.4 : 0;
    setFaceState(char, ex, blinkAt(o.lt ?? 0, o.seed ?? 0, ex), mouth, o.faceT ?? o.lt ?? 0, 0, 0, o.exprMeta);
  } else { // mouth stops with the action; blink continues
    const ex = o.expr || char.userData.exprNow || 'smile';
    const mouth = ex === 'laugh' ? 0.75 : ex === 'cry' ? 0.55
      : (ex === 'scream' || ex === 'shock') ? 0.75 : ex === 'scared' ? 0.4 : 0;
    setFaceState(char, ex, blinkAt(o.lt ?? 0, o.seed ?? 0, ex), mouth, o.faceT ?? o.lt ?? 0, 0, 0, o.exprMeta);
  }
  return act;
}
