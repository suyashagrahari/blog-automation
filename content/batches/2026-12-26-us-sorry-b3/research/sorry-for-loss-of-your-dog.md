# Research brief — sorry for the loss of your dog (row 26, writer F)

## Phase 0 — first-party data
facts.md (measured 2026-09-24) holds no line about condolence, pets or grief. The apology-dashboard, publish-rate and views lines answer nothing a person comforting a dog owner asks; forcing them in would break BRIEF §C. factsUsed = [] (honest structural fail). This row also carries no templates (condolence row).

## Phase 1 — SERP (WebSearch, US index, 2026-12-27)
Top results: 1 connect.mayoclinic.org comment thread · 2 forums.beyondblue.org.au (AU forum) · 3 thekennelclub.org.uk/lossofdog (UK, owner coping) · 4 Beyond Blue duplicate · 5 akc.org grieving-a-pet · 6/8 akc.org duplicates · 7 scribd.com document · 9 outsideonline.com essay · 10 mumsnet thread · then bestfriends.org comforting sayings, chewy.com coping guide, purina.com coping article, blog.justfoodfordogs.com what to say, puppyleaks.com quotes, tails.com.
Weak results: forum threads (Mayo Clinic Connect, Beyond Blue, Mumsnet, BobIsTheOilGuy), a Scribd upload and duplicate AKC URLs hold page one — the intent "what do I say to the owner" is badly served.

### Top 5 on-intent pages read in full
| # | Page | Words (approx.) | Structure / where answer sits | Does well | Errors / gaps |
|---|---|---|---|---|---|
| 1 | blog.justfoodfordogs.com/what-to-say-to-someone-who-lost-their-dog (Nov 6, 2025, byline Catherine Gaither PhD) | ~2,000 body | Question H2s; sample texts in 2nd H2; "what not to say"; support gestures; memory ideas | Closest intent match; short vs long messages; names the dog; don't-say list; practical help (walks, meals) | Says pet loss "can feel as painful as losing a child" unsourced; quotes "Somewhere between hello and goodbye…" unattributed; nothing on euthanasia, sudden death, coworkers, kids, service dogs; no table; no sources; ends in product links |
| 2 | bestfriends.org/node/682082 "Comforting Sayings for the Loss of a Dog" (no date) | ~900 body | Quote list in 3 groups, no answer paragraph | Shelter authority; quick-copy format | Misattributions ("There are no goodbyes…" credited to Gandhi; "How lucky am I…" credited to Winnie the Pooh); several "— Unknown"; joke quotes (Groucho Marx, Jerry Seinfeld) inside a condolence list; no guidance |
| 3 | akc.org/expert-advice/lifestyle/grieving-a-pet (Jul 28, 2021) | ~1,100 body | Owner-coping article: grieving, support group, memorializing, do dogs mourn | Named experts; Facebook support group; memorial ideas | Written for the owner, not the friend; 2021; no wording at all; no hotline numbers; no sources beyond quotes |
| 4 | chewy.com/education/dog/general/how-to-cope-with-the-loss-of-a-pet (undated) | ~1,800 body | Why it hurts; 6 numbered coping steps; FAQ | Experts (Lap of Love DVM, LMHC); routine-loss point (feeding, after-dinner walk) | Owner-facing; no sympathy wording; no data; retailer |
| 5 | purina.com coping-with-the-loss-of-your-dog | — | — | — | Returned 403 to the default fetcher; recorded as unreadable, not retried with another user agent |
| 5b | thekennelclub.org.uk/lossofdog (read instead) | long, mostly nav | Owner coping, UK resources | UK breed-club authority | UK-only helplines; owner-facing; no condolence lines |

Why they rank: brand authority (AKC, Chewy, Best Friends, Kennel Club), forum freshness and exact-phrase match in threads. None is a purpose-built "here is what to say" page with data.

## Phase 2 — gap analysis
- Table stakes: name the dog; short text and longer card examples; what not to say; offer practical help; memorial ideas; grief is real.
- Gaps: euthanasia-specific wording (most dogs in US end-of-life samples die by euthanasia); sudden death; wording by relationship (coworker, neighbor, child); service/therapy/working dogs; follow-up timing after week one; a US hotline; correctly attributed or original lines; any sourced data.
- Fan-out: what to text when a friend's dog dies; what to say when a dog was put to sleep; what not to say; what to write in a card; how to support a coworker; what to say to a child whose dog died; when to check in again.
- Angle: This post wins by being the only one that gives dog-specific wording for euthanasia, sudden death and working-dog losses, sorted by relationship, grounded in a 2026 US end-of-life study (94.4% euthanasia, 34.8% regret) rather than misattributed quotes.

## Phase 3 — sources (all fetched)
1. Kogan LR, Currin-McCulloch J, Jafarian S, Klein E, Cooney K. Animals 16(18):2890, published 2026-09-14 — https://europepmc.org/article/PMC/PMC13603984 — FULL TEXT READ. US adults who made end-of-life decisions for a dog or cat in the past two years; 802 recruited Sep–Dec 2025, 143 randomly selected for qualitative analysis. Parent-survey figures reported in its results: 94.4% of pets died via euthanasia; 30.2% felt rushed; 17.3% had less than 24 h to decide; 34.8% reported regret; dogs 72.7% of pets. Regret most often centred on timing.
2. Kogan LR, Currin-McCulloch J, Packman W, Bussolari C. Animals 16(2):202, published 2026-01-09 — https://europepmc.org/article/PMC/PMC12837273 — full text fetched. 247 therapy-dog volunteer responses (Jan–Jun 2025); 56% had lost a therapy dog to death, 36.6% retired one; participants frequently perceived minimization or discomfort from others when discussing grief.
3. Friedmann E, Gee NR, Simonsick EM et al. Geriatrics 10(6):156, published 2025-11-25 — https://europepmc.org/article/PMC/PMC12733245 — ABSTRACT ONLY. Baltimore Longitudinal Study of Aging, 596 adults aged 50+, followed mean 7.5 years; dog walking related to slower increases in anxiety and depression.
4. Cornell University College of Veterinary Medicine, Pet Loss Resources and Support — https://www.vet.cornell.edu/about-us/outreach/pet-loss-support-hotline — hotline 607-218-7457 staffed by trained volunteer veterinary students; hours vary seasonally; first pet loss hotline set up 1989 at UC Davis; page states it is not a mental health hotline.
Rejected: AVMA ownership statistics (blocked by Incapsula — not retried); Frontiers papers (banned publisher); Neurobiology review (kept for the cat row).
capcheck/jcheck run before choosing: europepmc exempt; Animals journal will appear in this post and at most one other F row.


## Phase 8 review (2026-12-27)
- Kogan 2026 full text re-read: "the perfect time" is not in the paper; replaced with the authors' timing-of-euthanasia finding and participant quote P77. Cornell hotline page re-fetched: number, staffing, "not a mental health hotline", children advice all confirmed.
- Merged one-sentence list lead-ins; replaced Rainbow Bridge FAQ for a not-say FAQ duplicated in cat/pet.
