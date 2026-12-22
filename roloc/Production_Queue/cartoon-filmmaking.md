# Dựng phim cartoon/hoạt hình kể chuyện → pipeline Roloc

Research 2026-12-14. Mục tiêu: thế giới như người thật đang tương tác, không
"đơ đơ thiếu chi tiết". Đọc kèm `fairy-tale-staging.md` (quan sát cổ tích VN)
và `visual-standard-076-plus.md` (chuẩn đã chốt). File này là lý thuyết
cartoon tổng quát, chia 3 mảng Ken yêu cầu: **NHÂN VẬT — BỐI CẢNH — HÀNH
ĐỘNG**, mỗi mảng có quy tắc áp thẳng vào code/data hiện tại
(`pipeline3d/player.js`, `character.js`, `envs.js`, `episodes/*.json`;
đã có `cs.actions[]` timeline, 2 shot/cảnh, crowd sống, `lookAtWho`).

Nguyên lý gốc của mọi mảng: **mọi chuyển động phải có nguyên nhân (ý định,
lực, mất thăng bằng) và hệ quả lan qua cơ thể có độ trễ rồi lắng xuống có
trọng lượng.** Animation "chết" thường hỏng ở 1 trong 3: không nguyên nhân
(rung ngẫu nhiên), không lan truyền (mọi thứ chuyển động cùng lúc), không
trọng lượng (trôi, trượt chân).

---

## 1) NHÂN VẬT — thiết kế, biểu cảm, ngôn ngữ cơ thể, acting

### 1.1 Thiết kế đọc được trong 1 giây
- **Silhouette test:** tô đen toàn bộ nhân vật, bỏ màu/chi tiết trong — vẫn
  phải nhận ra ai, vai gì, thái độ gì. Silhouette mạnh tách rõ đầu/thân/tay
  chân/tóc/đồ đặc trưng; khoảng trống âm (negative space) giữa tay-thân,
  dưới áo, quanh prop làm pose đọc được.
- **Shape language:** tròn = mềm/thân thiện/trẻ; vuông = vững/cứng/uy quyền;
  tam giác/chéo nhọn = nguy hiểm/nhanh/căng. Lặp một họ hình trong đầu,
  trang phục, prop tạo thống nhất; trộn có kiểm soát tạo tương phản.
- **Tỉ lệ kể tính cách trước lời thoại:** đầu to = trẻ/dễ thương; vai hẹp +
  tay dài = mong manh/lo âu; ngực rộng = sức mạnh. Phóng đại **một** thông
  điệp mỗi nhân vật, không phóng đại mọi thứ.
- **Màu mang tính cách + thứ bậc chú ý:** một họ màu chủ đạo, một điểm nhấn;
  nhân vật chính tương phản nhất với nền, NPC nhạt hơn.
- **Appeal** (nguyên tắc 12): không phải "đẹp" mà là rõ ràng, có cá tính,
  biểu cảm được, hợp câu chuyện.

**Áp vào Roloc:**
- Cast hiện tại đã có silhouette riêng (Nam tóc xanh nhọn = tam giác/năng
  động, Linh tóc hồng dài + váy = tròn/mềm, Ông Tư mũ+râu, Mẹ búi tóc).
  Giữ nguyên, nhưng **kiểm silhouette ở still QC**: chụp 3 thời điểm/cảnh,
  nếu hai nhân vật chồng thành một khối đen không tách được → đổi vị trí z/x
  hoặc pose tay tạo khoảng trống âm.
- NPC/crowd: giảm bão hòa màu 20–30% so với cast chính, không dùng tóc
  xanh/hồng; đa dạng chiều cao (`scale` 0.88–1.05) và kiểu tóc để không
  "clone". Thêm 1–2 phụ kiện nghề (mũ, giỏ, balo) thay vì đổi mặt.
- Cấm pose "tay buông song song thân" khi đứng chờ: tay phải có việc
  (cầm prop, chống hông, khoanh, gãi đầu) hoặc lệch bất đối xứng.

### 1.2 Biểu cảm: mặt + cơ thể cùng một câu
- Mặt nói **cảm xúc cụ thể** (mày + mắt + miệng phối hợp), cơ thể nói
  **thái độ/năng lượng tổng thể** (đường cong cột sống, vai, phân bổ trọng
  lượng). Chuẩn: che mặt vẫn đọc được tâm trạng qua cơ thể.
- Tư thế thói quen củng cố tính cách: tự tin = đứng thẳng vai mở; lo âu =
  khom, táy máy; buồn = vai sụp đầu cúi; háo hức = nghiêng về trước.
- **Mắt dẫn, cơ thể theo:** nhân vật nghĩ trước khi hành động — ánh mắt
  chuyển tới mục tiêu trước, đầu quay theo, rồi thân mới chuyển. Đây là
  "acting là suy nghĩ hiện hình".
- Biểu cảm đổi **sau sự kiện** một nhịp ngắn (phản ứng), giữ pose đủ lâu
  để đọc, không đổi mặt liên tục.

**Áp vào Roloc:**
- Đã có emotion-body congruence + `exprIntensity` 1–5: giữ, nhưng thêm
  **pose nền theo tính cách** khi idle trong actions[]: Nam nghiêng trước
  nhẹ + tay hay chỉ/vẫy; Linh đứng thẳng, tay ôm trước; Ông Tư chậm, tay
  sau lưng; Mẹ tay luôn bận việc nhà. Idle không còn là pose trung tính
  giống hệt nhau.
- Thêm action `glance` (liếc mắt/đầu về mục tiêu 0,2–0,3s) dùng làm
  anticipation trước turn/walk/point: mắt → đầu → thân.
- Trong annotate: mỗi beat ghi `expr` cho đoạn **sau** sự kiện, không ghi
  từ đầu cảnh; người nghe đổi expr khi nghe xong câu, không đồng loạt.

### 1.3 Acting beats
- Một beat = một ý định đọc được trong một câu: "Nam khoe điểm", "Linh
  nghi ngờ", "Ông Tư cảnh báo". Không ý định = chưa animate.
- Pose-to-pose: khóa các **golden pose** (tiếp xúc, cực trị, breakdown)
  trước, silhouette đọc được, rồi mới nội suy. Hold pose tốt lâu hơn là
  chuyển động liên tục mờ nhạt (bài học limited animation TV: snap vào
  pose rõ, giữ khi nói, snap sang pose tiếp).
- **Moving hold:** giữ pose nhưng không chết hẳn — chớp mắt, thở rất nhẹ,
  mắt đảo nhỏ. Khác hẳn rung lắc: biên độ 1–3% chuyển động trước.

**Áp vào Roloc:**
- `cs.actions[]` chính là pose-to-pose: mỗi đoạn 1 beat, có `at/span`.
  Quy tắc annotate: 3–5 beat/nhân vật/cảnh, mỗi beat ghi ý định trong
  comment kịch bản; beat giữ pose (idle có pose tính cách) xen giữa.
- Rest-action-rest đã chốt giữ nguyên cho nhân vật chính; moving hold chỉ
  gồm blink (đã có) + eye dart khi có `glance`. Không thêm idle bob.

---

## 2) BỐI CẢNH — môi trường sống, chi tiết, ánh sáng, chiều sâu

### 2.1 Ba lớp chiều sâu
- **Foreground:** vật gần camera (cột, lá, quầy, vai người) tối hơn, chi
  tiết hơn, dùng ít, **không che hành động** — tạo khung và cảm giác "đang
  ở trong thế giới".
- **Midground:** nơi hành động chính diễn ra — rõ nhất, tương phản mạnh nhất.
- **Background:** xa, nhạt, ít bão hòa, hơi xanh (atmospheric perspective),
  hình đơn giản; chuyển động chậm.
- **Value separation:** mỗi lớp một dải sáng/tối riêng để không dính nhau;
  tương phản mạnh nhất đặt ở lớp hành động.
- Môi trường phải trả lời: ai sống ở đây, chuyện gì xảy ra, giờ nào/thời
  tiết gì, tâm trạng gì, nhìn vào đâu đầu tiên. Chi tiết là **đồ sẽ được
  dùng** hoặc kể đời sống (giỏ, giường, bàn, biển hiệu), không phải rác
  trang trí.

### 2.2 Ánh sáng và màu
- Một nguồn sáng chủ đạo nhất quán mọi lớp; bóng đổ cùng hướng.
- Palette theo tâm trạng địa điểm/thời gian: chợ sáng ấm bão hòa, hẻm mưa
  đêm lạnh tương phản, nhà tối ấm đèn vàng. Nhân vật chính luôn tách khỏi
  nền bằng tương phản giá trị (sáng trên tối hoặc ngược lại).
- Depth of field (mờ lớp không tập trung) là công cụ dẫn mắt; với three.js
  rẻ hơn là giảm chi tiết/bão hòa lớp xa + fog nhẹ.

### 2.3 Thế giới sống (ambient life)
- Nhân vật phụ làm việc nền năng lượng thấp: đi qua có hướng, đứng trò
  chuyện ra dấu, bán hàng, quét sân, dắt xe. Hai lỗi phải tránh: **lặp lại
  máy móc** (mọi người cùng nhịp) và **không phản ứng với sự kiện** (bảng
  điểm nổ pháo mà đám đông đứng im như tượng).
- Ambient phi nhân vật: chim bay, lá rơi, khói bếp, cờ/quạt quay, đèn
  nhấp, mưa, bóng cây lay — chuyển động chậm, biên độ nhỏ, lệch pha nhau.
- Limited animation TV sống nhờ: hold pose + miệng/chớp mắt + cycle tái
  dùng + camera pan trên nền. Roloc là 3D realtime nên không cần tiết kiệm
  frame, nhưng học được: **ít chuyển động mà đúng chỗ** thắng nhiều chuyển
  động vô nghĩa.

**Áp vào Roloc:**
- Mỗi env khai 3 lớp rõ trong `envs.js`: foreground 1–2 vật mép khung
  (x ≈ ±3,8–4,6, z gần hơn nhân vật 1–1,5), midground sân diễn trống,
  background kiến trúc + crowd lane. Kiểm still: có vật tiền cảnh không,
  có che mặt/prop không.
- Crowd sống đã có (đi làn hậu cảnh + trò chuyện ra dấu): thêm
  **phản ứng sự kiện** — khi event nổ (điểm cộng, pháo giấy), crowd gần
  nhất quay đầu/vỗ tay 1 nhịp rồi thôi; lệch pha theo seed, cấm đồng bộ.
- Mỗi địa điểm một **ambient signature** cố định: chợ = cờ + người qua lại
  + quầy; phố = chim + cây lay + xe qua xa; nhà = đèn ấm + khói cháo;
  lớp học = đồng hồ + quạt; bến xe = biển tuyến + người chờ. Khai trong
  `detail` mặc định theo env, không annotate tay từng cảnh.
- Fog/atmospheric: scene ngoài trời thêm `THREE.Fog` nhẹ cùng màu trời;
  background giảm bão hòa bằng vật liệu nhạt hơn thay vì thêm đèn.
- Bảng điểm/sign là **vật trong thế giới** gắn kiến trúc (cổng chợ, cột),
  không bay theo đầu/prop. Chữ trong khung tối đa 1 lớp + phụ đề.

---

## 3) HÀNH ĐỘNG — chuỗi hành động, tương tác, timing

### 3.1 Mười hai nguyên tắc, bản áp dụng thực tế
1. **Squash & stretch:** trọng lượng/mềm dẻo; ít cũng có tác dụng (mặt,
   đáp đất). Giữ thể tích.
2. **Anticipation:** chuyển động chuẩn bị ngược hướng — cúi trước khi nhảy,
   liếc trước khi quay đầu, kéo tay trước khi trao/ ném. Chuẩn bị khán giả
   + tạo lực.
3. **Staging:** trình bày ý tưởng rõ không thể hiểu nhầm — bố cục, camera,
   silhouette hướng mắt vào điểm quan trọng nhất, bỏ rối khung.
4. **Pose to pose:** khóa pose chính trước (đã là actions[]).
5. **Follow-through & overlap:** các phần cơ thể dừng ở thời điểm khác
   nhau; tóc/áo/tay tiếp tục sau khi thân dừng; đầu trễ sau ngực, tay trễ
   sau vai. Không gì dừng cùng lúc.
6. **Slow in/out:** tăng/giảm tốc; spacing dày ở hai đầu, thưa ở giữa.
   Chuyển động đều tốc độ = máy móc.
7. **Arcs:** tay/đầu/vật ném đi theo cung, không đường thẳng.
8. **Secondary action:** hành động phụ củng cố hành động chính (vẫy tay khi
   đi, mặt diễn khi chạy) — hỗ trợ, không cướp chú ý.
9. **Timing:** số frame = tốc độ + trọng lượng + cảm xúc. Nặng thì chậm
   vào, nén sâu, lắng lâu; nhẹ/vui thì nhanh, nảy.
10. **Exaggeration:** đẩy pose/timing rõ hơn thật một nấc, nhất là ở
    thumbnail Shorts.
11. **Solid posing:** trọng tâm trên đế chống đỡ, pose cân bằng, line of
    action rõ (đường cong C/S đầu→chân).
12. **Appeal:** rõ, có cá tính, kết nối được.

Số liệu tham khảo (24fps, nhân 1,25 cho 30fps): anticipation cử chỉ nhỏ
2–4 frame, với tay 4–6, nhảy/ném 6–12; overlap trễ 1–2 frame/khớp dọc
chuỗi; follow-through vượt 5–15% rồi lắng 6–12 frame; đáp đất nén 4–8
frame; moving hold trôi 1–3% biên độ.

### 3.2 Chuỗi hành động và tương tác
- Beat chuẩn: **ý định (mắt nhìn) → anticipation → hành động chính →
  tiếp xúc/biến đổi → follow-through/lắng → phản ứng của người kia.**
- Tương tác phải có **tiếp xúc thật**: tay chạm đúng vật, vật đổi trạng
  thái, trọng lượng truyền qua (dìu = người kia nghiêng theo, bế = người
  bế thấp xuống một chút, trao = hai tay gặp nhau ở điểm giữa rồi prop
  đổi chủ).
- Hành động hai người là **một hệ**: khóa khoảng cách, pha, eyeline giữa
  hai người; người nhận phản ứng lệch 0,2–0,4s sau người cho.
- Cắt **trên hành động** (đang bước/đang vươn tay thì cắt góc khác vẫn
  tiếp tục), giữ hướng chuyển động qua cắt (screen direction).

### 3.3 Blocking, eyeline, trục 180°
- Blocking = biên đạo vị trí + di chuyển trong chiều sâu; vị trí kể quan
  hệ quyền lực/cảm xúc trước lời thoại (cao/trung tâm = mạnh; thấp/cô lập
  = yếu; tiến tới = áp lực/thân mật; lùi = sợ/từ chối).
- Vẽ bản đồ trên xuống: trục hành động nối hai người đối thoại, camera ở
  một phía trục suốt cảnh → trái/phải không lật qua cắt. Ba người = tam
  giác, mỗi lúc một cặp chính có trục riêng, đổi cặp thì về wide reset.
- Eyeline khớp: A nhìn phải sang B thì B nhìn trái lại A; cao thấp theo
  chênh lệch chiều cao/ngồi-đứng.
- Shot có lý do: wide = ở đâu/quan hệ, medium = tương tác, close = cảm
  xúc, insert = tay/vật quyết định. Over-shoulder cho hội thoại. Khung dọc
  hẹp: cần neo rõ hơn, wide ngắn thiết lập, single sạch, tránh two-shot
  chật.
- Camera phần lớn cố định để nhân vật diễn; pan theo người đi ngang, push
  rất chậm chỉ khi hé lộ/căng thẳng. Không nhảy góc không lý do.

**Áp vào Roloc:**
- `actionPhase` đã có rest→anticipation→action→settle→rest: kiểm tham số
  theo số liệu trên (anticipation hiện 12–20% đoạn — với đoạn 2s là
  0,16s ≈ 5 frame@30, hợp lý; đoạn ngắn <1s thì anticipation phải rút
  còn 2–4 frame, không theo % cứng).
- Thêm action: `glance` (mắt/đầu dẫn), `give`/`receive` (hai tay gặp điểm
  giữa + prop đổi chủ), `escort` (cặp walk khóa khoảng cách 0,55 + tay
  đỡ + người được dìu nghiêng nhẹ), `carry` (bế/xách: thân thấp xuống,
  tay khóa prop), `react` (giật mình/lùi nửa bước sau sự kiện).
- Overlap/follow-through trong `character.js`: đầu trễ 2–3 frame sau
  ngực, tay trễ 2–4 frame sau vai, tóc/váy/áo khoác lắc tắt dần sau khi
  dừng (spring đã có wobble — gắn vào tóc Linh, váy, áo khoác, chuông em
  bé). Kiểm: dừng walk mà mọi thứ dừng cùng frame = lỗi.
- Arcs: tay vươn/trao/chỉ đi theo cung (thêm độ võng y giữa đoạn), đầu
  gật theo cung nhỏ; walk bob đã có — giữ biên độ nhỏ.
- Prop attach vào tay + handoff tại beat trao (đã nêu ở fairy-tale):
  prop parent theo tay, offset cố định; tại `give`, chuyển parent sang
  tay người nhận đúng frame hai tay gặp nhau + SFX tiếp xúc.
- Annotate rule: mỗi cảnh ghi trục 180° (ai trái/ai phải) và giữ nguyên
  qua 2 shot; nhân vật đi ngang khung giữ nguyên hướng qua cắt; đổi phía
  phải có wide reset hoặc đi vòng thấy được.
- Timing theo trọng lượng: bế em bé/xách giỏ nặng = walk chậm hơn 15%,
  đáp bước nén sâu hơn; chạy không tải = nhanh, ít nén. Khai `weight`
  0–1 theo đoạn action để poseWalk/poseCharacter chỉnh biên độ.

---

## 4) Ưu tiên tác động / công sức

| # | Việc | Mảng | Tác động | Công sức |
|---|---|---|---|---|
| 1 | Annotate mọi cảnh theo chuỗi beat actions[] + trục 180° + eyeline `lookAtWho` (đã làm cho 101, thành chuẩn cho tập sau) | Hành động | Rất cao | Thấp (data) |
| 2 | `glance` anticipation mắt-dẫn + pose nền tính cách khi idle | Nhân vật | Cao | Thấp |
| 3 | Prop attach tay + `give/receive` handoff + SFX tiếp xúc | Hành động | Cao | Trung bình |
| 4 | Crowd phản ứng sự kiện lệch pha + ambient signature theo env | Bối cảnh | Cao | Trung bình |
| 5 | Foreground layer + fog/value separation theo env | Bối cảnh | Trung bình-cao | Thấp-trung bình |
| 6 | Overlap đầu/tay + follow-through tóc/váy/áo/chuông | Hành động | Trung bình-cao | Trung bình |
| 7 | `escort/carry/react` action hai người khóa pha | Hành động | Trung bình-cao | Trung bình |
| 8 | NPC giảm bão hòa + đa dạng scale/tóc/phụ kiện nghề | Nhân vật | Trung bình | Thấp |
| 9 | `weight` theo đoạn (nặng/chậm/nén) + arcs tay | Hành động | Trung bình | Thấp-trung bình |
| 10 | Sign diegetic gắn kiến trúc, bỏ sign bay | Bối cảnh | Trung bình | Trung bình |

QC mỗi cảnh (tắt tiếng): hiểu chuyện gì xảy ra không; ai nhìn ai; tay có
chạm vật không; silhouette tách được không; có lớp tiền/hậu cảnh không;
đám đông có sống mà không cướp khung không; dừng chuyển động có gì còn
lắng tiếp không.

## Nguồn đã đọc
- Animation Mentor (Don Kim, cựu Disney Animation) — 12 nguyên tắc:
  https://www.animationmentor.com/blog/tutorial-12-principles-of-animation/
- StoryboardArt.org (Sergio Paez, animation director) — trục 180°, eyeline,
  coverage, khung dọc: https://storyboardart.org/storyboard-tutorials/180-degree-rule-film/
- Island Class — môi trường 3 lớp, atmospheric perspective, value
  separation, ánh sáng theo thể loại:
  https://islandclass.org/2026/09/26/conceptualising-environments-layers-depth-of-field/
- CG Spectrum — 12 nguyên tắc, follow-through/secondary action:
  https://www.cgspectrum.com/blog/12-principles-of-animation
- Pluralsight — timing/spacing, moving hold:
  https://www.pluralsight.com/resources/blog/software-development/understanding-12-principles-animation
- Parkland College CSC 188 (Lasseter, principles applied to 3D):
  https://remy.parkland.edu/~dbock/Class/csc188/Lecture/CartoonPrinciples.html
- SIGGRAPH 2007 sketch — nhân vật phụ/ambient, tránh lặp, phản ứng môi
  trường: https://www.eecs.yorku.ca/~pfal/Petros_Faloutsos/Publications_files/SIGGRAPH07Sketch_SecondaryCharacters.pdf
- Pixune — limited animation TV (hold, cycle, pan nền):
  https://pixune.com/blog/what-is-limited-animation/
- Fiveable — character design elements (silhouette, shape language, ngôn
  ngữ cơ thể): https://fiveable.me/lists/character-design-elements
- Illustrators' Lounge — blocking trong visual storytelling:
  https://illustratorslounge.com/culture/how-this-filmmaking-technique-can-improve-your-visual-storytelling/
