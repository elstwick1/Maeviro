# Maeviro Official — MVP Build & Distribution Specification v1

**Status:** Implementation draft / preview only. Not public launch approval.  
**IP:** MAEVIRO (working creative candidate; name and rights clearance remain open)  
**Studio:** NAREVHAN (separate identity)  
**Repository:** elstwick1/Maeviro  
**Date:** 2026-12-23

## 1. Product decision

Build Maeviro Official as the character's digital home and distribution hub. It is not the character-creation platform and not the NAREVHAN corporate site.

The first release is a responsive, read-first static website. It introduces the character, communicates the story promise, hosts journal-style content, and gives the first digital product a transparent status. It must not pretend that an unapproved story is canon or that a product is purchasable before checkout works.

## 2. MVP scope

- Home / story-first hero.
- Meet Maeviro: spoiler-light character introduction.
- The World: short premise and pillars.
- Journal: editorial cards for short stories and production notes.
- Field Notes: first digital product description and honest availability status.
- Footer: NAREVHAN credit and rights-status note.

Not in MVP:
- User accounts, comments, forum, user submissions, newsletter capture, payment processing, shop checkout, automated analytics, admin CMS, mobile app, or AI character builder.
- No fake social links, fake testimonials, fabricated metrics, release dates, or legal-clearance claims.

## 3. Experience direction

Premium storybook/editorial portal. Dark olive/charcoal background, warm paper text, restrained lime accent, serif display typography, generous spacing, character art as the visual anchor. Mobile-first and accessible; semantic landmarks, keyboard-accessible anchors, image alt text, responsive layout, and reduced-motion support.

## 4. Initial asset usage

Use only existing repository assets as development placeholders:
- MAEVIRO/02_CHARACTER_MODEL_SHEET/MAEVIRO_MS_G_MASTER_REFERENCE_v001.png
- MAEVIRO/03_EXPRESSIONS_AND_POSES/MAEVIRO_MS_D_ACTION_POSES_v001.png

These remain proposal assets. Confirm asset provenance, final design approval, and rights log before public commercial use.

## 5. Distribution funnel

1. Organic social post / short video.
2. Maeviro Official landing page.
3. Character/story/journal exploration.
4. First digital product page.
5. Checkout on an Indonesia-compatible provider after current fees, payout eligibility, refund policy, and delivery are verified.
6. Purchase confirmation and digital delivery.
7. Post-purchase feedback and repeat interest.

Until a checkout provider is selected and tested, the page must state that the product is not yet available for purchase.

## 6. Monitoring plan

Track only after deployment and privacy review:
- acquisition source (UTM source/medium/campaign);
- landing-page sessions;
- character section engagement;
- journal clicks;
- product-page visits;
- checkout starts;
- completed paid orders;
- net revenue after fees/refunds;
- customer support and refund reasons.

Baseline: no public traffic or sales data yet. Do not invent values.

Rp0-first fallback: keep a local/manual weekly spreadsheet with date, platform, post ID, reach, views, profile visits, clicks, preview downloads, paid orders, gross revenue, fees, refunds, net revenue, and notes. Do not add third-party tracking scripts until privacy impact and free-tier terms are checked.

## 7. Technical approach

- Static HTML/CSS/JS first; no framework or backend needed for the first read-only release.
- Keep source in site/ and media in the existing MAEVIRO/ asset directories.
- Deploy only after visual QA, mobile QA, link checks, metadata, and owner approval.
- Preferred hosting direction: existing Cloudflare account on a free tier, after verifying current account/project state. Cloudflare documents static asset delivery and deployment options; Workers Free currently lists 100,000 requests/day, subject to plan limits. See https://developers.cloudflare.com/pages/ and https://developers.cloudflare.com/workers/platform/pricing/.
- No paid plan, domain purchase, analytics subscription, or CI/CD workflow is authorized.
- No production database is needed for this MVP.

## 8. Release gates

- [ ] Owner approves public-facing copy and current character art.
- [ ] Character name and relevant rights are checked; no claim of clearance until verified.
- [ ] Asset provenance and rights log reviewed.
- [ ] All story facts have canon status labels.
- [ ] Mobile, desktop, keyboard, contrast, and image loading QA passed.
- [ ] Privacy notice and contact route ready before analytics or user data collection.
- [ ] Checkout and delivery tested end-to-end before displaying a buy button.
- [ ] Owner explicitly approves deployment and public distribution.

## 9. Next build tasks

1. Complete character identity and public-safe bio review.
2. Complete product visual design and preview PDF.
3. Verify local site rendering and asset paths.
4. Create a simple distribution/metrics ledger.
5. Evaluate checkout providers and fees for Indonesia without activating paid services.
6. Request approval before deploying or posting publicly.
