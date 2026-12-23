# Research — rose-day-wish-animation (row 35, writer G)

Keyword: rose day wish animation · Phenomenon: animated digital greetings · Researched 23 Dec 2026.

## Phase 0
facts.md has no animation or engagement data, so factsUsed is empty and the facts gate fails honestly.

## Phase 1 — SERP
serp-ddg.mjs was tried once and hit a connect timeout. One WebSearch ("rose day wish animation") was run on 23 Dec 2026 against the US index, and the results were fetched by script.

| # | URL | What it is | Why it ranks | Where it lags |
|---|---|---|---|---|
| 1 | snapchat.com/topic/rose-day-wishes | Topic page | Domain authority | HTTP 404 on 23 Dec 2026 |
| 2 | tenor.com GIF 27396966 | 2.5 s loop, 498x498, described as "a card that says good things take time" | GIF keyboard reach | Loop with no message design |
| 3 | tenor.com search | GIF grid | Same | No guidance |
| 4 | in.pinterest.com ideas | Pin board | Authority | Login wall |
| 5 | iconscout.com Lottie listing | Lottie/GIF downloads | Exact match | 403 to fetch; asset sale only |

The other five results:
- iconscout item page
- powercalculators (406; the snippet says 1080x1080 animated cards)
- mediamozaic (406; the snippet says a 30 s 1920x1080 zip)
- two off-intent Wikipedia pages: Wish (film) and Super Wish

Ten of the ten results are weak on this intent.

Table stakes: an animated rose with a wish line.

Gaps this post closes:
- Pacing backed by an attention study.
- The WCAG 2.2.2 five-second rule.
- The reduced-motion setting.
- A 4-row table checking animation types against 2.2.2.
- A 4-beat script.
- Two phone-only methods.
- What Lottie is and why it won't play in chat.
- An honest note on the template pages: animation timings and reduced-motion behaviour are not stated in template-spec.

## Phase 3 — sources (fetched 23 Dec 2026)

**Nair, Ma & Abrams, "Avoidance of capture by motion onset"**
- *Attention, Perception, & Psychophysics*, Springer, CC BY. DOI 10.3758/s13414-026-03232-9. Accepted 11 Jan 2026.
- Authors are at Washington University in St. Louis.
- Full text was read via Europe PMC (PMC12891046).
- Experiment 1: irrelevant motion onsets were salient and impaired visual search.
- Experiment 2: in a search for a specific shape, the motion-onset distractor had no effect.
- Experiment 3: replicated Experiment 2 using probe trials.

**WCAG 2.2 Understanding SC 2.2.2 Pause, Stop, Hide**
- The rule applies to content that starts automatically, lasts more than five seconds and runs in parallel with other content. Such content needs a way to pause, stop or hide it.
- The stated rationale is that continuous movement distracts people with cognitive disabilities and attention deficits.
- One example given is an ad that stops blinking after 5 seconds.

**Media Queries Level 5** (Working Draft, 19 Feb 2026)
- The prefers-reduced-motion value "reduce" means the user wants motion-based animation removed or replaced.
- The reasons given are vestibular motion sensitivity and attention deficits.

**Lottie spec** (lottie.github.io/lottie-spec/latest)
- Lottie is "a JSON-based format for animated vector graphics".
- The spec is aimed at tool developers and is still a work in progress.

**Rejected sources**
- PMC13300375 (VIMS on a Taipei metro): it measured 15- and 30-minute viewing, which does not match a few-second wish.
- Kinetic-typography papers: ACM PDF returned 403, the Toronto thesis is behind a bot wall, and AniBalloons was published by Elsevier and on arXiv, both banned.
- Tenor size and format data: the rose-day-gif sibling already covers the point that a GIF becomes a video.

## Overlap
- rose-day-gif (Telegram, GIPHY, two GIF-use papers): no source or point is shared, and file size/format conversion was left out on purpose.
- The gif siblings in teddy-b4, chocolate-b4 and propose-b4 used GIF89a, the WCAG three-flashes criterion (2.3.1) and the GIPHY terms. This post uses 2.2.2, which is a different criterion.
- ngram: 0.
