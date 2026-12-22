# GitHub research — nâng tầm pipeline 3D Roloc từ tập 76+

Ngày kiểm tra: 2026-12-13. Stars là snapshot lúc đọc README/trang repo, sẽ trôi theo thời gian. Không tải/chạy code lạ trong đợt nghiên cứu này.

## Kết luận ngắn

**Không đổi engine, không chuyển sang AI video toàn tập.** Đường nâng cấp đúng cho Roloc:

1. Giữ **three.js deterministic** làm renderer chính (nhân vật nhất quán tuyệt đối, render nhanh trên RTX 4060, sửa được từng frame).
2. Nâng chất lượng bằng **thư viện prop/bối cảnh có chi tiết + lớp event trước/sau** (đã bắt đầu), **camera director** (shot theo sự kiện, không quay mặt lặp), **postprocessing** (bloom/vignette/DOF nhẹ), ánh sáng/bóng tốt hơn.
3. Đổi khâu xuất hình từ realtime MediaRecorder sang **offline frame-stepping** (render từng frame theo thời gian ảo → FFmpeg): hết giật frame, bitrate kiểm soát, render nhanh/chậm tùy máy mà video vẫn đúng 30fps.
4. AI dùng ở khâu **tạo asset** (prop từ ảnh bằng TripoSR, hoặc procedural code bằng img2threejs) và **insert/B-roll ngắn** (Wan qua ComfyUI/WanGP), không giao cả tập cho AI video vì nhân vật sẽ trôi mặt/tóc/áo giữa các cảnh và chi phí GPU theo cảnh rất cao.
5. Blender dùng làm **xưởng asset + render hero shot bằng EEVEE** nếu cần, không render cả tập bằng Cycles (quá chậm cho nhịp sản xuất hàng loạt).
6. Audio: thử **VieNeu-TTS** (tiếng Việt, Apache-2.0, chạy CPU) A/B với giọng hiện tại; **WhisperX** lấy word timestamp cho karaoke chính xác; **Rhubarb** cho mouth shape theo phoneme.

## Repo đã đọc README thật

### 1. three.js — mrdoob/three.js
- https://github.com/mrdoob/three.js — ~120.659 stars, MIT.
- Đã là nền hiện tại. Việc cần làm không phải thay nó mà dùng sâu hơn: `AnimationMixer`/morph target cho biểu cảm, instancing cho đám đông/cây/nhà, shadow map tốt hơn, `ACESFilmicToneMapping` (đã có), KTX2 texture, GLTFLoader cho asset ngoài.
- GPU: RTX 4060 thừa sức cho scene blocky 1080×1920; nút thắt hiện tại là MediaRecorder realtime, không phải GPU.

### 2. img2threejs — img2threejs/img2threejs
- https://github.com/img2threejs/img2threejs — 23.160 stars, Apache-2.0, repo trẻ (tạo 2026-07) nhưng hoạt động mạnh, có SKILL.md cho agent.
- Ảnh tham chiếu → factory `THREE.Group` procedural bằng TypeScript, có pivot/socket/collider, sẵn sàng animate; pipeline có quality gate, detail inventory. Plugin character: rigging/animation từ GLB.
- **Cảnh báo:** đường "textured GLB" mặc định mới cần tài khoản Tripo MCP trả phí theo lần gen — tránh; chỉ dùng profile procedural code-only (miễn phí). Cần Node ≥18, Python ≥3.10.
- Ứng dụng Roloc: sinh prop chi tiết (sạp chợ, xe buýt, tháp chuông, bàn ăn…) từ ảnh tham chiếu tự vẽ/tự render, xuất code đưa thẳng vào thư viện prop. Đây là ứng viên mạnh nhất cho bài toán "thiếu chi tiết".
- GPU: gần như 0 (code procedural), tốn token agent khi gen.

### 3. Roamwright — enestaylan/roamwright
- https://github.com/enestaylan/roamwright — **1 star**, MIT, tạo 2026-11-25, nhưng 866 commits/262 releases, README rất đầy đủ.
- Procedural worldbuilding three.js: terrain, sông, thị trấn, chợ, đám đông instanced, gait procedural, weather/day-night, camera track/scene shots, room kit, props-and-plants.
- **Không phụ thuộc trực tiếp** (repo quá trẻ/ít người dùng, API có thể đổi), nhưng là mỏ pattern để học/fork từng module: crowd instancing, market props, room kit, scene-shots/camera-track, device-quality preset.
- GPU: WebGL2, có preset nhẹ cho điện thoại → 4060 thoải mái.

### 4. thaikit — keysforthewin/thaikit (qua search, chưa mở sâu)
- MIT, thư viện ~180 prop three.js procedural kiểu phố Thái/đô thị, factory module, kèm skill sinh prop. Cảnh báo trademark: một số prop vẽ thương hiệu thật — không dùng các prop đó.
- Ứng dụng: tham khảo cấu trúc prop factory + chọn lọc prop phố/chợ không thương hiệu, đổi palette cho thị trấn Mười Ba.

### 5. camera-controls — yomotsu/camera-controls
- ~2.454 stars, MIT, cập nhật 2026-10. OrbitControls nâng cấp: smooth transition, `setLookAt`, `fitToBox`.
- Ứng dụng: camera director chuyển shot mượt có easing thay vì cắt cứng mọi lúc; fit khung vào prop/sự kiện tự động. Nhẹ, dễ tích hợp, không cần React.

### 6. postprocessing — pmndrs/postprocessing
- https://github.com/pmndrs/postprocessing — 3.062 stars, Zlib, cập nhật 2026-11/12, ~8,2M lượt tải npm/tháng.
- Bloom, DOF, vignette, noise, SMAA, chromatic aberration cho WebGLRenderer (không hỗ trợ WebGPURenderer — pipeline hiện tại WebGL nên ổn).
- Ứng dụng: "film look" rẻ: bloom nhẹ cho đèn/biển hiệu, vignette, DOF rất nhẹ ở closeup. Cẩn thận subtitle vẽ trong canvas sẽ bị effect theo — nên tách subtitle thành lớp overlay sau postprocessing hoặc burn bằng FFmpeg/ASS.
- GPU: thêm vài ms/frame ở 1080×1920 trên 4060, chấp nhận được; offline render thì không còn là vấn đề.

### 7. glTF-Transform — donmccurdy/glTF-Transform
- ~2.136 stars, MIT, push gần nhất 2026-12-10.
- CLI/SDK tối ưu GLB: prune, dedup, meshopt/Draco, texture WebP/KTX2, resize.
- Ứng dụng: chuẩn hoá mọi asset ngoài (TripoSR/Blender/img2threejs GLB) trước khi vào bundle: `gltf-transform optimize in.glb out.glb --compress meshopt --texture-compress webp`. Chạy Node trên VM Linux được.

### 8. Theatre.js — theatre-js/theatre
- 13.307 stars, core Apache-2.0, studio AGPL-3.0. **Nhưng public repo gần như đứng từ 2024** (1.0 chuyển repo private, chưa ra).
- Timeline editor đẹp cho camera/keyframe, nhưng rủi ro maintained → **không chọn làm nền**. Tự viết camera director theo shot list JSON đơn giản hơn và kiểm soát được.

### 9. BlenderProc — DLR-RM/BlenderProc
- https://github.com/DLR-RM/BlenderProc — 3.853 stars, GPL-3.0. Procedural Blender pipeline: load obj/ply/blend/fbx, sample pose/camera/light, render RGB/depth/segmentation, physics.
- Sinh ra cho synthetic data, không phải phim hoạt hình; release chậm (v2.7.2 từ 2024-10 theo nguồn phụ).
- Ứng dụng: chỉ mượn ý tưởng cấu trúc script `bpy` batch; nếu dùng Blender thì viết script riêng headless `blender -b -P scene.py`, render EEVEE. GPL-3.0 chỉ ảnh hưởng khi phân phối phần mềm, không ảnh hưởng video xuất ra.
- GPU: EEVEE trên 4060 nhanh; Cycles 1080×1920 cho 150s×30fps=4.500 frame là không khả thi theo nhịp hàng loạt.

### 10. blender-procedural-animation-skill — remi-kailli (qua search)
- Agent skill dựng phim ngắn 3D trong Blender bằng Python, không GUI, có quality pipeline (golden poses, 12 principles, contacts), render Cycles. License NOASSERTION (chưa rõ) → chỉ đọc học phương pháp, không copy code/skill nguyên văn.
- Bài học đáng giá: vòng lặp render → agent tự nhìn frame → sửa, golden pose, kiểm tra contact tay/vật. Áp dụng được cho three.js QC.

### 11. Remotion — remotion-dev/remotion
- https://github.com/remotion-dev/remotion — 79.214 stars, **license riêng (không phải open source)**: miễn phí cá nhân/non-profit/công ty ≤3 người; từ 4 người phải mua Company License.
- Video = React component, render frame-by-frame bằng headless Chrome + FFmpeg, có captions, transitions, `@remotion/three`, agent skills chính thức.
- Ứng dụng: ứng viên cho lớp **composition/subtitle/overlay + offline render deterministic**. Nhưng kéo theo React + license đặc biệt; phương án tự làm frame-stepping trong player hiện tại (set thời gian ảo, chụp canvas, pipe FFmpeg) đạt 80% lợi ích mà không đổi stack. Chỉ cân nhắc Remotion nếu muốn subtitle/overlay phức tạp kiểu motion graphics.

### 12. TripoSR — VAST-AI-Research/TripoSR
- https://github.com/VAST-AI-Research/TripoSR — 7.654 stars, MIT cả code + weights.
- Ảnh đơn → mesh 3D, mặc định ~**6GB VRAM** → vừa RTX 4060 8GB. `--bake-texture` xuất GLB có texture; mặc định vertex colors.
- Ứng dụng: sinh prop hero từ ảnh tham chiếu (tự tạo bằng Gemini/ảnh render three.js), rồi glTF-Transform tối ưu, đưa vào scene. Mesh AI thường lồi lõm sau lưng, topology xấu → chỉ dùng prop tĩnh, kiểm tra bằng mắt, không dùng cho nhân vật chính.
- Chi phí: inference rất nhanh (README: <0,5s trên A100; trên 4060 vẫn tính bằng giây), tốn công cài PyTorch/CUDA khớp version.

### 13. TRELLIS / TRELLIS.2 — microsoft
- MIT (một số submodule license riêng). TRELLIS gốc cần ≥16GB VRAM, TRELLIS.2 cần ≥24GB → **không chạy local trên 4060 8GB**. Chỉ dùng qua hosted demo nếu thật cần, và phải tính chuyện upload asset — không khuyến nghị cho pipeline thường xuyên.

### 14. Hunyuan3D-2/2.1 — Tencent
- Community License (không phải OSI), loại trừ EU/UK/Hàn Quốc, ngưỡng 1M MAU. Shape 2.0 ~6GB, shape+texture ~16GB; 2.1 full ~29GB. Bản WinPortable/mmgp ép xuống được nhưng RAM hệ thống ≥24GB.
- **Không ưu tiên**: license ràng buộc + VRAM cao, trong khi TripoSR MIT + 6GB đã đủ cho prop.

### 15. ComfyUI — Comfy-Org/ComfyUI
- https://github.com/Comfy-Org/ComfyUI — ~151.064 stars, GPL-3.0, Windows portable chính thức, maintained rất mạnh.
- Nền chạy Wan/LTX/Hunyuan3D/TripoSR node, workflow JSON tái lập được, API queue cho batch.
- Ứng dụng: trạm AI local trên máy Ken (D:\), gọi bằng API từ pipeline khi cần insert/asset. GPL không ảnh hưởng output video.

### 16. Wan2.1 / WanGP — Wan-Video + deepbeepmeep/WanGP
- Wan2.1 Apache-2.0, ~17,6k stars. T2V-1.3B cần 8,19GB VRAM (sát trần 4060 8GB, 480p, ~4 phút/clip 5s trên RTX 4090 theo README → trên 4060 laptop sẽ lâu hơn đáng kể). 14B cần nhiều hơn, phải quantize/offload.
- WanGP (license NOASSERTION — đọc kỹ trước khi dùng thương mại) tối ưu VRAM mạnh: chạy Wan/LTX/Hunyuan từ ~4–6GB VRAM, có bản Windows.
- Ứng dụng đúng chỗ: **insert 3–5s** (cảnh chuyển, mưa, phố, hiệu ứng luật) hoặc animate ảnh still của chính scene three.js (image-to-video giữ bố cục tốt hơn text-to-video). **Không** dùng cho cảnh có mặt Nam/Linh nói chuyện: trôi nhân vật, miệng không khớp, chi phí theo cảnh nhân 20 cảnh/tập là không bền.
- Ước tính chi phí: 1 insert 5s ≈ vài phút GPU; 20 cảnh AI/tập ≈ hàng giờ/tập + tỷ lệ hỏng phải gen lại. Chỉ 1–3 insert/tập là hợp lý.

### 17. WhisperX — m-bain/whisperX
- https://github.com/m-bain/whisperX — 26.743 stars, BSD-2-Clause, commit tới 2026-11.
- Word-level timestamp bằng wav2vec2 alignment. Chạy VM CPU với model small/medium cho audio 150s là khả thi; GPU càng nhanh.
- Ứng dụng: karaoke subtitle khớp từng chữ thật thay vì chia đều theo độ dài chữ; đồng bộ mouth/lip và shot cut theo từ khóa.

### 18. Rhubarb Lip Sync — DanielSWolf/rhubarb-lip-sync
- ~2.869 stars, license custom (NOASSERTION trên GitHub — đọc LICENSE.md trước khi dùng thương mại; nhiều nguồn ghi permissive/MIT-like nhưng phải tự xác minh).
- Audio → mouth cues A–H/X (JSON/TSV), Windows/macOS/Linux, nhẹ, không GPU.
- Ứng dụng: miệng Nam/Linh đổi shape theo phoneme thay vì biểu cảm tĩnh. Nhận diện phoneme thiên tiếng Anh → tiếng Việt sẽ sai một phần, vẫn tốt hơn miệng đứng yên; test trên 1 cảnh trước.

### 19. VieNeu-TTS — pnnbao97/VieNeu-TTS
- Apache-2.0 cả code lẫn weights v3 Turbo (theo model card/nguồn kiểm chứng license), tiếng Việt là chính, 48kHz, preset nhiều vùng miền, chạy CPU ONNX không cần torch, GPU chỉ ~0,6GB VRAM.
- Tránh F5-TTS tiếng Việt và viXTTS/XTTS: weights CC-BY-NC/CPML non-commercial → không hợp kênh bật kiếm tiền.
- Ứng dụng: A/B giọng kể chuyện tự nhiên hơn + emotion cue; nếu thắng giọng hiện tại thì chuyển, giữ cùng tốc độ/độ dài mục tiêu.

## Kiến trúc nâng cấp đề xuất (từ tập 76)

```
Kịch bản JSON (scene: narration, location, cast, event{kind,before,after,effect}, shots[])
  → Asset library (procedural factories + GLB đã optimize, có manifest + thumbnail)
  → three.js player v2
      - camera director: shot theo event (wide → close_prop → reaction → insert)
      - character rig nhẹ: pivot đầu/tay/thân, mouth shapes, blink, idle sway
      - crowd instancing, prop chi tiết, biển/counter động
      - postprocessing: bloom/vignette/SMAA (subtitle tách lớp)
      - offline frame-stepping: t ảo → render → pipe FFmpeg (libx264/NVENC)
  → Audio: VieNeu-TTS (nếu A/B thắng) + mix loudnorm như cũ
  → Subtitle: WhisperX word timing → ASS/karaoke burn ở FFmpeg hoặc overlay canvas
  → QC tự động: contact sheet 20 cảnh + kiểm tra prop xuất hiện/đổi trạng thái + ffprobe
  → (Tùy chọn) ComfyUI/Wan insert 1–3 cảnh không mặt nhân vật
  → (Tùy chọn) TripoSR/img2threejs sinh prop mới khi thư viện thiếu, duyệt bằng mắt rồi mới vào library
```

Nguyên tắc giữ nguyên: nhân vật/bối cảnh chính deterministic; AI chỉ tạo asset/insert có kiểm duyệt; mọi cảnh narration nói "A thay đổi" phải có shot thấy A trước → sau.

## Thứ tự thử nghiệm 1 tập mẫu (tập 76)

1. **Baseline + event audit:** lấy kịch bản 76, gắn event/prop cho đủ cảnh, liệt kê prop thiếu. Tiêu chí: 20/20 cảnh có vật/sự kiện nhìn thấy được.
2. **Prop library v1:** dựng 10–15 prop chi tiết nhất (theo tần suất xuất hiện) bằng procedural code, học pattern img2threejs/thaikit; 1–2 prop thử bằng TripoSR để so chất lượng/công sức. Render thumbnail từng prop để duyệt.
3. **Camera director + character life:** shot pattern theo event, blink/idle/mouth cơ bản, crowd instancing ở cảnh phố/chợ.
4. **Postprocessing + ánh sáng:** bloom/vignette/SMAA, so sánh frame trước/sau; subtitle tách lớp.
5. **Offline render:** frame-stepping + FFmpeg pipe, đo thời gian render 150s trên 4060, kiểm tra không giật/không lệch audio.
6. **Audio A/B:** VieNeu-TTS 1 cảnh vs giọng hiện tại; WhisperX word timing cho karaoke; Rhubarb mouth cue 1 cảnh.
7. **(Sau cùng, tùy chọn) Wan insert:** 1 cảnh chuyển 3–5s image-to-video từ still của scene, đo thời gian gen + độ trôi hình. Chỉ giữ nếu thắng rõ rệt.
8. **QC + chốt chuẩn:** contact sheet, xem như người lạ, ghi chuẩn tối thiểu cho tập 77+ (prop/cảnh, shot/cảnh, thời gian render/tập).

Không làm trong đợt thử: đổi engine, render Cycles cả tập, AI video toàn tập, phụ thuộc repo 1-star, dùng model weights non-commercial.
