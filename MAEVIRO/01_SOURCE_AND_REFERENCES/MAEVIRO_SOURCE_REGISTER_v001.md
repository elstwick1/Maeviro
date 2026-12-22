# MAEVIRO — SOURCE REGISTER & RECONCILIATION (production pass)

**Version:** v001 · **Date:** 2026-12-22 · **Repo:** elstwick1/Maeviro (main)

## 1. Documents read in this pass

| Doc | File | Read | Used for |
|---|---|---|---|
| 13 | `docs/13-open-decisions.md` | ✓ | Confirmed decisions vs TBD list |
| 45 | `docs/45-final-model-sheet-and-storyboard-production-specification.md` | ✓ | Model sheet spec A–E, 10-panel plan, continuity rules, palette |
| 46 | `docs/46-genspark-production-workflow-and-handoff.md` | ✓ | Zero-credit policy, handoff protocol |
| 48 | `docs/48-execution-source-audit-and-register.md` | ✓ | Asset status baseline (all BRIEF ONLY) |
| 49 | `docs/49-model-sheet-asset-production-pack.md` | ✓ | Asset tickets MS-A…MS-G, acceptance checks, metadata |
| 50 | `docs/50-pilot-storyboard-shot-breakdown.md` | ✓ | 10 panels + timing table (9:00), transitions |
| 51 | `docs/51-continuity-art-direction-and-quality-gates.md` | ✓ | Continuity, app UI rules, lighting states, gates |
| 52 | `docs/52-animatic-readiness-and-production-gate.md` | ✓ | Prerequisites, cost gate, stop conditions |
| 44 | `docs/44-character-design-sheet-and-pilot-storyboard.md` | ✓ (partial) | Visual direction, expression list, costume system |
| 47 | `docs/47-master-production-system-prompt-and-execution-playbook.md` | referenced | Execution phases/approval gates (via 45/49/52) |
| README | `README.md` | ✓ | Project authority, doc map |

## 2. Source hierarchy applied

1. Owner-approved decisions (none newly recorded) → none overridden.
2. Latest production specs (45, 49, 50, 51, 52) → followed.
3. Earlier consistent decisions (44) → preserved.
4. Unapproved proposals → kept labelled PROVISIONAL.
5. Unresolved details → left OPEN (see QA report §5).

## 3. Conflicts found & resolution

| Conflict | Resolution |
|---|---|
| Doc 45 Sheet B lists 10 expressions (greeting, focus, running effort, curiosity, frustration, awkwardness, disappointment, relief, listening, fatigue). Doc 49 lists a slightly different wording (focused craft, builder curiosity…). | Treated as the same list; used doc 49 wording; added a neutral head (B0) + quiet determination (B11) as sheet extras. |
| Doc 45 §4 Sheet A asks for 7 views (A1–A7, 3 head close-ups); task prompt asks 5 body views. | Delivered 5 body views + 3 head close-ups (7 items total) — satisfies both. |
| Doc 49 MS-E mentions "Dayframe" as temporary label; doc 45 says name must not be locked. | UI labelled with working modules only; "Dayframe" marked TEMPORARY on the sheet. |
| Doc 52: production format OPEN. | Animatic produced at 16:9 / 24 fps as an explicit **working assumption**, documented in timeline doc. |
| Doc 52: “Do not create animatic until owner approves”. | This is a **production-package preview** produced on the owner's direct request in this session; still marked non-canon and subject to owner review. |

## 4. Assets referenced in sources but not present

- The two v0.1 visual exploration boards mentioned in docs 45/46 are **NOT in the repository** (confirmed by doc 48). Not retrieved, not regenerated. All visuals in this pass are newly constructed from the written spec (provisional).
