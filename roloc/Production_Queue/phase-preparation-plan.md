# Phase chuẩn bị Roloc (Ken chốt 2026-12-13)
Mục tiêu: đóng băng pipeline, sau đó kịch bản JSON là đầu vào duy nhất, 1 lệnh render ra MP4.
Stack: TypeScript/Zod schema + three.js + rig khớp/action gọi bằng tên + GSAP/anime/spring + IK + prop registry GLB (img2threejs/TripoSR) + shot preset + TTS Việt 1 giọng + WhisperX karaoke ASS + Playwright/CineCode frame-stepping render + FFmpeg hậu kỳ/QC + Remotion overlay khi cần.
Phase: 0 khóa output, 1 nhân vật/animation, 2 prop registry >=50, 3 camera preset, 4 TTS/karaoke, 5 hậu kỳ/QC, 6 đóng băng template.
Xong khi: 5 kịch bản render liên tiếp chỉ sửa kịch bản, QC tự động, seed ổn định.
