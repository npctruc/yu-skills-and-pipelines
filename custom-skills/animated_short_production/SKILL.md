# Animated Short Production

## Plan the picture from the narration

- Research the trend before starting a new series or changing direction, covering genre and audience, character design, animation and staging, titles and thumbnails, and the hours that audience actually watches. Script research alone misses the visual half of why reference channels work, and mixing genres without that evidence produces a channel with no clear promise.

- Break the script into scenes before rendering, and list every verb and change the narration states in each scene. Each one needs a visible prop, event or state change on screen, not only a character and a background.

- Give every named object in the narration a concrete prop in the scene, and show its before and after states when the narration says it changed, moved, opened, broke or was covered. A held frame of a face while the narration describes a change is a defect.

- Keep characters simple and instantly recognisable, with a fixed look, name and role across a series. Spend detail on the action and the props rather than on extra accessories that distract from the event.

- Match emotion in face and body together. A happy, scared or angry line needs the matching expression, posture and movement, not a neutral body under an expressive face.

- Search for an existing maintained repo, animation library or render tool that fits before building a pipeline piece from scratch, and record what you considered and why you used or rejected it. Build only the missing piece when nothing suitable exists.

## Stage a living world, not stiff figures

- Research how the reference style stages a scene before rendering a new standard, studying reference episodes frame by frame for character design, setting depth, action beats and how narration maps to picture. Apply that staging logic to the episode instead of copying its assets or surface look.

- Build each setting with foreground, midground and background layers, lived-in detail and background people doing their own small actions. A flat backdrop with two stiff figures and empty space reads as unfinished, however clean the render is.

- Keep foreground people and props from covering the main action, and attach carried props to the holder so they move with the hand through the scene. A prop that floats, lags behind its holder or stays behind after a handoff fails review.

- Give characters an eyeline toward the person or object they react to, and let reactions land slightly after the cause instead of every character moving at once. The muted picture alone should show who wants what, who acts on whom and what changed.

## Animate the action, then stop

- Animate each action as rest, action, then stop. Characters stand still between actions instead of shaking, bobbing or gesturing continuously, which reads as broken rather than alive.

- Make hands actually reach and contact the prop they use, and keep the prop present and consistent across the cuts of one scene. An action aimed at empty space, or a prop that vanishes between shots, fails review.

- Sync the visible event to the spoken line that names it, and show the whole event rather than only its start. When a board, sign or counter carries a value the narration names, show that exact value large and readable at the moment the line is spoken, not an earlier label or a later flip.

- Hold a stable viewpoint within a scene and cut only when the story needs a new angle. Many quick angle changes plus a push-in on each one reads as jitter, so prefer one or two angles per scene and let the action move inside the frame.

- Keep debug overlays, timelines and tool interfaces out of the frame, and keep the character fully in frame when inserting close shots. Check framing on extracted frames, not only in the editor preview.

- Keep on-screen text light. Subtitles carry the dialogue, and extra labels appear only when they add information the picture and narration do not.

## Review your own render before reporting

- Watch the finished render yourself before telling the user it is done, extracting frames at each scene change and at each narrated event with `muse.exec` and opening them with `muse.read`. Extract close frames of every face at its emotional peak too, since a face that reads fine at full frame can look wrong up close.

- Listen to the whole soundtrack once without watching. For Roloc and the audio-story channel the soundtrack is voice only, locked by the user on 2026-12-16: no wind, no sound effects, no ambience, no drone, no music, and outside reviewers' audio suggestions are ignored. A short noise or rustle looped under the narration is easy to miss in a quick preview and impossible for a viewer to unhear, so fail any repeating artifact or any non-voice layer at all.

- Transcribe every generated voice sample and every new narration voice with speech recognition and compare the transcript with the script before sending it to the user or building on it. A file that exists with the right length and audible sound can still be pure rustling with no words in it, and only the transcript proves the voice is intelligible in the target language.

- Pilot a replacement voice on one real chapter or episode and measure the true end to end time before switching production to it. A short sample proves tone, not throughput, failure rate or how the voice holds up over a full script.

- Write down every defect you find, scene by scene, against the narration verb list from planning. Check for missing props, wrong displayed values, missing state changes, continuous shaking, jittery angle changes, emotion mismatch, broken contact, floating props, foreground occlusion, cropped characters, debug UI, repeated identical frames and staging that never varies. Watch once with the sound off and fail any scene whose action you cannot follow muted.

- Fix the defects and render again, then review the new version the same way. Repeat the loop until a full pass finds no defect, and only then report the episode as ready for the user to judge.

- Prove a new visual standard on one complete test episode and get the user's verdict before producing a batch at that standard, since a defect in the template multiplies across every episode rendered from it. When the user says a test is not good enough, loop on that episode instead of starting more episodes.

- Sample finished episodes from a batch at random and review them the same way before claiming the batch is good. One clean episode does not clear the rest.

- Get the critique from outside your own pass. Send the defect list, the planned fixes and text descriptions of the frames to the reviewer or reviewers the user set up, rotating the viewpoint each round when the loop runs long, and work through what they raise before the next render.

- Report quality separately from quantity. State what you watched and listened to, what you fixed and what still looks or sounds weak, and never present render success or episode counts as evidence the videos are good. Do not assign your own work a numeric score at all, since the number replaces the defect list in the reader's mind.

## Run the batch

- Split independent work into parallel streams, such as scripting, asset preparation, rendering, review of finished episodes and trend, voice or tool research. Exploration sits beside production, never instead of it, and one stream stays single only where a step genuinely needs the previous result.

- Stop superseded renders and batches as soon as the user changes direction, caps the batch or asks for a single test episode. The latest instruction is the work, not the batch already running.

- Keep each episode's script, and keep the final video until its platform copy is verified or the user has collected it. Clear raw intermediates per batch when the user wants storage saved, and never overwrite a final the user has not yet collected.

- Publish or upload only within the scope the user approved, and verify each published episode on the platform itself, including its audience settings, before reporting it live.

- Verify the destination identity before the first upload of a batch when several channels or accounts share one browser login, reading the channel name and handle or ID shown in the studio header or address rather than trusting the avatar or the last used channel. A studio session silently defaults to whichever channel was used last, so a whole batch can be scheduled on a sibling channel while every upload reports success.

- Upload and schedule one pilot episode first, using the same first episode that proves the delivery path below, then confirm it appears in the intended channel content list before sending the rest of the batch. Re-verify the destination after any channel switch, browser restart, interruption or new browser task, since each of those can reset the session to a different channel.

- Set the posting schedule from the researched audience hours for that content type, and say which evidence the chosen slots rest on.

- Prove the whole delivery path with the first finished episode before rendering the rest of a batch, from file transfer through upload, metadata and visibility check to deleting the transferred copy. A batch of finished renders stranded on the wrong machine, or behind an upload step nobody tested, is not progress the user can use.

- Run delivery as a rolling pipeline once the path is proven. Upload, verify and clear episode N while episode N+1 renders, and delete each transferred copy immediately after the platform copy verifies and the file size or checksum matches, keeping the script, metadata and thumbnail record. Waiting until the whole batch is rendered to start uploading wastes the render time and piles up storage on both machines.

- Test any delivery step that depends on the user's machine, browser session or a native file picker early, before the batch depends on it. Report a delivery blocker as soon as it is known, not after the batch finishes rendering behind it, and use only a fallback route the user has approved.

- Prefer a voice and render pipeline that runs on a server you control when the user authorises continuous production, so chapters keep being made, uploaded and scheduled while their machine is off. Gate only the series that truly need their hardware on that hardware, and never let one local voice stall the server side series beside it.

- Verify a production pack at its destination by checksum before running it there, and make the run prove success by chapter count, duration and transcript checks. A script that prints success while producing zero chapters, or an old faulty pack still sitting in the transfer folder, turns a green log into lost days.

- Audit every scheduled episode on the platform before it goes public, checking the title carries no temporary label, the description dates and next chapter lines are current, required declarations are set, and playlist and thumbnail are in place. Metadata written at upload time goes stale while the episode waits in the schedule. Close the audit by counting the scheduled episodes on the intended channel and confirming sibling channels hold none of this series, and report both counts, because a correct total on the wrong channel is a failed batch that costs a full re-upload to move.

## Roloc Standard v1 (frozen after episode 101 v100, user approved 2026-12-16)

Full standard: `~/workspace/youtube-roblox/Production_Queue/roloc-standard-v1.md`. Read it before producing any Roloc episode from 102 on. The load-bearing rules:

- Script first: hidden philosophy (specific life truth) → strange measuring-rule → rising irreversible cost → choice where both sides hurt → twist that redefines the rule → small lingering action, no preaching → viewer self-reflection question. Score at least 7/10 before rendering; never state the lesson in dialogue.
- Every narration verb happens literally on screen with a prop state change, synced to the spoken keyword. A board or counter shows the exact named value, large, at the moment the line is spoken. Twenty scenes, 3–5 beats each, insert+action+result at least 65%, no face close-up opening a beat, no 3 seconds without a picture change.
- Parametric per-kind faces (512px, crossfade by authored expression timeline, readable at phone size), emotion congruent in face and whole body, rest → anticipation → one action → settle → stop. Rest is blink, emotion-scaled breathing and weight shifting between planted feet, never continuous bobbing or shaking. Mouth pulses per subtitle word and closes at cue end.
- Characters face each other at 3/4 with z-depth, never lined up facing camera. Eyeline to partner or prop with head/body yaw split and reaction delay; background crowd glances at the main action. Hands grip real anchor points (tray, basket, wallet, carry, box), props follow the hand and settle with weight; feet plant without sliding and the body turns smoothly through the shortest angle.
- Living three-layer sets: foreground passers-by at frame edges, midground action, background crowd with its own staggered life. Continuity across cuts: fixed texture seeds, prop states persist, market gate and LED board are diegetic world objects, never floating UI.
- At most 2 shots per scene, gentle 0.10 dolly, cut on action for a story reason. Six angles per scene reads as jitter and was rejected by the user directly.
- Score pill HUD always on screen when the episode has a measuring rule: total counts, +N pops and floats at the scoring moment. Karaoke subtitles at most 2 balanced lines, current word highlighted, all inside the Shorts safe area (right edge at most 624/720, subtitle bottom at most 1075/1280).
- Audio format for the locked voice-only track above: loudnorm I=-14, AAC 160k mono 48kHz.
- Render fast WebCodecs on the user's RTX machine for exact 30fps 1080×1920 (realtime capture drops to about 28.5fps and is only a fallback). Everything on the user's laptop lives in `D:\Projects`, never drive C.
- Files move through the synced transfer folder the user chose on 2026-12-17, never a rebuilt tunnel or a Chrome download, and verified intermediates are deleted on both sides. The user uploads the heavy Roloc files himself for speed, and the agent handles title, description, disclosure, playlist, pinned comment and scheduling without self publishing.
- QC before reporting: 20 scenes × 3 timestamps, 0 page errors, face close-up sheet, representative rasters viewed directly, muted pass understandable. At least two outside AIs critique each loop round, text only through the user's Chrome, no images to ChatGPT.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [GitHub](https://github.com/) for existing animation, film and short video pipelines to fork and adapt. Carry the exact capability you need into the search, and verify the licence, recent activity and whether it renders end to end before adopting it.

- [YouTube Studio](https://studio.youtube.com/) for uploading and checking published episodes. Carry the approved files and metadata into `browser.browse`, and verify each episode's visibility and audience setting there after upload.

## Alternatives for better results

- Plot the waveform or spectrogram of the soundtrack with `muse.exec` when a repeating noise is suspected but hard to place by ear. A periodic pattern at a fixed interval confirms a looped sample and shows where it starts.
