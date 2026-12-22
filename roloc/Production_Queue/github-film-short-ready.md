# GitHub repo/skill dựng phim/Shorts có sẵn — đánh giá thẳng (2026-12-13)

Câu hỏi của Ken: có bộ nào sẵn, mình chỉ render, khỏi chỉnh đi chỉnh lại hoài không?

## Kết luận thẳng trước

**Không có repo nào cắm vào là ra Roloc đạt chuẩn.** Lý do: Roloc là truyện nhân vật 3D nhất quán + tương tác prop đúng nghĩa đen + tiếng Việt. Các repo sẵn rơi vào 3 nhóm, nhóm nào cũng thiếu một chân:

1. **Faceless/stock** (MoneyPrinterTurbo): nhanh thật, nhưng hình là stock footage — mất hẳn Nam/Linh/thị trấn Mười Ba.
2. **AI video drama** (Wind Comic, ArcReel): nhân vật nhất quán bằng reference, nhưng mỗi clip tốn API video (Veo/Kling/fal) hoặc GPU lớn; 20 cảnh × 150s là đốt tiền, sửa 1 beat = render lại clip trả phí.
3. **Code-animation skill** (CineCode, StickStage, shorts-kit, claude-faceless): gần nhất với mình, nhưng chúng là *khung quy trình + thư viện shot*, nhân vật/prop/tương tác vẫn phải tự dựng — tức vẫn chỉnh, chỉ chỉnh có hệ thống hơn.

Cái thay được pipeline hiện tại **một phần lớn nhất** là nhóm 3, cụ thể **StickStage** (kiến trúc) + **CineCode** (render deterministic) + **shorts-kit/claude-faceless** (skill/QA/caption). Stack hợp nhất ở cuối file.

## Bảng repo đã đọc README

| Repo | Stars/license (snapshot 12/2026) | Làm gì | Windows/RTX4060 | Nhân vật nhất quán | VN/TTS/sub | Chi phí | Phán quyết |
|---|---|---|---|---|---|---|---|
| harry0703/MoneyPrinterTurbo | ~149k, MIT, release 12/2026 | topic→script→stock→TTS→sub→MP4, WebUI/API/Docker | Chạy, không cần GPU | Không (stock) | Edge TTS free có tiếng Việt, sub timestamp/Whisper | Free nếu Edge+Pexels key | **Không thay** — sai thể loại; chỉ học kiến trúc batch/API |
| tamtree-ai/stick-stage | mới 09/2026, MIT (+Remotion license riêng) | premise+lines JSON→9:16 captioned lip-sync short, Remotion, Kokoro local, no API key | Node22+pnpm, CPU TTS, render local | Có: cast/sets/props/poses đều JSON data | Kokoro không VN; có cổng OpenAI-compatible TTS + Gemini qua OpenRouter | Free local | **Gần nhất để fork kiến trúc**: data-driven cast/prop/pose, listener reaction, shot/cut tự động. Nhưng 2D stick/toon, phải thay renderer bằng three.js của mình |
| howznguyen/shorts-kit | mới 11/2026 | 10 agent skills + 20 story flows + Remotion lib (caption, camera, illustrated world) + shot library 160+ motion recipes | Bun+Remotion | Minh họa 2D, không cast 3D | TTS word-timestamp, Whisper ingest | Free (Remotion ≤3 người) | **Hỗ trợ mạnh**: skill/flow/shot-library/QA; không thay renderer 3D |
| hassancs91/claude-faceless-shorts-creator | MIT, 07/2026, 12 short mẫu | 3 track: TSX Remotion / AI video nhân vật khóa (fal) / Vox collage; ElevenLabs word-exact caption, QA phone-scale | Node+ffmpeg, API key | Track AI có locked character | ElevenLabs (trả phí, có VN) | API voice/video | **Hỗ trợ**: beats.json contract + QA frame + SFX library; track AI tốn tiền/clip |
| sarpstar/cinecode | ~3,4k, MIT, 11/2026 | Skill dựng phim bằng code: Canvas2D/three.js headless Chrome frame-by-frame→ffmpeg MP4, film mode per-shot, QA, -14 LUFS | Node22+Python+Chrome+GPU | Tự dựng trong code | Gemini TTS key hoặc system voice | Free, chỉ tốn agent | **Thay khâu render**: deterministic frame-stepping hết giật/rung do realtime; skill quy trình phim. Không có cast/prop sẵn |
| cumalibilgic/cinematic-3d-video | mới, skill | three.js scene→virtual clock seek→headless Chrome→ffmpeg; preset vertical 1080x1920; Blender headless tùy chọn | Windows rõ ràng, Node22+ffmpeg+Chrome, no npm deps | Tự dựng | Không TTS/sub | Free | **Hỗ trợ render** giống CineCode, nhẹ hơn |
| remi-kailli/blender-procedural-animation-skill | mới 12/2026 | Bộ skill Blender Python: rig, body animation golden poses, hands/contacts audit, staging, finishing; phim mẫu 15s | Blender, render GPU | Có rig nhân vật | Voice line timing | Free, render lâu | **Hỗ trợ chất lượng**: contact audit/golden pose/staging; Blender render toàn tập 150s quá chậm cho scale |
| ChrisChen667788/wind-comic | 840, MIT | 1 câu→short drama: script/cast/storyboard/voice/lipsync/mp4, provider-agnostic Veo/Sora/fal/ComfyUI | Web app, BYO LLM/API | Có character DNA/cameo lock | TTS từng nhân vật, sub CJK | API video là chính | **Không thay** ở quy mô 75+ tập free; học consistency contract |
| ArcReel/ArcReel | ~7,5k, AGPL-3.0 | Novel/script→character/scene/prop asset→storyboard→clip→Jianying draft, Docker | Docker self-host | Có reference asset | TTS provider cấu hình | API image/video | **Không thay**: AGPL + chi phí clip + draft Jianying |
| ManimCommunity/manim | ~44k, MIT | Animation toán/explainer Python | Chạy mọi OS | Không | Không | Free | Không liên quan truyện nhân vật |
| motion-canvas/motion-canvas | ~20k, MIT, release chậm từ 12/2024 | Vector animation TS + editor sync audio | Node | Không | Sync audio thủ công | Free | Chỉ học timeline/editor; Revideo fork headless hơn |
| remotion-dev/remotion | ~75k, license riêng free ≤3 người | Video-as-code React, caption/shot ecosystem lớn nhất | Node, render Chrome | Tự dựng component | Hệ sinh thái caption/Whisper | Free cho Ken (1 người) | **Nên dùng làm vỏ timeline/caption** nếu rời three.js thuần; nhưng 3D trong Remotion vẫn là three.js |

## Stack hợp nhất mạnh nhất (render-only)

Mục tiêu: Ken/Yu chỉ viết episode JSON, bấm render, ra MP4. Không chỉnh tay từng cảnh nữa — mọi thứ còn lại là thư viện + contract + QC tự động.

```
episode.json (contract: narration, beat, actor, verb, prop, before/after, emotion, camera)
   │
   ├─ TTS: VieNeu-TTS (VN, CPU, Apache) A/B giọng1 hiện tại → wav + word timestamp (WhisperX)
   ├─ Asset/prop: thư viện prop three.js sẵn + img2threejs (ảnh→prop procedural) + TripoSR (prop hero, 6GB VRAM vừa 4060)
   ├─ Animation: rig khớp hiện tại + GSAP/anime.js easing + wobble spring ζ0.9 + two-bone IK foot/hand-lock
   │             state machine rest→anticipation→action→settle→rest (v4)
   ├─ Render: CineCode/cinematic-3d-video frame-stepping headless Chrome (virtual clock seek(t))
   │          thay MediaRecorder realtime → deterministic, hết giật, render nhanh hơn realtime khi cảnh nhẹ
   ├─ Caption: word-karaoke từ WhisperX timestamp, 1 lớp chữ duy nhất, safe-zone Shorts
   ├─ Hậu kỳ: FFmpeg loudnorm -14 LUFS, foley khớp contact frame, SFX library CC0 (shorts-kit)
   └─ QC tự động: still 20 cảnh×3 thời điểm, đo rest-delta/jerk, kiểm tra crop/READY/continuity → fail thì tự sửa vòng lặp
```

Vì sao stack này hết "chỉnh hoài": lỗi v1–v4 đều do thiếu contract/thư viện/QC, không phải thiếu engine. StickStage chứng minh mô hình đúng: **cast/prop/pose/shot đều là data JSON**, thêm tập = thêm data. Mình giữ three.js (nhân vật hộp nhất quán tuyệt đối, sửa được từng frame, free) và mượn: kiến trúc data của StickStage, render deterministic của CineCode, skill/flow/QA của shorts-kit + claude-faceless, contact-audit của blender skill (áp dạng checklist, không render Blender).

Không dùng: MoneyPrinterTurbo (stock), Wind Comic/ArcReel (API clip), Manim/Motion Canvas (explainer), AI video toàn tập (trôi nhân vật + tiền).

## Đề xuất thử nghiệm với tập 076

Thử **CineCode render path** trước, vì nó thay đúng khâu đau nhất (realtime MediaRecorder) mà không đụng nội dung:

1. Lấy bundle 076 v5, render bằng virtual-clock frame-stepping headless Chrome thay queue realtime.
2. So: thời gian render, độ mượt/jerk, file size, frame nào khác bản cũ.
3. Đạt → mọi tập sau render-only bằng đường này; episode JSON + thư viện prop/action là thứ duy nhất phải viết.

Song song fork kiến trúc StickStage cho schema episode (cast/prop/pose/shot dạng data) khi làm 077+.
