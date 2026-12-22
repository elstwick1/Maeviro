# MAEVIRO EP01 — ANIMATIC TIMELINE & SHOT MAPPING

**Asset:** MAEVIRO_EP01_ANIMATIC
**Version:** v001
**Output:** `08_ANIMATIC/MAEVIRO_EP01_ANIMATIC_v001.mp4` (copy: `09_FINAL_EXPORTS/`)
**Runtime (verified by ffprobe):** 540.000 s = **9:00**
**Video:** H.264 1920×1080, 24 fps, 12 960 frames
**Audio:** AAC stereo, synthetic temporary bed (no licensed material)
**Timing authority:** doc 50 §4 (unchanged)

---

## 1. Storyboard → timeline mapping

| # | Panel | Art asset used | Start | End | Dur | Frames @24 | Motion |
|---|---|---|---:|---:|---:|---:|---|
| 1 | P01 A day begins | `07_CORRECTIONS/MAEVIRO_EP01_SB_P01_v002.png` | 0:00 | 0:35 | 0:35 | 840 | slow push-in, fade-in 0.9 s |
| 2 | P02 Lace up | `…P02_v002.png` | 0:35 | 1:05 | 0:30 | 720 | slow push-in |
| 3 | P03 The miles | `…P03_v002.png` | 1:05 | 1:55 | 0:50 | 1200 | lateral pan → right (screen direction) |
| 4 | P04 The craft | `…P04_v002.png` | 1:55 | 3:15 | 1:20 | 1920 | slow pull-out |
| 5 | P05 A small break | `…P05_v002.png` | 3:15 | 4:00 | 0:45 | 1080 | slow push-in |
| 6 | P06 The bug | `…P06_v002.png` | 4:00 | 5:05 | 1:05 | 1560 | slow push-in |
| 7 | P07 The day catches up | `…P07_v002.png` | 5:05 | 6:10 | 1:05 | 1560 | slow pull-out |
| 8 | P08 Choose the next step | `…P08_v002.png` | 6:10 | 7:10 | 1:00 | 1440 | slow push-in |
| 9 | P09 Prepare for tomorrow | `…P09_v002.png` | 7:10 | 8:05 | 0:55 | 1320 | lateral pan ← left (insert sweep) |
| 10 | P10 One more step | `…P10_v002.png` | 8:05 | 9:00 | 0:55 | 1320 | slow pull-out, fade-out 1.8 s |

**Total 540 s = 9:00 ✓**

---

## 2. Audio cue list (temporary, synthetic — generated with ffmpeg lavfi)

| Cue | Time | Content | Purpose |
|---|---:|---|---|
| A1 | 0:00–9:00 | low brown-noise room tone (low-pass) | constant room ambience |
| A2 | 0:00.6–0:00.75 | short 880 Hz sine blip | subtle alarm cue at open |
| A3 | 8:10–9:00 | 3-voice sine pad (A3/C4/E4), fading in over 8 s, out at 8:55 | gentle resolving tone |
| A4 | 0:00–0:00.8 & 8:57.2–9:00 | fades (audio) | match video fade in/out |

All cues are **placeholders**. No dialogue, no VO, no licensed music. The optional P10 line exists as on-screen text only (no voice recording).

---

## 3. Known missing assets (animatic stage)

- Recorded dialogue/VO — not created.
- Designed music cue — not created (pad is a placeholder tone).
- Sound effects (footsteps, clipper, shop ambience) — described in doc 50, not recorded.
- Per-shot sub-cuts inside a panel (doc 50 panels can later split into multiple animation shots) — not illustrated as separate frames.
- Title card / credits treatment — deferred (doc 50 §2 P10: "remains to be designed").

---

## 4. Export specification (as produced)

- Container: MP4
- Video: libx264, 1920×1080, 24 fps, yuv420p, CRF 20
- Audio: AAC 128 kbps, 44.1 kHz
- Runtime: 540 s
- File size: ~26.4 MB

---

## 5. Animatic review notes

- Pacing follows doc 50 timings exactly; no invented timings.
- Screen direction preserved: P03 runner travels frame-right; P09 insert sweep direction is a designed left pan.
- Cuts are simple hard cuts between panels (matches storyboard blocks). Fade in at P01, fade out at P10.
- Motion is limited to subtle zoom/pan to communicate shot duration without adding effects.
- Character consistency: same vector model across all panels (same head construction, hair mass, costume system).
- Continuity: costume changes follow the day timeline (running → work → work_open → everyday → rest/home).
- The animatic is a **review preview**, not a finished pilot; format (16:9/24fps) is a documented working assumption (doc 52 lists format as OPEN).

---

## 6. Playback verification

- ffprobe: duration 540.000 s, 1920×1080, 24 fps, 12 960 video frames, AAC audio present.
- Frames extracted at 11 timestamps across the runtime and inspected: P01, P02, P03, P04, P05, P06, P07, P08, P09, P10 all appear in correct order and within their time windows.
- No black/blank segments except intended fade at start and end.
