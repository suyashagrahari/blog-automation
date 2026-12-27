# Social + SERP keyword research: birthday (US)

Run date: 2026-12-26. Researcher: social-birthday subagent. Market: US English.

## Method, and what did not work (read first)

- 40 WebSearch calls (standard mode) on 2026-12-26.
- **Reddit could not be reached directly.** WebSearch's `allowed_domains: ["reddit.com"]` returns `400 domains not accessible to our user agent`. `site:reddit.com` queries are not enforced, so they return blogs instead. A reddit.com/search.json fetch returned 403. The DuckDuckGo HTML fallback served a bot CAPTCHA. A pullpush/old.reddit fetch was blocked by the auto-mode permission check, so I did not retry it.
- Reddit evidence therefore comes only from Reddit mirror URLs that surfaced in normal results (lr.vern.cc, reddit.sudovanilla.org), Reddit-sourced news write-ups (Daily Dot), and Reddit-like forums (Teamblind). Quora, Pinterest, Instagram, X and TikTok scoped searches returned only third-party pages about those platforms, not posts on them. "Social" phrasing here mostly comes from caption sites (flick.social etc.) and viral-surprise write-ups.
- **"SERP" here means the WebSearch result set,** a proxy for Google's top results. It is not a measured Google SERP. Use DataForSEO or a live Google check before final KD calls.
- **Every volume and KD figure is an estimate (EST).** Bands: very-high >50k, high 10-50k, mid 1-10k, low 100-1k, very-low <100 per month.
- Dedupe against existing SubhSandesh birthday posts is NOT done in this file. The coordinator should diff it against the site inventory (`existing.json` / strapi-live-articles.json).

## Keyword table (148 rows)

Intent: create-tool = they want to make or send something digital (best fit for /birthday-gf). informational = wishes, captions, how-to. gift = gift ideas. commercial = comparing tools or sites.

| # | keyword | intent | evidence | est volume (EST) | est KD (EST) |
|---|---|---|---|---|---|
| 1 | birthday website for girlfriend | create-tool | https://www.github.com/amoossssss/birthday_webpage | low | low: GitHub/ProductHunt in top10 |
| 2 | birthday website for boyfriend | create-tool | https://justmeantforyou.com/blog/birthday/birthday-website.php | low | low: tiny-brand pages rank |
| 3 | how to make a birthday website for someone | create-tool | https://hostsmith.net/blog/birthday-website/ | low | low: codepal/fiverr in top10 |
| 4 | birthday website builder free | create-tool | https://nicepage.com/k/birthday-website-builder | low | moderate: builders (Nicepage/Mobirise) |
| 5 | personalized birthday website | create-tool | https://www.producthunt.com/p/gift4you | low | low: ProductHunt pages rank |
| 6 | birthday surprise website with music and photos | create-tool | https://justmeantforyou.com/blog/birthday/birthday-website.php | very-low | low: no brand owns it |
| 7 | birthday surprise page for girlfriend | create-tool | https://www.producthunt.com/products/doiloveyu-com/launches | very-low | low: forums/indie tools |
| 8 | romantic birthday website template | create-tool | https://www.framer.com/marketplace/templates/many-happy-returns/ | very-low | low: template marketplaces only |
| 9 | birthday website template html | create-tool | https://github.com/itsmarmot/hbd | low | low: GitHub dominates |
| 10 | make a birthday website with ai | create-tool | https://replit.com/build/birthday-website-builder | very-low | low: new SERP |
| 11 | birthday countdown page for girlfriend | create-tool | https://www.jotform.com/website-widgets/birthday-countdown/ | very-low | low: widgets + GitHub |
| 12 | birthday countdown website | create-tool | https://www.101planners.com/birthday-countdown/ | low | low: widgets/calculators |
| 13 | birthday countdown for boyfriend | create-tool | https://www.adobe.com/uk/express/discover/messages/birthday/boyfriend | very-low | low: off-topic results |
| 14 | virtual birthday card | create-tool | https://www.kudoboard.com/ecards/birthday | high | high: Jacquie Lawson/AG/Hallmark/Kudoboard |
| 15 | virtual birthday card with photos and music | create-tool | https://vimeo.com/create/holidays/birthday | low | moderate: Vimeo/FlexClip/Adobe |
| 16 | free birthday ecards | commercial | https://www.paperlesspost.com/cards/category/free-birthday-ecards | high | high: 123Greetings/AG/Paperless Post |
| 17 | best free ecard sites for birthdays | commercial | https://savingsgrove.com/blogs/guides/free-birthday-ecards | low | moderate: listicles, no brand lock |
| 18 | free birthday ecards no sign up | commercial | https://singmehappybirthday.vercel.app/blog/the-best-site-for-free-ecards | low | moderate: ecard listicles |
| 19 | ecard without watermark free | commercial | https://moneypantry.com/free-birthday-ecards/ | very-low | low: thin listicles |
| 20 | online birthday card maker | create-tool | https://www.fotor.com/design/card/birthday | mid | high: Canva/Adobe/Fotor |
| 21 | digital birthday card for boyfriend | create-tool | https://www.adobe.com/express/templates/card/birthday/twenty-one/boyfriend | low | moderate: Adobe templates |
| 22 | digital birthday card for girlfriend | create-tool | https://www.adobe.com/in/express/discover/wishes/birthday/girlfriend | low | moderate: Adobe dominates |
| 23 | interactive birthday card online | create-tool | https://www.kudoboard.com/ecards/birthday | low | moderate: Kudoboard/Jacquie Lawson |
| 24 | animated birthday card with music | create-tool | https://www.flexclip.com/create/birthday-ecard-video.html | low | moderate: Jacquie Lawson/FlexClip |
| 25 | birthday ecard with video message | create-tool | https://moonpig.com/us/personalised-cards/video-cards/ | low | moderate: Moonpig/Hallmark |
| 26 | qr code birthday card | create-tool | https://www.alibaba.com/product-insights/how-to-use-qr-codes-on-gifts-to-unlock-digital-messages-or-playlists.html | low | low: Hallmark UK/Alibaba in top10 |
| 27 | birthday card with qr code video | create-tool | https://ideas.hallmark.com/articles/card-ideas/tips-and-tricks-for-personalizing-your-hallmark-video-greeting-card/ | very-low | moderate: Hallmark product pages |
| 28 | group birthday card online | create-tool | https://www.kudoboard.com/?p=36908 | mid | high: Kudoboard/Groupgreeting |
| 29 | group birthday card for coworker | create-tool | https://slack.com/marketplace/APEMRFP0V-huddlecard | low | moderate: Kudoboard |
| 30 | slack birthday card | create-tool | https://slack.com/marketplace/APEMRFP0V-huddlecard | low | moderate: Slack marketplace pages |
| 31 | virtual birthday card for remote employee | create-tool | https://birthdaybot.io/blog/how-to-celebrate-employee-birthdays-remotely-11-hr-tips-for-local-and-global-teams/ | very-low | low: vendor blogs only |
| 32 | birthday link to send someone | create-tool | https://giftsqr.com/en/blog/album-aniversario-giftsqr | very-low | low: no clear owner |
| 33 | online birthday surprise ideas | create-tool | https://memento.com/blog/online-birthday-surprise-ideas | low | low: small blogs |
| 34 | virtual birthday surprise ideas for boyfriend | create-tool | https://wwwstag.nelson-atkins.org/?p=6883 | low | low: spammy/staging pages in top10 |
| 35 | virtual birthday surprise for girlfriend | create-tool | https://memento.com/blog/online-birthday-surprise-ideas | low | low: thin pages |
| 36 | long distance birthday ideas | gift | https://lastingthedistance.com/long-distance-birthday-ideas/ | mid | moderate: MomJunction/Tribute |
| 37 | long distance birthday ideas for boyfriend | gift | https://www.momjunction.com/articles/long-distance-birthday-ideas_00653299/ | low | low: staging/spam pages rank |
| 38 | long distance birthday ideas for girlfriend | gift | https://wwwstag.nelson-atkins.org/?p=10817 | low | low: spam pages in top10 |
| 39 | long distance birthday surprise | create-tool | https://blog.tribute.co/long-distance-birthday-ideas | low | low: blogs, no brand |
| 40 | how to celebrate birthday long distance | informational | https://bdaycake.com/blogs/how-to-celebrate-a-birthday-long-distance.html | low | low: small blogs |
| 41 | how to make him feel special on his birthday long distance | informational | https://sentimentsexpress.com/blogs/news/how-to-make-him-feel-special-on-his-birthday-in-a-long-distance-relationship | low | low: Shopify blogs rank |
| 42 | how to make someone feel special on their birthday from far away | informational | https://blog.tribute.co/how-to-make-someone-feel-special-on-their-birthday | low | low: vendor blogs |
| 43 | long distance birthday wishes for boyfriend | informational | https://www.momjunction.com/articles/long-distance-birthday-wishes-for-him_00668138/ | low | moderate: MomJunction/AG |
| 44 | long distance birthday messages | informational | https://www.americangreetings.com/inspiration/what-to-write/birthday-messages-long-distance | low | moderate: American Greetings |
| 45 | long distance birthday gift for girlfriend | gift | https://www.teamblind.com/post/birthday-gift-for-long-distance-girlfriend-vsbxkhnm | low | moderate: Etsy/The Knot |
| 46 | birthday care package for long distance boyfriend | gift | https://lr.vern.cc/r/LongDistance/comments/195z6zj/long_distance_gift_help/ | low | low: forums in top10 |
| 47 | birthday gift ideas for someone far away | gift | https://blog.tribute.co/birthday-gift-ideas-for-someone-far-away | low | low: vendor blogs |
| 48 | virtual birthday party ideas for adults | informational | https://teambuilding.com/blog/virtual-birthday-party | low | moderate: stale 2020-21 articles |
| 49 | zoom birthday party games | informational | https://www.bustle.com/life/zoom-birthday-party-games | low | low: stale pandemic content |
| 50 | how to throw a virtual surprise party | informational | https://www.bustle.com/life/zoom-games-play-surprise-parties-virtual | low | low: stale 2020 titles |
| 51 | virtual birthday celebration ideas | informational | https://www.greenvelope.com/blog/?p=7152 | low | low: stale |
| 52 | how to celebrate a coworker's birthday remotely | informational | https://hive.com/blog/coworker-birthday-ideas/ | low | moderate: SaaS vendor blogs |
| 53 | remote employee birthday ideas | informational | https://hoppier.com/blog/how-to-celebrate-a-remote-employees-birthday | low | moderate: HR SaaS blogs |
| 54 | virtual birthday ideas for coworkers | informational | https://compt.io/blog/ways-to-celebrate-employee-birthdays-remotely/ | low | moderate: SaaS blogs |
| 55 | what to write in a coworker's birthday card | informational | https://papier.com/thefold/articles/what-to-write-in-an-office-birthday-card | mid | moderate: Papier/Hallmark |
| 56 | funny birthday messages for coworkers | informational | https://lovingecards.com/blog/funny-birthday-wishes-for-coworkers | mid | moderate: Adobe/AOL |
| 57 | birthday wishes for coworker | informational | https://www.adobe.com/express/discover/wishes/birthday/coworker | high | high: Adobe/AOL/Hallmark |
| 58 | short birthday wishes for coworker | informational | https://ecardwidget.com/birthday-wishes-for-coworkers/ | mid | moderate: Adobe/ClickUp |
| 59 | birthday message for boss | informational | https://www.thortful.com/blog/birthday-messages-for-colleagues/ | mid | moderate: listicles |
| 60 | what to write in a birthday card for someone you don't know well | informational | https://work.chron.com/things-say-coworkers-birthday-cards-22943.html | low | low: forums/Chron |
| 61 | what to say to someone on their birthday when you're not close | informational | https://adobe.com/express/discover/wishes/birthday/simple | low | low: no exact-match page |
| 62 | what to write in a birthday card | informational | https://www.grammarly.com/blog/writing-tips/birthday-card/ | high | high: Hallmark/Grammarly |
| 63 | what to write in a birthday card that doesn't sound generic | informational | https://www.vidday.com/post/what-to-write-in-a-birthday-card-that-doesn-t-sound-generic | very-low | low: vendor blog only |
| 64 | what to write in a birthday card for boyfriend | informational | https://www.bustle.com/wellness/what-to-write-in-a-birthday-card-for-a-friend-parent-or-partner | mid | moderate: Bustle/The Knot |
| 65 | what to write in a birthday card for girlfriend | informational | https://www.bustle.com/wellness/what-to-write-in-a-birthday-card-for-a-friend-parent-or-partner | mid | moderate: Bustle/The Knot |
| 66 | what to write in a milestone birthday card | informational | https://papier.com/cards/what-to-write-in-a-milestone-birthday-card | low | moderate: Papier/Hallmark |
| 67 | how to write a birthday card | informational | https://goodmenproject.com/featured-content/exactly-what-to-write-on-a-birthday-card/ | mid | moderate: Grammarly/Hallmark |
| 68 | birthday message for someone you just started dating | informational | https://www.theknot.com/content/birthday-wishes-for-boyfriend | low | low: no exact-match page |
| 69 | birthday text for someone you're talking to | informational | https://www.elitedaily.com/p/11-birthday-text-ideas-for-your-boyfriend-girlfriend-that-arent-super-mushy-gushy-13198018 | low | low: Elite Daily, old |
| 70 | birthday text for boyfriend not cheesy | informational | https://www.elitedaily.com/p/11-birthday-text-ideas-for-your-boyfriend-girlfriend-that-arent-super-mushy-gushy-13198018 | low | low: stale |
| 71 | birthday wishes for boyfriend | informational | https://www.theknot.com/content/birthday-wishes-for-boyfriend | very-high | high: The Knot/AOL/Adobe |
| 72 | birthday wishes for girlfriend | informational | https://www.theknot.com/content/birthday-wishes-for-girlfriend | very-high | high: The Knot/AOL |
| 73 | romantic birthday wishes for girlfriend | informational | https://www.aol.com/100-romantic-birthday-wishes-girlfriend-193100560.html | high | high: AOL/WomansDay syndication |
| 74 | romantic birthday messages for lover | informational | https://www.momjunction.com/articles/romantic-birthday-wishes-quotes-messages-for-lover_00789455/ | mid | moderate: MomJunction |
| 75 | birthday wishes for husband | informational | https://theknot.com/content/birthday-wishes-for-husband | very-high | high: The Knot/AOL |
| 76 | birthday wishes for wife | informational | https://www.marriage.com/advice/relationship/birthday-wishes-for-wife/ | very-high | high: AOL/marriage.com |
| 77 | birthday wishes for fiance | informational | https://theknot.com/content/birthday-wishes-for-fiance | mid | moderate: The Knot |
| 78 | happy birthday to my love message | informational | https://www.zikoko.com/ships/happy-birthday-to-my-love/ | high | moderate: mixed small sites |
| 79 | happy birthday paragraphs for boyfriend | informational | https://www.aol.com/lifestyle/75-happy-birthday-paragraphs-help-210500089.html | mid | moderate: AOL |
| 80 | birthday paragraph for girlfriend long | informational | https://www.aol.com/lifestyle/75-happy-birthday-paragraphs-help-210500089.html | mid | moderate: AOL/spam |
| 81 | birthday paragraph for best friend | informational | https://www.yourtango.com/node/334891 | mid | low: spam domains in top10 |
| 82 | birthday letter to best friend | informational | https://www.momjunction.com/articles/birthday-letter-to-best-friend_00757288/ | low | moderate: MomJunction |
| 83 | birthday wishes for best friend | informational | https://www.aol.com/lifestyle/b-day-wish-ideas-bestie-201500225.html | very-high | high: AOL/Cosmo |
| 84 | happy birthday wishes for friend | informational | https://www.capcut.com/resource/150-happy-birthday-friend-wishes-messages-for-2025 | very-high | high: big publishers |
| 85 | birthday captions for best friend instagram | informational | https://www.flick.social/captions/birthday-captions-for-best-friend-instagram | high | moderate: flick.social/AOL |
| 86 | happy birthday instagram story captions for friends | informational | https://www.flick.social/captions/happy-birthday-instagram-story-captions-for-friends | low | low: flick.social only |
| 87 | birthday captions for instagram | informational | https://picsart.com/blog/birthday-captions-for-instagram/ | high | high: Picsart/AOL/Later |
| 88 | birthday captions for myself | informational | https://growthscribe.com/birthday-captions/ | high | moderate: caption sites |
| 89 | birthday captions for boyfriend instagram | informational | https://theknot.com/content/birthday-captions | mid | moderate: The Knot |
| 90 | birthday captions for girlfriend instagram | informational | https://theknot.com/content/birthday-captions | mid | moderate: The Knot |
| 91 | 21st birthday captions | informational | https://www.fotor.com/blog/21st-birthday-captions/ | high | moderate: caption sites |
| 92 | funny 21st birthday captions | informational | https://www.flick.social/captions/21st-instagram-captions-funny | mid | low: flick.social pages |
| 93 | 21st birthday quotes for myself | informational | https://www.flick.social/captions/instagram-captions-21st-birthday-quotes-for-myself | low | low: caption farms |
| 94 | 30th birthday captions | informational | https://schedpilot.com/birthday-captions-for-instagram/ | mid | moderate: caption sites |
| 95 | 18th birthday captions | informational | https://schedpilot.com/birthday-captions-for-instagram/ | mid | moderate: caption sites |
| 96 | 40th birthday captions | informational | https://schedpilot.com/birthday-captions-for-instagram/ | mid | moderate |
| 97 | 50th birthday captions | informational | https://schedpilot.com/birthday-captions-for-instagram/ | low | moderate |
| 98 | birthday captions 2027 | informational | https://growthscribe.com/birthday-captions/ | low | low: year-stamped pages turn over |
| 99 | short birthday wishes | informational | https://urbanstems.com/blog/guide/best-short-birthday-messages | high | high: big publishers |
| 100 | simple birthday wishes | informational | https://adobe.com/express/discover/wishes/birthday/simple | mid | moderate: Adobe |
| 101 | heartfelt birthday messages | informational | https://www.calm.com/blog/birthday-wishes | mid | moderate: Calm/AOL |
| 102 | happy heavenly birthday mom | informational | https://www.dignitybereavementsupport.com/happy-birthday-in-heaven/mom | high | moderate: niche grief sites |
| 103 | happy heavenly birthday dad | informational | https://www.thortful.com/blog/happy-heavenly-birthday-wishes/ | high | moderate: niche sites |
| 104 | happy birthday in heaven messages | informational | https://www.pinkvilla.com/lifestyle/relationships/heavenly-birthday-wishes-1223496 | high | moderate: Pinkvilla/CapCut |
| 105 | first birthday in heaven message | informational | https://www.lovetoknow.com/life/grief-loss/how-say-happy-birthday-after-death-family | low | low: few exact pages |
| 106 | what to say on a birthday after a loss | informational | https://cfmf.substack.com/p/when-happy-birthday-doesnt-feel-right | low | low: Substack ranks |
| 107 | digital memorial birthday tribute page | create-tool | https://www.capcut.com/resource/100-heartfelt-happy-heavenly-birthday-wishes-messages-for-2025 | very-low | low: no owner |
| 108 | should i text my ex happy birthday | informational | https://www.aol.com/lifestyle/text-ex-happy-birthday-relationship-202600567.html | mid | moderate: AOL/YourTango |
| 109 | happy birthday text to ex | informational | https://www.elitedaily.com/p/21-birthday-texts-to-send-your-ex-if-youre-on-good-terms-45582108 | low | moderate: Elite Daily |
| 110 | birthday message for mom from daughter | informational | https://www.adobe.com/express/discover/messages/birthday/mother | high | high: Adobe/AOL |
| 111 | birthday wishes for grandchild far away | informational | https://www.lovepop.com/blogs/pop-up-cards/how-to-celebrate-a-grandchilds-birthday-from-afar | low | low: Lovepop blog |
| 112 | how to celebrate grandchild birthday from afar | informational | https://www.lovepop.com/blogs/pop-up-cards/how-to-celebrate-a-grandchilds-birthday-from-afar | low | low: one brand blog |
| 113 | long distance best friend birthday ideas | gift | https://elitedaily.com/life/gifts-to-send-long-distance-bff-birthday/1829809/ | low | low: stale Elite Daily |
| 114 | last minute birthday ideas | gift | https://www.elitedaily.com/p/13-last-minute-birthday-date-ideas-that-are-still-super-special-21806684 | mid | moderate: listicles |
| 115 | last minute birthday gift ideas | gift | https://blog.tribute.co/last-minute-birthday-gift-ideas | high | high: retailers + publishers |
| 116 | last minute digital birthday gifts | gift | https://www.idropnews.com/news/no-time-to-spare-here-are-5-digital-birthday-gifts-you-can-send-instantly/125871 | low | low: stale tech blogs |
| 117 | birthday gifts you can send online instantly | gift | https://thedailybeast.com/gifts-you-can-send-by-email | low | moderate: Daily Beast/Yahoo |
| 118 | virtual birthday gift ideas | gift | https://www.yahoo.com/lifestyle/16-virtual-gift-ideas-creative-183400491.html | mid | moderate: Yahoo/Thankbox |
| 119 | forgot boyfriend's birthday what to do | informational | https://inspirepearls.com/blogs/boyfriend/what-to-do-if-you-forgot-your-boyfriends-birthday | low | low: Shopify blogs/Teamblind |
| 120 | forgot girlfriend's birthday how to make it up | informational | https://www.teamblind.com/post/forgot-my-gfs-birthday-m4wcuwer | low | low: forums in top10 |
| 121 | belated birthday surprise ideas | create-tool | https://bouqs.com/blog/gifts-for-forgotten-birthday/ | low | low: florist blogs |
| 122 | belated birthday wishes for boyfriend | informational | https://bouqs.com/blog/gifts-for-forgotten-birthday/ | low | moderate: listicles |
| 123 | birthday video montage maker | create-tool | https://veed.io/create/birthday-video-maker/birthday-video-montage-maker | mid | high: Canva/VEED/Animoto |
| 124 | group birthday video from friends | create-tool | https://www.folksee.com/blog/create-a-memorable-group-birthday-video--free-to-start | low | moderate: VidDay/Tribute |
| 125 | free group video birthday message | create-tool | https://www.makeuseof.com/free-apps-to-make-custom-videos-send-fun-video-greetings/ | low | moderate: VidDay/Tribute |
| 126 | birthday video for boyfriend | create-tool | https://flexclip.com/create/boyfriend-birthday-video.html | low | moderate: FlexClip/CapCut |
| 127 | birthday video template for girlfriend | create-tool | https://pippit.capcut.com/templates/birthday-template-for-life-partner | low | moderate: CapCut |
| 128 | open when letters for birthday | create-tool | https://www.chroniclebooks.com/products/letters-to-open-on-your-birthday | low | low: Chronicle/Etsy only |
| 129 | digital open when letters | create-tool | https://www.berries.com/blog/open-when-letters | very-low | low: no digital product ranks |
| 130 | open when letters ideas | informational | https://dateyourspouse.com/open-when-letters/ | mid | moderate: Berries/blogs |
| 131 | birthday scavenger hunt online for boyfriend | create-tool | https://www.momjunction.com/articles/long-distance-birthday-ideas_00653299/ | very-low | low: no owner |
| 132 | virtual birthday scavenger hunt | create-tool | https://www.bustle.com/life/zoom-birthday-party-games | low | low: stale |
| 133 | 30th birthday surprise ideas for wife | gift | https://www.momjunction.com/articles/romantic-ways-to-give-birthday-surprise-to-your-wife_00407886 | low | moderate: The Knot/marriage.com |
| 134 | 30th birthday ideas for her | gift | https://www.greenvelope.com/blog/?p=13809 | mid | moderate: Greenvelope/Adobe |
| 135 | 30th birthday ideas for husband | gift | https://www.takeachef.com/blog/30th-birthday-husband-ideas | mid | moderate |
| 136 | birthday surprise for wife at home | gift | https://www.scarymommy.com/fun-birthday-ideas-for-wife/ | low | moderate: Scary Mommy/marriage.com |
| 137 | last minute birthday gifts for wife | gift | https://www.marriage.com/advice/gift-ideas/last-minute-birthday-gifts-for-your-wife/ | low | moderate: marriage.com |
| 138 | how to surprise your boyfriend on his birthday | gift | https://www.marriage.com/advice/relationship/how-to-surprise-my-boyfriend/ | mid | moderate: marriage.com/dev.to spam |
| 139 | unique birthday surprise ideas for boyfriend | gift | https://dev.to/bros_warner_d77ccec342c18/what-are-unique-birthday-surprise-ideas-for-my-boyfriend-3j3d | low | low: dev.to spam ranks |
| 140 | scheduled birthday calls surprise | create-tool | https://sports.yahoo.com/tiktoker-secretly-schedules-boyfriends-friends-160422290.html | very-low | low: viral news only |
| 141 | birthday surprise for boyfriend who thinks everyone forgot | gift | https://www.aol.com/woman-boyfriend-thought-everybody-forgot-201120469.html | very-low | low: news only |
| 142 | surprise flight long distance birthday | gift | https://dailydot.com/the-best-birthday-gift-imaginable-womans-1400-surprise-flight-to-see-her-long-distance-boyfriend-has-reddit-emotional | very-low | low: news only |
| 143 | sweet birthday surprise ideas for girlfriend | gift | https://www.adobe.com/in/express/discover/wishes/birthday/girlfriend | mid | moderate: listicles |
| 144 | birthday wishes from far away | informational | https://www.bloomsybox.com/blog/posts/saying-happy-birthday-from-far-away | low | low: florist blogs |
| 145 | happy birthday from afar message | informational | https://www.americangreetings.com/inspiration/what-to-write/birthday-messages-long-distance | low | moderate: American Greetings |
| 146 | celebrate birthday when you can't be together | informational | https://ideas.hallmark.com/articles/care-and-concern-ideas/how-to-celebrate-birthdays-holidays-and-special-occasions-when-you-cant-be-together/ | low | moderate: Hallmark ideas |
| 147 | how to make a birthday card online with photos | create-tool | https://www.fotor.com/design/card/birthday | mid | high: Canva/Adobe/Fotor |
| 148 | friendship website for best friend birthday | create-tool | https://lovepanda.com.br/blog/how-to-create-friendship-website | very-low | low: indie tools |

Counts by intent: create-tool 46, informational 76, gift 22, commercial 4 (148 total).
Counts by EST volume: very-high 6, high 16, mid 33, low 75, very-low 18.

## Top 15 pain points (Reddit, social, forums and write-ups of them)

1. **Overseas partner and the shipping deadline.** An r/LongDistance poster asks for help with a birthday care package for an overseas boyfriend. Physical gifts are slow and uncertain across borders. https://lr.vern.cc/r/LongDistance/comments/195z6zj/long_distance_gift_help/
2. **Forgot a partner's birthday and needs a same-day recovery.** Thread on Teamblind: https://www.teamblind.com/post/forgot-my-gfs-birthday-m4wcuwer. Shopify blogs rank for the same need: https://inspirepearls.com/blogs/boyfriend/what-to-do-if-you-forgot-your-boyfriends-birthday
3. **No idea what to give a long-distance girlfriend.** Asked anonymously on Teamblind: https://www.teamblind.com/post/birthday-gift-for-long-distance-girlfriend-vsbxkhnm
4. **People hand-code birthday websites because no simple tool exists.** A developer's repo is pitched as "Stop writing cards or posting content on social media to say Happy Birthday!": https://www.github.com/amoossssss/birthday_webpage. Similar: https://github.com/itsmarmot/hbd
5. **Non-coders are told to prompt ChatGPT or Claude for a single-file HTML birthday page.** A heavy workaround, and a strong create-tool signal. https://hostsmith.net/blog/birthday-website/
6. **"Free" ecard sites come with limits.** Comparison guides list watermarks, paid tiers and subscriptions for Hallmark and American Greetings. https://savingsgrove.com/blogs/guides/free-birthday-ecards , https://moneypantry.com/free-birthday-ecards/
7. **Group-video tools are "free to start", then paid.** https://www.makeuseof.com/free-apps-to-make-custom-videos-send-fun-video-greetings/ , https://www.folksee.com/blog/create-a-memorable-group-birthday-video--free-to-start
8. **Remote teams need a birthday card that lives in Slack and lands in the person's DM.** https://slack.com/marketplace/APEMRFP0V-huddlecard
9. **Generic card text feels like autopilot.** A page ranks on exactly this fear. https://www.vidday.com/post/what-to-write-in-a-birthday-card-that-doesn-t-sound-generic
10. **Big gestures go viral, and people want something emotional on a smaller budget.** The $1,400 surprise flight story from Reddit: https://dailydot.com/the-best-birthday-gift-imaginable-womans-1400-surprise-flight-to-see-her-long-distance-boyfriend-has-reddit-emotional
11. **"Everyone forgot my birthday" loneliness.** A viral TikTok surprise party: https://www.aol.com/woman-boyfriend-thought-everybody-forgot-201120469.html. The TikTok scheduled-calls trick: https://sports.yahoo.com/tiktoker-secretly-schedules-boyfriends-friends-160422290.html
12. **Indie makers keep launching private partner memory websites,** which validates demand. https://www.producthunt.com/p/gift4you , https://www.producthunt.com/products/doiloveyu-com/launches
13. **Open-when birthday letters exist only in print.** No digital version showed up in the results. https://www.chroniclebooks.com/products/letters-to-open-on-your-birthday
14. **Grief birthdays: "Happy birthday" doesn't feel right.** People need wording for heavenly or after-loss birthdays. https://cfmf.substack.com/p/when-happy-birthday-doesnt-feel-right , https://www.lovetoknow.com/life/grief-loss/how-say-happy-birthday-after-death-family
15. **Unsure what to say when newly dating, or to an ex.** Tone anxiety. https://www.elitedaily.com/p/21-birthday-texts-to-send-your-ex-if-youre-on-good-terms-45582108 , https://www.theknot.com/content/birthday-wishes-for-boyfriend

## SERP log (WebSearch result sets used as a SERP proxy, 2026-12-26)

| # | query | top domains and page types | weak signals | big brand dominance? |
|---|---|---|---|---|
| 1 | how to make a birthday website for someone | github.com (repo), codepal.ai (AI code chats), framer (template), replit (builder), nicepage, fiverr gig, hostsmith blog, mobirise | GitHub repos, codepal query pages, Fiverr gig; no editorial guide | No. Wide open |
| 2 | virtual birthday card with photos and music free | vimeo create, paperlesspost card pages, adobe express template, Chrome Web Store listing, flexclip, animoto, kudoboard, fotor, greenvelope | Chrome extension review page | Partly. Adobe/Vimeo/Paperless Post/Kudoboard tool pages |
| 3 | last minute birthday gift ideas digital instant | t-mobile blog, time.com 2022, tomsguide, tribute blog, yahoo, rollingstone, idropnews, daily beast | Stale-year titles (2022, Christmas-focused) | No birthday-specific owner |
| 4 | birthday countdown page for girlfriend | github topics/repos, 101planners, jotform widget, adobe, App Store, omnicalculator, elfsight, justmeantforyou | GitHub, widgets, calculators; intent mismatch | No |
| 5 | how to celebrate a coworker birthday remotely | entrepreneur, namely, kudoboard, duke.edu 2021, gigwise, hive, flexispot, snacknation, hoppier, compt, nectar | 2021 pandemic pages | No. HR SaaS blogs |
| 6 | birthday message for someone you just started dating | theknot (bf/gf), adobe, jdate blog, aol, elitedaily (old), smartsmssolutions, bustle | No exact-match page; SMS-vendor page ranks | The Knot/AOL on generic pages only |
| 7 | what to say to someone on their birthday when you're not close | harristeeter, grammarly, adobe, yourtango, aol, substack, lovetoknow, calm, americangreetings | Grocery-store blog and Substack rank | No exact-match owner |
| 8 | 30th birthday surprise ideas for wife at home | theknot (gifts), takeachef, thriftyfun (forum), adobe, peerspace, scarymommy, marriage.com, momjunction, pinkvilla | thriftyfun forum; husband pages mis-ranked | Moderate. The Knot/marriage.com |
| 9 | virtual birthday surprise ideas for boyfriend online | wwwstag.nelson-atkins.org (spam staging), adobe, momjunction, theknot, dev.to spam post, memento, kudoboard, flexclip, marriage.com | Spam/staging domains, dev.to spam | No. Very weak SERP |
| 10 | funny birthday messages for coworker | adobe, capcut, aol, chron, thortful, grammarly, 1800flowers, clickup, ecardwidget, blavity, lovingecards | Mostly listicles | Adobe/AOL on top, but small sites still rank |
| 11 | happy heavenly birthday mom message | adobe (many locales), capcut, nelson-atkins staging spam, pinkvilla, dignitybereavementsupport, swifdoo, thortful | Spam staging pages, PDF-tool template pages | Adobe repeats but is weak on intent |
| 12 | should i text my ex happy birthday | aol (x2), elitedaily (x4), yourtango (x3), goodmenproject, culturemap 2012, kiwix wikihow mirror | 2012 page, wikiHow mirror | Publisher cluster, beatable with a fresh page |
| 13 | how to make someone feel special on their birthday from far away | 1800flowers, tribute, hallmark ideas, americangreetings, giftya, greenvelope, snacknation, fnp.ae, bloomsybox, bdaycake, lovepop, sentimentsexpress | Mostly brand blogs | Hallmark/AG present but no lock |
| 14 | birthday paragraph for best friend long | aol (many), adobe, yourtango, alzheimers.org.uk tag spam, fpabramo spam, momjunction, bigfinish spam | Parasite/spam pages on .org.uk/.br domains | AOL syndication. Spam shows weak quality |
| 15 | group video birthday message app free | App Store listings, makeuseof, folksee, biteable, tribute, canva, waldo, veed, vidday | App Store pages | VidDay/Tribute/Canva. Moderate-high |
| 16 | virtual birthday party ideas for adults zoom | teambuilding.com, bustle, catchmyparty, marieclaire "quarantine", springworks, thebash, elitedaily, yahoo, commonsensemedia | Stale 2020 "quarantine" titles | No. Stale, so refreshable |
| 17 | qr code birthday card video message | hallmark.co.uk product pages (many), target.com.au, hallmark ideas, cewe.co.uk, entrepreneur india, moonpig US | Mostly UK/AU product pages for a US query | Hallmark dominates product results, few guides |
| 18 | open when letters birthday digital | walmart, bookstores (Chronicle book), berries, fantabulosity, dateyourspouse, etsy, gumroad, paperlesspost | No digital product, only print books | No. Gap |
| 19 | 21st birthday captions instagram funny | aol, picsart, flick.social (x8 near-duplicate pages), elitedaily, fotor, growthscribe, iqhashtags, facetune | Caption-farm duplicates | Moderate. Caption farms beatable |

## Notes for the coordinator

- The best create-tool fits for /birthday-gf are rows 1-13, 26, 32-35, 39, 107, 121, 128-131 and 148. Their SERPs are full of GitHub repos, staging/spam domains and ProductHunt pages, which is the clearest low-KD signal in this run.
- High-volume head terms (rows 14, 16, 57, 62, 71-76, 83-84, 87, 99, 110) are owned by The Knot/AOL/Adobe/Hallmark. Treat them as cluster hubs, not quick wins.
- Year-stamped caption terms ("birthday captions 2027") turn over yearly and are cheap to target before January.
