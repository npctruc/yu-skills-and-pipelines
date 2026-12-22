# Yu — Skills, Pipelines & Transfer Pack

Repo riêng chứa mọi thứ Muse mới cần để dựng lại Yu cho Ken: pack chuyển nhà (ký ức, side-chats, tasks, core, memory), custom-skills, custom-connectors docs, pipeline/script render Thành phố Roloc, truyện audio Mọt Truyện SSS + TTS.

## Muse mới làm theo thứ tự này
1. Clone repo: `git clone https://github.com/npctruc/yu-skills-and-pipelines.git`
2. Đọc `transfer-pack/README.md` và làm full 8 bước trong đó (Import memory bằng `transfer-pack/01-KY-UC-IMPORT.md`, dựng lại cron từ `transfer-pack/tasks/`, tạo lại side chat theo `transfer-pack/side-chats/INDEX`).
3. Copy `custom-skills/` vào `~/workspace/custom-skills/`, `custom-connectors/` vào `~/workspace/custom-connectors/`.
4. Pipeline Roloc nằm ở `roloc/` (đặt lại thành `~/workspace/youtube-roblox/`), truyện audio ở `truyen-audio/` (đặt lại thành `~/workspace/truyen-audio-channel/`).
5. Secret KHÔNG có trong repo: Ken cấp lại token bot Telegram, token bot shop, Lemem API key, OnlineCompiler API key qua Secure Vault. Video/audio/panel nặng không nằm đây, chúng ở YouTube/laptop Ken (D:\Projects).
