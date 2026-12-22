# GitHub character animation cho Roloc — khảo sát 2026-12-13

Bối cảnh: pipeline3d nhân vật hộp tự dựng three.js, ĐÃ có pivot khớp thật trong `character.js` (hip/knee, shoulder/elbow, headG, torso; face là canvas texture theo biểu cảm + blink). Không có SkinnedMesh/xương GLB/blendshape. Tiêu chí: dùng sẵn thay tự chế, nhưng không phá nhân vật nhất quán.

## Kết luận nhanh
Không có repo nào "cắm vào là nhân vật hộp diễn hài". Repo mạnh nhất đều giả định GLB có xương/blendshape (TalkingHead, three-vrm) hoặc là engine 2D riêng (animeStudio). Đường đúng cho tập 076: **GSAP timeline/easing lái pivot khớp sẵn có + công thức timing/squash từ ai-3d-animator-skill + Rhubarb cho miệng**. IK/retarget/Mixamo để dành khi (nếu) chuyển nhân vật sang GLB có xương.

## Bảng repo (README thật, snapshot 2026-12-13)

| Repo | Stars | License | Maintained | Tích hợp pipeline3d? |
|---|---|---|---|---|
| [greensock/GSAP](https://github.com/greensock/GSAP) | 32.068 | Standard "no charge" (không phải MIT; miễn phí cả thương mại từ khi Webflow mua) | Có, v3.15 | **DÙNG NGAY** — tween/timeline/easing (back/elastic/bounce) lái rotation/scale của pivot khớp, deterministic nếu seek theo thời gian cảnh |
| [greensock/gsap-skills](https://github.com/greensock/gsap-skills) | 19.845 | MIT | Có | Skill chính thức dạy agent dùng GSAP đúng — nạp làm tham chiếu |
| [matinsizen/ai-3d-animator-skill](https://github.com/matinsizen/ai-3d-animator-skill) | 103 | MIT | Mới (11/2026, 4 commits) | **HỌC + COPY RECIPE** — skill 12 nguyên tắc, timing chart (blink 3f, anticipation 4–6f, land squash 2–3f), squash giữ thể tích `scale.xz=1/√s`, overlap offset body/head/arms, ví dụ human rig khớp hips→knees, torso→shoulders→elbows + walk/wave. Đúng cấu trúc nhân vật hộp của mình |
| [DanielSWolf/rhubarb-lip-sync](https://github.com/DanielSWolf/rhubarb-lip-sync) | ~2.869 | MIT (code + hình miệng; cue data là của mình) | Có (push 12/2026) | **DÙNG NGAY offline** — WAV narration → mouth cue A–H/X JSON, map sang face texture/miệng vẽ; chạy Linux CLI, không GPU. Lưu ý recognizer gốc tiếng Anh, dùng transcript hint; tiếng Việt cần test độ khớp |
| [met4citizen/TalkingHead](https://github.com/met4citizen/talkinghead/) | 1.746 | MIT (avatar mẫu KHÔNG free thương mại) | Có, v1.8 | KHÔNG cắm trực tiếp — bắt buộc GLB rig Mixamo + ARKit/Oculus blendshape, lip-sync không có tiếng Việt. Học pattern: mood/gesture/emoji→biểu cảm, dynamic bones |
| [pixiv/three-vrm](https://github.com/pixiv/three-vrm) | 2.348 | MIT | Rất mạnh (2.996 commits, 117 releases) | Chỉ khi đổi nhân vật sang VRM (VRoid): expression preset, blink, lookAt, spring bone tóc. Đổi hẳn diện mạo Nam/Linh — quyết định của Ken, không tự làm |
| [sketchpunklabs/ossos](https://github.com/sketchpunklabs/ossos) | 511 | MIT | Chậm (rewrite dở dang từ 2022) | Học pattern IK rig/retarget (FABRIK, CCD, limb solver); API chưa ổn định, không phụ thuộc |
| [denerFernandes/animeStudio](https://github.com/denerFernandes/animeStudio) | 18 | MIT | Rất mới, đang chạy nhanh (196 commits, 12 releases) | Engine 2D SVG riêng — không thay three.js. Học pattern director: anticipation/settle, blink/saccade giữ nhịp qua cut, personality walk, knock-down, pose=f(thời gian) deterministic |
| three.js chính chủ (AnimationMixer, CCDIKSolver, SkeletonUtils.retargetClip) | — | MIT | Có | Đã có sẵn trong three: mixer/clip/crossfade dùng được ngay cho pivot (clip tự author bằng keyframe track); CCDIK + retargetClip chỉ có nghĩa khi có SkinnedMesh/Mixamo clip |

## Đề xuất áp ngay tập 076 (2–3 cái)
1. **GSAP** làm lớp diễn: mỗi action (wave/point/flail/jump/shock/laugh) = 1 timeline seek được theo thời gian cảnh (deterministic, render realtime hay offline đều khớp), easing back/elastic cho hài, squash-stretch giữ thể tích trên body group, overlap đầu/tay trễ 2–4 frame.
2. **ai-3d-animator-skill** làm chuẩn timing: anticipation→action→settle, timing chart theo frame, anti-pattern audit trước khi render. Copy recipe (MIT), không phụ thuộc runtime.
3. **Rhubarb** cho miệng: chạy offline trên WAV từng cảnh → cue A–H/X → đổi miệng trong face texture theo cue (thay miệng tĩnh theo biểu cảm). Test tiếng Việt trên 1 cảnh trước; nếu lệch, fallback mouth-open theo biên độ audio + karaoke word timing sẵn có.

## Để sau / không làm
- Mixamo retarget + CCDIK + TalkingHead/three-vrm: chỉ khi Ken chốt đổi nhân vật sang GLB/VRM có xương — lúc đó ossos/TalkingHead là đường vào, nhưng mất diện mạo hộp Roblox hiện tại.
- animeStudio: không đổi engine 2D; chỉ mượn ý tưởng director/life layer (blink giữ nhịp qua cut, saccade, nod theo từ nhấn).
