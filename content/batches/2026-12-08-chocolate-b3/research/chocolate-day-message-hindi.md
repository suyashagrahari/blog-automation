# Research brief: chocolate-day-message-hindi (PLAN row 113)

- Keyword / anchor: `chocolate day message in hindi`
- Angle (PLAN): Hindi Chocolate Day messages for WhatsApp, each in Devanagari and Roman, how to type Devanagari on a phone, when Roman reads better.
- Phenomenon: script choice (Devanagari vs Roman) in digital Hindi.
- Measured: 9 Dec 2026. Searches used: 1 WebSearch (US-only tool, standard mode). DuckDuckGo fallback not run: the WebSearch set was on-intent (Indian Hindi wish pages), so no fallback needed.

## Phase 0: first-party data
No Chocolate Day or per-script data in facts.md. Used platform-wide lines where they bear on the question:
- 48.3% phone opens (a message will be read on a small screen, where Devanagari rendering matters).
- 38.5% password-protect (privacy of a love note).
- Raksha Bandhan 2026 lead time (55.7% on the day, 86.1% within 24 h), labelled as a different festival, n = 89.
Gate: 3 facts, 2 in first 150 words. None is Chocolate Day or Hindi-specific; disclosed.

## Phase 1: SERP (raw ranks from the WebSearch result list)
1. prabhatkhabar.com ... happy-chocolate-day-2023-wishes-images-shayari ... (amp; #3 is the non-amp duplicate)
2. newsable.asianetnews.com webstory, Chocolate Day 2025, 10 wishes
3. (dup of 1)
4. helloswanky.com/blogs/shayari/chocolate-day-shayari (#5 is ?page=1 duplicate)
6. prabhatkhabar.com ... happy-chocolate-day-2023-wishes-status-shayari-in-hindi (#7 amp duplicate)
8. geeksforgeeks.org/?p=1123539 (redirects to home per brief; not read)
9. thequint.com amp, Happy Chocolate Day 2021
10. zeenews.india.com Chocolate Day wishes (HTTP 403)
Also read: tring.co.in/wishes/happy-chocolate-day-wishes-in-hindi (#14).

Unique top-5 read in full (ctx_fetch_and_index + raw text counts): prabhatkhabar msg, newsable, helloswanky, prabhatkhabar status, thequint.

| Page | Length / format | Answer position | Script | Dates | Why it ranks | What it misses |
|---|---|---|---|---|---|---|
| Prabhat Khabar msg (2023) | ~2,000 words incl. chrome; live-blog list of lines, brand names in headline (Kit Kat, Dairy Milk) | Lines start after headline | Devanagari only (1,297 Devanagari tokens; 0 Roman Hindi lines) | "2023", updated 9 Feb 2023 | Hindi news authority, exact Hindi intent, freshness at the time | Stale year; no Roman version; no recipient guidance; no typing help; brand-name lines |
| Asianet Newsable web story (2025) | ~320 words, 10 slides | Immediate | Zero Devanagari: "Chocolate Day Quotes in Hindi" slide is in English | 2025 | Web-story format, domain authority | Not Hindi at all; no originals labelled; no date for 2027 |
| Hello Swanky (shop blog) | ~8,000 words incl. shop chrome; long lists of Hindi lines, English headings, 5 FAQs | After intro | Devanagari lines, English chrome; no Roman lines | 2025/2026 in chrome | Volume, FAQ, internal shop links | Copied-style generic lines; no sources; no script/typing advice |
| Prabhat Khabar status (2023) | ~1,500 words; friend messages | After intro | Devanagari only | 2023 | Same as #1 | Stale; no Roman; no 2027 weekday |
| The Quint (2021) | ~350 words; image cards | Short intro then images | Zero Devanagari: "Wishes in Hindi" captions are English sentences on images | 2021 | Domain authority | Hindi lines exist only inside images (not copyable); stale |
| Tring (2025, extra) | ~2,400 words; 80+ list by recipient; celeb-video upsell | After intro | Devanagari only | 2025 | List size, recipient H2s | Repetitive one-liners; no Roman; no typing help |

Observations (top 5 read, 9 Dec 2026): 2 of 5 pages sold as "Hindi" contain no Devanagari character in their text; 0 of 5 give any line in Roman Hindi; 0 of 5 explain how to type Devanagari on a phone or which script suits which reader; 0 of 5 state that Chocolate Day 2027 is Tuesday 9 February; the newest is labelled 2025.

Table stakes: a list of copy-paste lines; recipient split (partner, spouse, friend); "9 February, third day of Valentine Week"; short WhatsApp-length lines.

Gaps closed by this post: both scripts per line; a script-choice rule by reader; Gboard and iPhone keyboard steps (with official help pages); transliteration-keyboard error rate (Hellsten et al. 2017); Unicode fallback rendering (visible halant) check; nukta words that Roman spelling merges (ख़ाना/खाना, Wiktionary); family lines in आप; correct 2027 date and weekday; honest note that the three Chocolate Day pages are for couples.

Fan-out sub-queries -> H2s: which script to use; messages by situation; how to type Hindi on Android/iPhone; why Hindi looks broken on the other phone; one message in four forms; putting a Hindi line in a page; when not to send.

Sibling/prior overlap: b1 wishes-hindi (Hindi body, by relation, मुँह मीठा), b1 quotes-hindi (Hinglish register study, Platts), b1 wishes-wife-hindi, b2 wishes-hindi-english (Bhasha Hinglish definition), b2 quotes-love-hindi (Kabir/Rahim), Valentine b1 wishes-gf-hindi (script section citing ACL D16-1121, W14-3914, Klingler 2017). None of those sources is reused here; this post's script evidence is new (keyboard decoding, Unicode rendering, keyboard help pages, Wiktionary ख़ाना). Not one of these top-10 URLs is cited.

## Phase 3: sources (all fetched 9 Dec 2026)
1. Hellsten, Roark et al., "Transliterated Mobile Keyboard Input via Weighted Finite-State Transducers", FSMNLP 2017 (ACL Anthology W17-4002), full PDF read. Points used: no agreed romanization standard for Indic languages (unlike Pinyin); transliteration from romanized input is a common keyboard input form, especially on mobile; blind test of Hindi tapped/gestured sentences typed at natural pace without fixing mistakes: WER 16.4% (WFST) vs 19.5% (baseline HMM); launched for 22 languages in Gboard in H1 2017; संस्कृत example of conjunct structure.
2. Unicode Standard 18.0, Chapter 12, section 12.1 Devanagari (unicode.org, exempt). Fallback: if a full conjunct is unavailable, render half-forms; if those are unavailable, an explicit (visible) virama. In Hindi the sign is called hal; halant refers to the consonant with suppressed vowel.
3. Gboard Help, "Set up Gboard" (support.google.com/gboard/answer/6380730): steps Open features menu > More > Settings > Languages > choose language and layout > Done; supported list includes "Hindi, Devanagari", "Hindi, Latin / Hinglish", "Hindi, Transliteration".
4. Apple iPhone User Guide (iOS 27), "Add or change keyboards on iPhone": Settings > General > Keyboard > Keyboards > Add New Keyboard.
5. Apple iOS and iPadOS 27 Feature Availability: QuickType keyboard language support lists Hindi (Alphabetic), Hindi (InScript), Hindi (Transliteration); Multilingual Typing lists Hindi.
6. Wiktionary ख़ाना (Hindi): from Classical Persian خانه; noun m.; senses box, small container (syn. डिब्बा); compartment, drawer. Contrast खाना: food, meal; to eat (Wiktionary खाना, read, not linked).

Searches tried for a scholarly script-choice source (findpapers.mjs, Crossref + Europe PMC): "romanized Hindi Devanagari script choice", "Roman script Hindi social media transliteration", "Devanagari Roman reading biscriptal Hindi", "Hindi keyboard transliteration mobile typing", "transliterated mobile keyboard input", "digraphia Hindi Roman script computer-mediated communication", "script choice WhatsApp India Hindi English messages", "Romanized Hindi reading Devanagari readers". Rejected: Dakshina (LREC 2020) and CAWL 2023 (same "Roman spelling is not standard / Hindi-Urdu letters" points already made in Valentine b2 Marathi and Rose b1 Hindi posts); Nature India 2013 "Texting Hindi in English" (underlying study in Brain and Language, Elsevier, banned); Ahmed et al. 2011 W11-3505 (PDF text not extractable, not read, not cited). Constitution Art. 343(1) verified at constitutionofindia.net ("Hindi in Devanagari script") but dropped to keep outbound links at 6.

## Limitations
- No native Hindi speaker reviewed the lines.
- Hellsten's 16.4% is a 2017 system on a test where typists did not fix errors; today's keyboards may differ.
- WebSearch is US-only; Hindi publishers ranking on Google India may differ.
