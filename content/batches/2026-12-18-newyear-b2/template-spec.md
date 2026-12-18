# template-spec — the ONLY source for what the New Year templates do
Sources: client `lib/seo-data.ts` and `app/(templates)/_newyear/*` + `_valentine/days/happy-new-year*.ts` on origin/main (last change 11 Dec 2026), read 18 Dec 2026.

## Rules for writers
- All three are editable, sent as one private link, opened in a phone or laptop browser with no app and no account. Optional password; can be edited and republished (the same link shows the latest version).
- Paid templates: **never say free, never state a price.**
- **Years:** the template copy below is written for New Year 2027 ("your 2026", "plans for 2027"). Your posts target **New Year's Eve Friday 31 Dec 2027 → New Year's Day Saturday 1 Jan 2028**. Describe the features WITHOUT naming a year ("the year you just had", "plans for the year ahead"). Never print "2026"/"2027" as template content.
- Full names (print each once near its link):
  - **Happy New Year — Midnight With You** → https://subhsandesh.in/happy-new-year
  - **Happy New Year ✦ Premium — Our Year, Our Next Year** (shown in the picker with the years) → https://subhsandesh.in/happy-new-year-premium . Call it "Happy New Year ✦ Premium".
  - **Happy New Year ✦ Ultra — Midnight, Together** → https://subhsandesh.in/happy-new-year-ultra

## Who each is for (verified in code)
- **All three tiers** have the same "Who's it for?" choice: *My person* (partner or spouse), *Someone special* (light, low-pressure; a crush), *My bestie*, *Family* (bigger, easy-to-read text and no champagne), *Anyone* (a friend, colleague or anyone). The words, stickers and ending follow the choice.
- **Ultra is built for someone FAR AWAY**: two countdown clocks when you are in different time zones. Its own description says "for a partner, friend or family far away". So: Ultra fits long-distance partners, friends abroad and family in another city or country; for someone in the same house it is the wrong pick and the post should say so.
- **Business/customer rows:** these are personal pages for one person. Do not suggest them as a mass customer mailing; say plainly they fit a personal note to one colleague or client you know.
- Built-in "greeting in their language" options: Hindi, Marathi, Punjabi, Urdu, Tamil, Telugu, Kannada, Malayalam, Bengali, Gujarati (or none). **No Spanish.** The Spanish row must not claim a Spanish built-in greeting; you can write your own Spanish words in the letter.

## Happy New Year — Midnight With You (/happy-new-year)
- Heart-locket countdown to 00:00 on 1 January **in the recipient's own time zone** ("Wait for midnight"); after midnight it always opens. Or "Open right away" with a short ceremonial countdown.
- A midnight moment; hearts they send into the sky; a jar of up to five little wishes; up to **3 photos** as polaroids, each with a title and what happened; three plans for the year ahead; a letter (one memory that closes the year, what it changed, one plan that opens the next). Light (Blush Eve) and dark (Rose Midnight) looks they can flip.
- You can write it yourself or describe your year in a few lines and let the AI write it. About 5 minutes to make.

## Happy New Year ✦ Premium (/happy-new-year-premium)
- A rose-gold invitation to midnight with a heart-locket countdown to their midnight; a heart that drops and opens at 00:00; their name in the stars / stars they connect; a sparkler heart they trace.
- Your year on a flip desk calendar with up to **8 photos** and one line per month; a "year, wrapped" story with a few stats; **5–9 plans** for next year, each on a lantern; a toast (drink choice: chai, coffee, mocktail, champagne or popper; champagne hidden on family pages); your letter and a **voice note**. About 10 minutes to make.

## Happy New Year ✦ Ultra — Midnight, Together (/happy-new-year-ultra)
- Your time zone is saved when you save the page. If you are in different time zones they see **two countdowns, theirs and yours**; if your midnight comes first, the page tells them it is already the new year for you and how long until it is for them. Same time zone = one clock.
- Two heart lockets for two cities; paper planes / hearts sent across the miles; their name in the sky at midnight; **twelve months** of the year with up to **12 photos** (one per month) with titles; a bingo card for the year ahead; up to **3 sealed letters**, each opening on a date later in the year (e.g. Valentine's Day, a birthday, an anniversary) and showing days left until then; voice notes; a toast. About 15 minutes to make.

## Honest wrong-choice cases (pick ones that fit your row)
- They are in the room with you at midnight: say it out loud, or a handwritten card; Ultra's two clocks add nothing.
- A group chat, a company-wide customer email, or a printed card for 40 people: these are one-person pages.
- Someone who dislikes screens or links (some older relatives): a phone call or paper card.
- You need it to arrive as a physical object.

## Original seo-data copy (for reference; years are 2026/2027 here)
  "happy-new-year": {
    title: "Interactive Happy New Year 2027 Card with a Midnight Countdown",
    description:
      "Be their first wish of 2027: a heart-locket countdown to their own midnight, a sweet midnight moment, a jar of little wishes, your 2026 in photos and a letter. For a partner, best friend, family or anyone.",
    category: "Festival",
    emoji: "💗",
    keywords: [
      "happy new year 2027 card",
      "interactive new year card",
      "new year countdown card online",
      "first wish of the new year",
      "new year wishes for girlfriend",
      "new year wishes for boyfriend",
      "long distance new year gift",
      "new year card with photos and music",
      "send new year wishes on whatsapp",
      "new year 2027 wishes for best friend",
    ],
    faqs: [
      {
        question: "How do I send an interactive New Year card?",
        answer:
          "Open the Happy New Year template, press Create, add their name and yours, up to three photos from 2026, three plans for 2027 and a letter — or describe your year in a few lines and let the AI write it. Press Save to preview, then Publish and send the private link.",
      },
      {
        question: "Does it really open at midnight?",
        answer:
          "Yes. Choose “Wait for midnight” and the page counts down to 00:00 on 1 January in their own time zone, wherever they are. After midnight it always opens. Choose “Open right away” to skip the wait with a short ceremonial countdown.",
      },
      {
        question: "Can they switch between day and night?",
        answer:
          "Yes. Every page has a Blush Eve and a Rose Midnight look, and the switch in the steps menu flips the whole page; the midnight moment itself always plays at night.",
      },
      {
        question: "Can I lock the page with a password or edit it later?",
        answer:
          "Yes to both. You can set an optional password when you publish, and you can edit and republish the page any time; the same link always shows the latest version.",
      },
    ],
    howTo: {
      name: "How to Send an Interactive New Year Card",
      description: "Be someone's first wish of 2027 with a countdown to their midnight, a midnight moment, your photos and a letter, sent as one link.",
      totalTime: "PT5M",
      steps: [
        { name: "Open the Template", text: "Go to the Happy New Year page on SubhSandesh and press Create." },
        { name: "Choose Who It's For", text: "Pick who it's for: your partner, a crush, a best friend, family or anyone; the stickers, the midnight moment and the words follow the choice." },
        { name: "Add Your 2026", text: "Upload up to three photos with a title and what happened, and write the little wishes that go in the wish jar." },
        { name: "Write the Letter", text: "One memory that closes 2026, what it changed, and one plan that opens 2027." },
        { name: "Publish and Send", text: "Press Save to preview, Publish, then send the link before midnight." },
      ],
    },
  },

  "happy-new-year-premium": {
    title: "Premium New Year 2027 Card: A Date at Midnight & Your Year in Photos",
    description:
      "Invite them to midnight: a heart that drops at 00:00, stars they connect, a sparkler heart, your 2026 on a flip calendar, lanterns for 2027, a toast and your voice.",
    category: "Festival",
    emoji: "🥂",
    keywords: [
      "premium new year card",
      "new year 2027 gift for couple",
      "cute new year card online",
      "new year year in review gift",
      "2026 wrapped for couples",
      "new year lanterns wishes",
      "new year card with voice message",
      "long distance new year surprise",
    ],
    faqs: [
      {
        question: "What is in the Premium New Year page?",
        answer:
          "A rose-gold invitation with a heart-locket countdown to their midnight, a heart that drops and opens at 00:00, stars they connect, a sparkler heart they trace, your 2026 on a flip desk calendar with up to eight photos, a “2026, wrapped” story, lanterns carrying your plans for 2027, a toast, your letter and a voice note.",
      },
      {
        question: "Does it open at their midnight?",
        answer:
          "Yes. It counts down to 00:00 on 1 January in their own time zone, and always opens after that. You can also choose to let it open right away.",
      },
      {
        question: "Can I lock the page with a password or edit it later?",
        answer:
          "Yes to both. You can set an optional password when you publish, and you can edit and republish the page any time; the same link always shows the latest version.",
      },
    ],
    howTo: {
      name: "How to Send a Premium New Year Page",
      description: "Look back on 2026 together and light up 2027, sent as one private link.",
      totalTime: "PT10M",
      steps: [
        { name: "Open the Template", text: "Go to the Premium New Year page on SubhSandesh and press Create." },
        { name: "Add Your Year", text: "Upload up to eight photos, one line per month and a few “2026, wrapped” stats." },
        { name: "Light the Lanterns", text: "Write five to nine plans for 2027; each one goes on a lantern." },
        { name: "Record Your Voice", text: "Write the letter and record a short voice note for the toast." },
        { name: "Publish and Send", text: "Preview it, Publish, then send the link before midnight." },
      ],
    },
  },

  "happy-new-year-ultra": {
    title: "Long-Distance New Year 2027 Gift: Two Midnights, One Sky",
    description:
      "Two heart lockets for two cities, paper planes across the miles, twelve months of 2026, 2027 bingo and letters that open later in 2027. For a partner, friend or family far away.",
    category: "Festival",
    emoji: "✨",
    keywords: [
      "long distance new year gift",
      "two time zones new year countdown",
      "new year gift for long distance girlfriend",
      "new year gift for long distance boyfriend",
      "open when letters 2027",
      "2027 bingo for couples",
      "twelve months of us",
      "new year gift for family abroad",
    ],
    faqs: [
      {
        question: "How do the two clocks work?",
        answer:
          "Your phone's time zone is saved when you save the page (or, failing that, worked out from the city you type). If you are in different time zones, they see two countdowns: their midnight and yours. If yours comes first, the page tells them it is already 2027 for you and how long until it is 2027 for them. In the same time zone it is one clock.",
      },
      {
        question: "What are the letters for later?",
        answer:
          "Up to three sealed letters, each with a date later in 2027 (Valentine's Day, a birthday, your anniversary). Until that date they show how many days are left; on the day they open.",
      },
      {
        question: "Can I lock the page with a password or edit it later?",
        answer:
          "Yes to both. You can set an optional password when you publish, and you can edit and republish the page any time; the same link always shows the latest version.",
      },
    ],
    howTo: {
      name: "How to Send a Long-Distance New Year Page",
      description: "Count down to two midnights and look back on twelve months together, sent as one private link.",
      totalTime: "PT15M",
      steps: [
        { name: "Open the Template", text: "Go to the Ultra New Year page on SubhSandesh and press Create." },
        { name: "Set Your City", text: "Your time zone is captured for the second clock; add your city name." },
        { name: "Add Twelve Months", text: "Upload up to twelve photos, one for each month of 2026, with a title and what happened." },
        { name: "Plan 2027", text: "Fill the 2027 bingo card and write up to three letters that open later in the year." },
        { name: "Publish and Send", text: "Preview it, Publish, then send the link before midnight." },
      ],
    },
  },
