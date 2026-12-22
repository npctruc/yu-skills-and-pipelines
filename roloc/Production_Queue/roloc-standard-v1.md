# Roloc Standard v1 — chuẩn sản xuất đóng băng sau v100

Ken duyệt bản v100 tập 101 "Bảng Điểm Tử Tế" ngày **2026-12-16 17:57** ("ok rồi á")
và ra lệnh ghi nhớ skill/lưu ý để sản xuất các tập sau. File này là chuẩn áp cho
mọi tập Roloc từ 102 trở đi. Nguồn: vòng lặp v41–v100 (`ep101-loop.md`),
`visual-standard-076-plus.md`, `philosophy-standard.md`, `cartoon-filmmaking.md`,
`fairy-tale-staging.md`, phản biện ChatGPT 76/100 + DeepSeek 58/100 (chấm v76,
2026-12-16). Bản v100 render trên máy Ken: 169,800s, 1080×1920, đúng 30fps,
5.094 frame, 111.239.706 B, `D:\Projects\Youtube\101_bang-diem-tu-te_TEST.mp4`.

## 1. Kịch bản — triết lý ẩn (bắt buộc, chấm ≥7/10 mới render)

Mỗi tập: **Triết lý ẩn cụ thể → Luật kỳ lạ hình ảnh hóa → Cái giá tăng dần khó
đảo ngược → Lựa chọn hai phía đều đau → Twist lật ý nghĩa luật → Kết đọng bằng
hành động nhỏ, không giảng đạo → Câu hỏi khán giả tự soi mình.**

- Điền khung 10 dòng trước khi viết cảnh: triết lý, luật thang đo, lỗi hệ thống,
  vật thể chứng, chứng nhân, cái giá đếm được, lựa chọn, twist, kết đọng có vết
  nứt, câu hỏi comment ghim.
- Luật thường là thang đo/xếp loại người; triết lý ẩn là câu hỏi thang đo đó sai
  ở đâu. Nhân vật chính là "lỗi" của hệ thống. Triết lý giấu trong vật nhỏ bị xem
  thường, cài sớm, trả cuối thành bằng chứng. Cái giá trả trước twist.
- Cấm: nói thẳng bài học cuối, triết lý chung chung, luật chỉ gây cười, giá nhẹ,
  twist chỉ bất ngờ, kết trọn vẹn, nhạc buồn ép cảm xúc (audio chỉ giọng đọc).
- Nhóm mạnh: gia đình/ký ức/thời gian; lựa chọn/đánh đổi/bản ngã; điện thoại/
  sự chú ý/lời nói. Tập chủ lực 8–9/10.
- Format: 20 cảnh, 140–170s, luôn <180s; consequence cảnh 1, rule cảnh 3,
  climax 17–18, câu hỏi comment cảnh 20, catchphrase "Ở Mười Ba, không có gì
  miễn phí". Cast cố định Nam (tóc xanh) / Linh (tóc hồng) / Mẹ / Ông Tư, thị
  trấn Mười Ba.

## 2. Hình — nguyên tắc gốc

Mỗi beat trả lời được: **vật gì thay đổi, từ trạng thái nào sang trạng thái nào,
bằng chứng trên màn hình ở đâu.** Không trả lời được thì sửa kịch bản, không render.

- 20 cảnh, 3–5 beat/cảnh; insert+action+result ≥65%, reaction mặt ≤25%,
  establishing ≤10%; không mở beat bằng cận mặt; không quá 3 giây không đổi hình.
- Sáu lớp mỗi cảnh: môi trường sống, prop chính, trạng thái prop A/B, sign/
  counter, hành động nhân vật, phản ứng sau sự kiện.
- Mọi động từ narration hiện đúng nghĩa đen: tay chạm vật, vải che gương, vật
  đổi trạng thái, đi/chạy đổi vị trí thật, dìu/bế hai người cùng di chuyển sát nhau.
- Sự kiện xảy ra đúng từ khóa giọng đọc, không sớm/muộn. Bảng/sign/counter hiện
  đúng giá trị narration nêu, đủ to/rõ, đúng lúc câu được nói (bài học bảng mẹ
  hiện số 0, v21→v22).
- Chân thật = chi tiết đầy đủ + hành động đúng nghĩa đen + cảm xúc đồng bộ +
  thế giới sống + tương tác tự nhiên. KHÔNG cần mô phỏng vật lý/phản chiếu thật.
- Không UI debug trong khung (READY), không crop nhân vật khi insert, ít lớp chữ,
  phụ đề là thoại thật không phải tiêu đề cảnh, staging đa dạng không lặp
  trái-phải 20/20, sign ngắn trong khung không bị che/cắt mép.

## 3. Nhân vật, mặt, diễn xuất

- **Mặt parametric 512px per-kind** (v41–v60): mắt hạnh nhân, Linh có mi, Mẹ mắt
  nhỏ + nếp cười ấm không blush thiếu nữ, Ông Tư mày xám/mí sụp/râu gọn, em bé
  mắt to miệng nhỏ; crossfade biểu cảm ~180ms deterministic theo `exprTimeline`
  (v98), decal cong ôm đầu + cổ (v53), tóc không che mặt (v58/v77 fringePivot/
  temple/sideburn), đạo cụ mặt đúng chỗ: kính giữa mắt, khẩu trang hạ dưới cằm,
  vành mũ không đổ bóng mày (v60).
- Biểu cảm đủ bộ gồm worried/hesitant/tender/bittersweet (v50), nối chuyển biểu
  cảm đúng mốc thoại `exprAt`; determined không thành giận, shock/cry tiết chế,
  blush/miệng há/lệ tiết chế chống cringe (v45/v49). Đọc được ở 64px cỡ điện
  thoại và chống nén H.264 (v42/v51).
- **Emotion congruence mặt + toàn thân**: vui nhảy/bounce/vẫy, sợ co người/lùi,
  giận chống hông/dậm/chỉ, buồn vai sụp/đầu cúi, ngạc nhiên giật mình/tay lên má.
- **Rest-action-rest**: đứng im → anticipation → một hành động → settle → dừng.
  Không idle rung/bounce/sway liên tục; rest chỉ blink + thở/nháy mắt theo cảm
  xúc (v78), chuyển trọng lượng đổi chân trụ 5,5–10,5s/lần chân bám đất (v79),
  tư thế rest bất đối xứng lệch trọng lượng.
- Miệng nhấp theo từng từ phụ đề, dừng ở dấu câu, đóng khi hết cue (v80).
- Tay phụ sống: wave/knock/peek/nod/talk/phone/sit tay phụ không chết cứng (v74).
  Nếp vải trang phục (v76), màu da ấm đào (v75), tương phản nhân vật–nền bằng
  contour hull + fresnel, không phát sáng (v100).

## 4. Eyeline, tiếp xúc, trọng lượng

- Nhân vật đối diện nhau ry 3/4, lệch z tạo chiều sâu, **không xếp hàng ngang
  nhìn camera** (chỉ hook/comment cuối nhìn camera). `cs.lookAtWho` eyeline bạn
  diễn, chia yaw thân/đầu + lệch iris (v69), eyeline theo chiều cao thật (v38),
  two-pass hết trễ một khung (v96), look2 chuyển eyeline theo beat + reaction
  delay lệch pha (v24).
- Đám đông phụ: giữ gaze bạn trò chuyện, liếc hành động chính khi qua gần,
  phản ứng turn/clap/film ngắm đúng focus từng người (v81).
- **Tiếp xúc tay–đạo cụ**: hệ điểm grip tray/basket/wallet/repair/support/carry/
  box/tray_stoop; prop neo tay thật + ngón cái + micro weight-settle (v70), tay
  bám điểm neo, vật theo tay, buông thì tự do; trao bát có cung/lún (v36),
  bế em bé hai tay ôm sát (v38/v70), chăn 3 đoạn rủ có trọng lượng (v36–v37).
- Chân chạm đất không trượt: bước chân theo quãng đường thật (v91), quay thân
  mượt theo góc ngắn nhất khi đổi hướng (v92), bóng tiếp xúc theo độ cao chân,
  bóng mềm dài theo khoảng cách đèn, đèn đường tắt ban ngày (v97), bóng chồng
  lớp không nhấp nháy (v83).

## 5. Bối cảnh sống, continuity

- Ba lớp tiền/trung/hậu cảnh; foreground người đi ngang mép khung không che hành
  động chính (v93), background crowd sống liên tục: walkers theo làn, người đứng
  trò chuyện ra dấu/gật đầu lệch pha (v21/v63/v84 tách lớp sâu, hai chiều tách
  làn tuyệt đối).
- Môi trường phản ứng: mưa deterministic + gust có khoảng lặng (hình, v72),
  vũng mưa phản chiếu đèn + mặt/áo ướt giọt đọng (v85), cổng chợ khép thật và
  nhất quán mọi cảnh chợ (v89–v90), bảng LED diegetic trên cổng/cột không bay
  theo đầu (v25/v73).
- Continuity xuyên cảnh: seed cố định họa tiết đá/sao/gỗ không reset ngẫu nhiên
  (v88), trạng thái prop giữ qua cắt cảnh, gương đã che phải có hành động mở lại,
  chuyển cảnh veil dip + exposure ramp 0,40s (v86).

## 6. Camera

- **Tối đa 2 shot/cảnh**, dolly nhẹ 0,10, camera ổn định, cắt có lý do kể chuyện
  và cắt trên hành động. Cắt 6 góc/cảnh + push-in từng góc = giật (bài học v18/v19,
  Ken chê trực tiếp). Kiểm tra punch envelope không tái diễn giật.
- Chuỗi beat mỗi cảnh qua `cs.actions[]`: đi vào → tiến tới → cầm/trao/dìu →
  phản ứng. Camera tính deterministic sau pose (v95).

## 7. Pill điểm + phụ đề (vùng an toàn Shorts)

- **Pill HUD điểm** (v40, Ken: "thiếu cái số điểm hiện lên, làm vậy mới trực
  quan"): pill đen viền vàng "⭐ ĐIỂM TỬ TẾ X / 100" suốt tập đầu màn hình, tổng
  đếm chạy khi đổi, "+N" xanh bật to bay lên mờ dần đúng lúc được điểm, "-99" đỏ
  khi mất sạch. Data `scene.score {total, from, delta, at}`, vẽ `player.js
  drawHud`. Pill trượt mượt, delta không đè số chính (v94).
- **Phụ đề karaoke**: wrapBalanced ≤2 dòng, không mồ côi 1 từ, neo đáy, nền mờ,
  từ đã qua mờ ấm / từ hiện tại chip vàng / nhãn người nói cyan (v65/v82).
- **Vùng an toàn Shorts UI** (v87): HUD căn CX=324, mép phải tối đa 624/720, đáy
  phụ đề tối đa 1075/1280, hook dưới thanh trên — không bị nút Shorts che.

## 8. Audio — CHỈ GIỌNG ĐỌC (khóa cứng)

Ken chốt 2026-12-16 07:49: *"audio đang ổn. Đừng đụng vào audio. Chỉnh hình thôi.
Đừng cho tiếng gió hay hiệu ứng âm thanh gì hết. Âm thanh chỉ có giọng đọc thôi.
Kể cả truyện studio cũng vậy."*

- **Không tiếng gió, không SFX, không ambience, không drone, không nhạc.** Bỏ qua
  mọi đề xuất audio của AI khác (ambience có kiểm soát của DeepSeek đã bị bác).
- Roloc: Voice 1 Sprightly Sprinkler `avocado_v2:vd3_qvd_00052`, speed 108, tiếng
  Việt, giọng trung vui. Truyện audio: HoaiMy Edge TTS +5%. Cả hai chỉ giọng đọc.
- Bài học: wind noise bed chạy suốt video = tiếng xào xạc lặp lại Ken nghe ra ở
  v60; drone/SFX cue còn trong mix cũ phải loại ở mix mới, không phá bản Ken đã
  thấy ổn khi chưa có bản giọng-đọc-duy-nhất kiểm chứng.
- Mux loudnorm I=-14:TP=-1.5:LRA=11, AAC 160k mono 48kHz.

## 9. Render + chuyển file

- Output: Shorts 9:16, **1080×1920, H.264, đúng 30fps**, <180s, phụ đề đọc được,
  không frame đen/hỏng. Final máy Ken `D:\Projects\Youtube\Final_Videos\`, script
  `D:\Projects\Youtube\Scripts\`, test `D:\Projects\Youtube\<id>_..._TEST.mp4`.
- **Render fast WebCodecs** (`renderQueueFast`, queue=fast) trên RTX 4060 máy Ken,
  profile `D:\Projects\Youtube\render\chrome-rtx`, foreground + cờ chống
  throttling: v100 ra đúng 30/1 fps, 5.094 frame. Đường realtime MediaRecorder
  queue=1 chỉ ~28,5fps — chỉ fallback khi fast lỗi. Script một chạm:
  `~/workspace/youtube-roblox/render-onetouch/`.
- Bundle phẳng 16 file, chỉ `episodes/<id>.json`, manifest 1 tập, verify testzip
  + md5 khớp nguồn, backup theo version không ghi đè backup cũ.
- **Mọi file/data trên laptop Ken trong `D:\Projects`, KHÔNG BAO GIỜ ổ C** kể cả
  tạm/Downloads/Desktop/AppData; tool bắt buộc ghi C: thì dừng báo Ken.
- **Chuyển file chỉ SFTP qua ngrok**: không Google Drive, không tải qua Chrome
  (Save As treo máy, Ken dùng IDM, không thư mục tải cố định). Lấy xong xác minh
  xóa file máy Ken; up video xong xác minh xóa bản phía Yu.
- Ken duyệt ok mới kéo MP4 về phía Yu để tự upload; không nhờ Ken chọn tệp.
  Upload: AI disclosure = YES, not made for kids, playlist, verify public từng video.

## 10. QC + vòng lặp + đa AI chấm

- **QC 20 cảnh × 3 thời điểm = 60 setTime, 0 page error** + QC cận mặt + raster
  cảnh đại diện xem trực tiếp + sheet mặt cỡ điện thoại, trước khi báo Ken.
- Tự xem render: tắt tiếng vẫn hiểu, nghe không hình vẫn rõ, rồi mới báo.
  Kiểm silhouette, tiếp xúc, eyeline, continuity, vùng an toàn, pill/phụ đề.
- **Cấm tự chấm điểm** (Ken 2026-12-15: "sao lại tự chấm. Bạn phải bàn với
  chatgpt chứ"). Yu ghi lỗi quan sát được + đã sửa gì; điểm/phản biện do AI khác.
- **Phản tư đa AI ≥2 AI/vòng**, xoay ChatGPT/DeepSeek/Gemini/Grok/Perplexity/
  Copilot/Qwen, text-only qua Chrome Ken (device browser, reuse tab, đóng tab
  ngay khi xong), **không gửi ảnh cho ChatGPT** (quota ảnh free hết). Đăng nhập
  trang AI chỉ chọn Google `npctruc@gmail.com`; đòi mật khẩu/mã thì dừng báo Ken.
  Chrome Ken không khả dụng thì ghi đúng câu đó, không mở cloud rồi báo hết phiên,
  vòng sau gửi bù.
- Mỗi vòng một vai/góc nhìn mới không lặp, tự đề xuất tự sửa, backup version,
  ghi `ep101-loop.md`. Aim at final target, milestone chỉ để báo cáo.
- Ưu tiên repo/library có sẵn fork/adapt trước khi build từ đầu, ghi đã xét gì.
- Báo cáo: số thật, không "chưa rõ", không bịa %; Telegram separator 30 dấu `=`
  khi Ken bật báo cáo (tạm ngưng từ 2026-12-16 09:19, chỉ báo khi cần Ken/v100).

## 11. Còn yếu đã biết (không giấu)

- ChatGPT/DeepSeek chấm v76 là candidate baseline, chưa golden: chưa xem footage
  trực tiếp, thiếu QC mù. Ken duyệt v100 là verdict thật đầu tiên của chuẩn này.
- s14/s04/đầu s13 còn chỗ nhân vật chìm vào nền (v100 lowFrac 0,275/0,261/0,320).
- Tay–vải chưa IK pixel-perfect; reflection actor stylized.
- QC raster 20×3 của v52 còn nợ (8–9/60 khung) — không chặn chuẩn v1.
- Thử chuẩn trên tập mới (102+) là phép thử nhân rộng; lỗi template nhân theo lô
  nên tập đầu theo chuẩn mới phải QC kỹ như tập mẫu.
