# Chuẩn hình từ tập76 (Ken chốt 2026-12-13)
- Mỗi beat: vật gì thay đổi, trước->sau, bằng chứng trên khung. Không có thì sửa kịch bản.
- 20 cảnh, 3-5 beat/cảnh; insert+action+result >=65%, reaction mặt <=25%, establishing <=10%; cấm cận mặt mở beat; không >3s không đổi hình.
- 6 lớp: môi trường sống, prop chính, trạng thái A/B, sign/counter, hành động nhân vật, phản ứng sau sự kiện.
- Prop/event layer + visual verbs tái sử dụng; SFX khớp sự kiện; sync từ khóa TTS.
- Animation nhân vật: khớp đầu/tay/chân/thân linh hoạt, hài hước squash-stretch, blink, miệng, biểu cảm mượt, look-at prop.
- Ưu tiên repo GitHub có sẵn: img2threejs, TripoSR, postprocessing, camera-controls, WhisperX, VieNeu-TTS, anime.js, Rapier, glTF-Transform; AI video chỉ insert phụ không mặt.
- QC: >=90% beat có sự kiện, >=15 insert, >=8 before/after, tắt tiếng hiểu >=70%.
- ChatGPT tư vấn: https://chatgpt.com/g/g-p-6b1d8f7c624c8191bb7480c2495908ac-youtube/c/6b1e7427-9d4c-83ec-8ce1-4562ad68b455
- Ken 18:34: thời gian + dung lượng không quan trọng, chất lượng từng screen quan trọng nhất, càng nhiều chi tiết càng tốt. Mọi động từ trong narration/action phải có hình thật: tay chạm vật, vật đổi trạng thái, che/phủ/mở/vỡ/phản chiếu đúng nghĩa đen (vd Ông Tư che gương = thấy ông kéo vải phủ kín gương).
- Cảm xúc đồng bộ mặt + toàn thân: vui=nhảy/nhún/vẫy, sợ=co người/run/lùi, giận=chống nạnh/dậm chân, buồn=vai sụp/cúi đầu, ngạc nhiên=giật nảy/ôm má.
- Mục tiêu tối thượng (Ken 18:36): chân thật nhất có thể dù làm bằng AI — vật lý, ánh sáng/bóng đổ, phản chiếu, chất liệu, chuyển động tự nhiên, camera như quay thật, âm thanh môi trường.
- Đính chính Ken 18:36: vật lý/phản chiếu KHÔNG cần. Chân thật = chi tiết đầy đủ + hành động đúng nghĩa + cảm xúc đồng bộ + thế giới sống.
- Trọng tâm: tương tác + cử động như thật (nhân vật-vật, nhân vật-nhân vật, trọng lượng/nhịp cơ thể tự nhiên).
- Không mất chuyển động: nhân vật/vật luôn chuyển động liên tục, không frame chết, chuyển cảnh giữ đà.
- Chuyển động/sự việc khớp đúng giọng đọc: sự kiện xảy ra đúng từ khóa narration, không sớm/muộn.
- ChatGPT cải tiến thêm: semantic screen contract (ai-động từ-vật-dụng cụ-tiếp xúc-biến đổi-bằng chứng-trạng thái cuối), world state/continuity ledger, shot grammar/trục180, attention direction 1 điểm chính, location/lighting bible, material storytelling, ambient life, anticipation/follow-through/weight-shift/micro-expression, comedy timing, foley khớp contact, transition theo nghĩa, NPC phản ứng, mặt theo lớp+cường độ1-5, tóc/áo follow-through, color script, QC tắt tiếng hiểu>=80%.
- CHUẨN PIPELINE v2 (áp 076): semantic contract mỗi cảnh {actor,verb,object,tool,contact,change,evidence,endState}+worldState continuity; shot grammar wide->interaction->insert prop->result->reaction->wide; attention 1 focusPoint; emotion-body congruence trong poseCharacter (vui nhảy/vẫy, sợ co/run, giận chống nạnh/dậm chân, buồn sụp/cúi, ngạc nhiên giật nảy/ôm má, confused gãi đầu) + exprIntensity1-5; detail layer môi trường sống (dust, plants, frames, books, lamp, NPC crowd, birds, flags, fountain...); interaction literal (cover_mirror tay kéo vải họa tiết phủ dần, touch_mirror, hug, sing+mic, hold_dress, kneel_look, raise_hand, heart_hands); reflection actor làm ngược trong gương; handheld camera drift; bóng mềm PCFSoft.
- Animation rest-action-rest (Ken 19:58): nhân vật đứng im, làm 1 hành động rồi dừng; không cử động liên tục.
- v4 (Ken 19:58): nhân vật ĐỨNG IM -> anticipation -> 1 action -> settle -> đứng im giữ pose. Không cử động liên tục/idle nhún/vẫy/lắc nền; rest chỉ chớp mắt. NPC cũng vậy (đứng yên, hoặc 1 lượt đi rồi dừng). QC076: rest delta=0 cả 20 cảnh.
- BÀI HỌC v4 (Ken 21:15): không để UI debug trong khung; không crop nhân vật khi insert; tiếp xúc tay-vật phải thật; tối đa 1 lớp chữ chính + phụ đề thoại; biểu cảm đúng tông narration; môi trường phân biệt địa điểm; continuity trạng thái prop; staging đa dạng; tự QC 20 cảnh trước khi báo Ken.

## Bài học v19/v20 (Ken 2026-12-14: giật frame + thiếu chân thực)
- Cắt 6 góc/cảnh = giật; tối đa 2 shot/cảnh, dolly nhẹ (0.10), camera ổn định.
- Chân thực = staging như hoạt hình cổ tích: nhân vật đối diện nhau (ry 3/4),
  lệch z tạo chiều sâu, KHÔNG xếp hàng ngang nhìn camera.
- Mỗi cảnh là chuỗi beat theo lời kể: đi vào -> tiến tới -> cầm/trao/dìu ->
  phản ứng. Dùng cs.actions[] timeline (player.js v20), vị trí tích lũy.
- Động từ di chuyển trong narration bắt buộc có walk/run đổi vị trí thật;
  dìu/bế = hai nhân vật cùng di chuyển sát nhau.
- Tham chiếu: Production_Queue/fairy-tale-staging.md.
