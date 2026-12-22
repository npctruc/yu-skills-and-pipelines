# Pipeline v2 — phong cách @rotoichoi (2026-12-13)
Ken chốt: tập 021–030 dài 120–170s, cắt cảnh 1–2s/shot, làm hết như họ.
Tương thích ngược 001–020: đã test still tập 001 (camera/expr cũ nguyên vẹn).

## 1. Shot-list trong scene (player.js)
Mỗi scene thêm `shots[]` — nhiều cú cắt trong 1 scene, mục tiêu 1–2s/shot:
```json
"shots": [
  {"preset":"wide","dur":1.6},
  {"preset":"close_prop","dur":1.6},
  {"preset":"close_face","target":"nam","dur":1.6,"punch":true,"expr":{"nam":"shock"}},
  {"preset":"medium","target":"npc","dur":1.6,"expr":{"nam":"cry"}}
]
```
- Thời gian: `at`/`dur` = giây từ đầu scene, hoặc `at_frac`/`dur_frac` = tỉ lệ scene.
  Không ghi `at` → nối tiếp nhau; không ghi `dur` → chia đều scene.
- Preset: `wide` (toàn), `medium` (trung), `close_face` (cận mặt), `low_angle` (góc thấp),
  `high_angle` (góc cao), `over_shoulder` (qua vai người còn lại), `close_prop` (cận vật —
  điểm ngắm `shot.focus:[x,y,z]` hoặc `props.propFocus`).
- `target`: tên nhân vật (`"nam"`) hoặc index trong `chars`.
- `punch:true`: zoom punch-in nhanh (fov 46→37 trong 0.22s) — dùng ở beat twist/sốc.
- `expr:{who:expr}`: đổi biểu cảm đúng đầu shot.
- `camera:{from,to,look}`: ghi đè preset bằng camera tay như cũ.
- Mọi shot tự push-in nhẹ (dolly) để khung không đứng yên.
- Lười viết tay: `"autoShots":true, "shotLen":1.6` → tự luân phiên
  wide→medium→close_face(punch)→medium→low_angle→close_face→medium→high_angle,
  target luân phiên 2 nhân vật đầu. Scene dài ~7s ≈ 4–5 shot.
- Scene không có shots/autoShots → camera cũ (from/to/look) như 001–020.

Công thức nhịp gợi ý (theo phân tích): hook = close_prop/close_face luật đang xảy ra →
wide establishing → medium đối thoại → close_face biểu cảm ở mỗi beat → close_prop vật-số
khi luật đổi → low_angle ở cao trào → close_face cry/love ở kết cảm xúc.

## 2. Biểu cảm cực đoan mới (character.js)
`shock` (mắt tròn xoe miệng O), `cry` (nhắm mắt, nước mắt chảy, miệng há),
`laugh` (cười lớn hở răng), `love` (mắt trái tim). Cũ giữ nguyên:
smile/scared/grin/blank/sad/angry/smug/neutral.
Dùng qua `expr`, `expr2`+`exprAt`, hoặc `shots[].expr`.

## 3. Nhân vật phụ + trang phục nghề (character.js)
- `"who":"npc"` nhân vật phụ generic; đổi màu qua `"palette":{"top":0x...,"hair":0x...}`.
- `"job"`: `vendor` (bán hàng: tạp dề+mũ), `guard` (bảo vệ), `police` (công an),
  `doctor` (bác sĩ: blouse+chữ thập+khẩu trang), `teacher` (kính+sách),
  `farmer` (mũ rơm), `chef` (mũ bếp), `student` (khăn quàng đỏ).
  Job tự đổi màu áo/quần + phụ kiện; áp được cả cho nam/linh (đổi vai theo tập).

## 4. Env + đạo cụ sống (envs.js, khai qua props của scene)
Env mới: `market` (chợ, `props.sign`), `forest` (rừng, `props.dusk` + đom đóm),
`clock_tower` (tháp đồng hồ, `props.time`, `props.sunset`), `street_sunset` (hoàng hôn).
Props dùng mọi env:
- `"crowd":8` đám đông nền (idle + đi lại), chỉnh `crowdSeed/crowdX/crowdZ/crowdY`.
- `"weather":"rain"` mưa rơi (`rainN`), `"weather":"fog"` sương mù.
- `"priceBoard":"5.000đ"` bảng giá đứng (`priceX/priceY/priceZ/priceRy/priceW/priceH`) +
  `"signValues":[{"at_frac":0,"text":"5.000đ"},{"at_frac":0.5,"text":"50.000đ"}]`
  → số tự nhảy theo thời gian ("show luật bằng số"). clock_tower dùng chung signValues
  để đổi giờ trên mặt tháp. Chữ tự co vừa bảng.
- textPlane cũ cũng tự co chữ vừa khung (hết cắt chữ biển hiệu).

## 5. Audio (produce3d.py + mux_final.sh)
Mux thêm `loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000` (chuẩn YouTube −14 LUFS).
Tập dài 120–170s: không cần đổi gì — prepare/manifest theo scene, cứ tăng số scene
(~18–26 scene/tập nếu mỗi scene ~6–7s thoại + 4–5 shot). TTS cache theo scene id như cũ.

## 6. Test đã chạy
- `episodes/_v2test.json` (4 scene: market+crowd+bảng giá nhảy số+shock/cry,
  forest dusk+mưa+doctor+autoShots, clock_tower sunset+guard+laugh/love,
  street_sunset+sương+crowd) + `v2still.mjs` chụp 8 still swiftshader: đạt sau khi
  nới close_face/close_prop và auto-fit chữ bảng.
- Still tập 001 cũ: nguyên vẹn (tương thích ngược).
- loudnorm: test ffmpeg sine → 48kHz ok.
- Chưa test: render full realtime trên RTX (Ken/parent chạy khi sản xuất 021),
  bản mux_all.ps1 trên máy Ken cần cập nhật loudnorm như bản VM.
