# MAEVIRO — FINAL PRODUCTION REPORT

**Production pass:** Visual Production v0.1 (model sheet → storyboard → Visual QA → animatic)
**Date:** 2026-12-22
**Status:** PRODUCTION PACKAGE COMPLETE FOR OWNER REVIEW — NOT CANON LOCKED
**Pilot:** MAEVIRO: ONE MORE STEP · Episode 01: Sebelum Hari Berakhir
**Target/actual runtime:** ~9:00 → **9:00 (540.000 s verified)**

---

## A. Production summary

**Produced**
- Source reconciliation against docs 13, 44, 45, 46, 48, 49, 50, 51, 52 (source register written).
- Character model sheet set: MS-A turnaround, MS-B 12 expressions, MS-C 4-outfit system,
  MS-D 8 action poses, MS-E props & UI, MS-F colour/lighting, MS-G consolidated master reference.
- 10 illustrated storyboard panels (v001) + 10 corrected panels (v002) + consolidated board (v002).
- Visual QA report with per-asset status and full correction audit trail.
- 9:00 playable animatic (1920×1080, 24 fps, H.264/AAC) with timeline/shot-mapping doc.

**Inspected** — every PNG was rendered and visually read in this pass (not sampled):
MS-A…MS-G, SB P01…P10 v001, v002 corrected panels, consolidated board, animatic frames at 11 timestamps.

**Corrected** — 9 documented corrections (C-01…C-09): layout/overlap fixes on MS-A, MS-D, MS-E, MS-F and
5 storyboard panels (P02 caption, P03 crop, P06 UI overflow, P07 light pool, P08 face overlap).

**Method** — zero-credit local vector pipeline (`00_TOOLS/`): SVG construction → `rsvg-convert` → PNG;
animatic via `ffmpeg` (zoompan/pan + synthetic audio). No external image/video/audio credits.

---

## B. Asset inventory

| Asset ID | Filename | Ver | Location | Status |
|---|---|---|---|---|
| MS-A | MAEVIRO_MS_A_TURNAROUND_v001.(png/svg) | v001 | 02_CHARACTER_MODEL_SHEET | PASS WITH NOTES |
| MS-B | MAEVIRO_MS_B_EXPRESSIONS_v001.(png/svg) | v001 | 03_EXPRESSIONS_AND_POSES | PASS |
| MS-C | MAEVIRO_MS_C_COSTUME_v001.(png/svg) | v001 | 04_COSTUME_AND_PROPS | PASS |
| MS-D | MAEVIRO_MS_D_ACTION_POSES_v001.(png/svg) | v001 | 03_EXPRESSIONS_AND_POSES | PASS WITH NOTES |
| MS-E | MAEVIRO_MS_E_PROPS_UI_v001.(png/svg) | v001 | 04_COSTUME_AND_PROPS | PASS WITH NOTES |
| MS-F | MAEVIRO_MS_F_COLOUR_LIGHTING_v001.(png/svg) | v001 | 02_CHARACTER_MODEL_SHEET | PASS WITH NOTES |
| MS-G | MAEVIRO_MS_G_MASTER_REFERENCE_v001.(png/svg) | v001 | 02_CHARACTER_MODEL_SHEET | PASS |
| SB-P01…P10 | MAEVIRO_EP01_SB_Pnn_v001.png | v001 | 05_STORYBOARD | superseded by v002 |
| SB-P01…P10 | MAEVIRO_EP01_SB_Pnn_v002.(png/svg) | v002 | 07_CORRECTIONS | PASS |
| SB-BOARD | MAEVIRO_EP01_STORYBOARD_BOARD_v002.png | v002 | 05_STORYBOARD | PASS |
| QA | MAEVIRO_VISUAL_QA_REPORT_v001.md | v001 | 06_VISUAL_QA | FINAL |
| SOURCE | MAEVIRO_SOURCE_REGISTER_v001.md | v001 | 01_SOURCE_AND_REFERENCES | FINAL |
| ANIMATIC | MAEVIRO_EP01_ANIMATIC_v001.mp4 | v001 | 08_ANIMATIC (+ copy 09_FINAL_EXPORTS) | VERIFIED |
| TIMELINE | MAEVIRO_EP01_ANIMATIC_TIMELINE_v001.md | v001 | 08_ANIMATIC | FINAL |

---

## C. Visual QA (see 06_VISUAL_QA report for detail)

**Passed:** MS-B, MS-C, MS-G, SB-P01, P04, P09, consolidated board, animatic timeline.
**Pass with notes:** MS-A (3/4 head reused), MS-D (hands simplified), MS-E (UI typeset vector), MS-F (lighting test stylised), P05/P10 (supporting cast = PROPOSAL).
**Corrected to PASS (v002):** P02, P03, P06, P07, P08.
**Unresolved / OPEN:**
- U-01 Style fidelity: vector/cel-construction look, not a hand-drawn anime-grounded finish.
- U-02 No dedicated 3/4 head construction.
- U-03 Hands are simplified; barber tool grip indicative.
- U-04 exact age / height / skin tone / eye colour / ethnicity / city unspecified (provisional only).
- U-05 supporting character unnamed PROPOSAL.
- U-06 "Dayframe" name + UI copy are temporary/fictional.
- U-07 no recorded dialogue/VO.
- U-08 production format (aspect/fps/platform) formally OPEN — animatic uses 16:9/24fps working assumption.
- U-09 P04/P05 background plate reuse noted.

---

## D. Animatic

- **Actual runtime:** 540.000 s = 9:00 (ffprobe verified)
- **Video:** 1920×1080, 24 fps, 12 960 frames, H.264 CRF 20
- **Audio:** AAC 128k — synthetic temporary bed (room tone, alarm blip, 3-voice pad), no licensed material
- **Export:** `08_ANIMATIC/MAEVIRO_EP01_ANIMATIC_v001.mp4` (copy in `09_FINAL_EXPORTS/`)
- **Timeline status:** all 10 panels mapped with doc-50 timings; total check 9:00 ✔
- **Playback verification:** PASS — frames at 11 timestamps inspected; all panels in order; fade in/out only.

---

## E. Resource usage

- **Credits consumed: 0.** Paid resources: none.
- Tools: local Python/SVG, `rsvg-convert`, `ffmpeg`, PIL (all free, in-sandbox).
- No purchases, subscriptions, publishing, or account actions.
- Blocked-by-cost items: none (vector route made everything free).

---

## F. Outstanding decisions (require owner)

1. Approve or reject the provisional character design (skin tone, eye colour, exact age/height remain OPEN).
2. Decide whether the vector/cel look is acceptable or whether a hand-drawn/keyframed art pass is needed.
3. Confirm production format (aspect ratio, fps, platform).
4. Approve the storyboard sequence before any pilot animation.
5. Confirm supporting-cast proposal (P05 friend) and "Dayframe" naming.
6. Approve dialogue/VO and music direction.

---

## G. Next production gate (to reach a reviewable pilot)

1. Owner visual review of MS-G + storyboard board v002 → record decision in repo (canon log).
2. Decide art direction: keep vector style or commission anime-grounded keyframes.
3. Lock production format + record in doc 52.
4. Prepare dialogue/sound script; rights-safe music plan.
5. Then: shot-level breakdown (split panels into shots), character eye/face colour lock, keyframe pass.
