# template-spec — the ONLY source for what the Christmas templates do (from lib/seo-data.ts on the production client branch, 16 Dec 2026)
All three are editable, sent as one private link, opened in a browser. Paid templates: never say free, never state a price.
Who it is for: Normal and Premium have partner / best friend / family / kids modes. Ultra is written for a partner.
Template full names: **Christmas** (/christmas) · **Christmas ✦ Premium — The Cosy Christmas House** (/christmas-premium) · **Christmas ✦ Ultra — Our Christmas Sky** (/christmas-ultra).
Normal holds up to 3 photos, Premium 8, Ultra 12. The copy below says "Friday, 25 December 2026": posts target 2027 = Saturday.

### christmas
  christmas: {
    title: "Interactive Christmas Card with Photos & Music",
    description:
      "Send a Christmas card they can play: crack a North Pole wax seal, light their tree, catch presents full of Nice List reasons and read your letter under the star.",
    category: "Festival",
    emoji: "🎄",

    

    faqs: [
      {
        question: "How do I send an interactive Christmas card?",
        answer:
          "Open the Merry Christmas template, press Create and add their name and yours, three to five reasons they're on your Nice List, up to three photos and a letter — or describe the two of you in a few lines and let the AI write it. Press Save to preview, then Publish and send the private link on WhatsApp, Instagram or by text. It opens in any phone or laptop browser with no app and no account.",
      },
      {
        question: "What happens when they open it?",
        answer:
          "They press and hold the wax seal on a North Pole envelope, watch a paper-cut tree grow, and hold the plug to light it until the star ignites and their name glows. They tap the tree to play Jingle Bells, catch falling presents that each open a reason they're on your Nice List, pull the ribbons off presents to find your photos, then read your letter and place the star on top. It ends with a Certificate of Niceness they can save.",
      },
      {
        question: "Can they switch between day and night?",
        answer:
          "Yes. Every page has a Snowy Day and a Silent Night look, and a sun-and-moon switch at the top flips the whole scene. You choose which one they see first (or Auto, which shows Silent Night after 6 pm their time); they can flip it any time.",
      },
      {
        question: "Can the letter come from Santa?",
        answer:
          "Yes. Choose “From Santa” and your words appear on North Pole letterhead, signed by Santa with a little P.S. from an elf, which works well for children and for a playful note to friends or family.",
      },
      {
        question: "Can I send it to a best friend, family or a child?",
        answer:
          "Yes. Pick who it is for — your person, a bestie, family or a little one — and the tree tag, the Nice List title and the ending change with it. Family mode uses larger text, and only the romantic version asks “Will you be my Christmas?” with a No button that runs away.",
      },
      {
        question: "When should I send it?",
        answer:
          "Christmas is on Friday, 25 December 2026. Midnight going into the 25th or Christmas Eve evening are lovely moments; for a long-distance partner, open it together on a video call. The page works on any date.",
      },
      {
        question: "Can I lock the page with a password or edit it later?",
        answer:
          "Yes to both. You can set an optional password when you publish, and you can edit and republish the page any time; the same link always shows the latest version.",
      },
    ],

    howTo: {
      name: "How to Send an Interactive Christmas Card",
      description: "Light up a Christmas tree for someone — their name in lights, your photos under the tree and your letter — and send it as a link.",
      totalTime: "PT5M",
      steps: [
        { name: "Open the Template", text: "Go to the Merry Christmas page on SubhSandesh and press Create." },
        { name: "Choose Who It's For", text: "Pick your person, a bestie, family or a little one; the copy and the ending follow the choice." },
        { name: "Write the Nice List", text: "Add three to five reasons they're on your Nice List and one cheeky naughty line for the lump of coal — or let the AI write them from a short story." },
        { name: "Add Photos and a Letter", text: "Upload up to three photos with a title and what happened, then write the letter they read under the tree." },
        { name: "Publish and Send", text: "Press Save to preview in Snowy Day and Silent Night, Publish, then send the private link — ideally at midnight on Christmas Eve." },
      ],
    },
### "christmas-premium"

  "christmas-premium": {
    title: "Christmas Surprise Website: The Cosy Christmas House",
    description:
      "Wipe the frost off a window, flip Snowy Day to Silent Night, open 8 photo baubles, build a snowman and read a candle-lit letter. Make yours in minutes.",
    category: "Festival",
    emoji: "🎄",
    
    faqs: [
      {
        question: "What happens when they open The Cosy Christmas House?",
        answer:
          "They wipe the frost off a little window with a finger and step inside; their first touch starts your song. They pull a light chain to switch the house between Snowy Day and Silent Night (the fire, the windows and the snow all follow), find their stocking on the mantel, hang your ornaments on the tree, then open up to 8 photo baubles that split in half to show each photo with its title and your few words. They roll and dress a snowman, shake a snow globe holding your photo, pull a Christmas cracker for a paper crown and a joke, and read your letter by candlelight with your wish list and your voice on an old radio. At the end there is a question, a sealed P.S. and a certificate they can save.",
      },
      {
        question: "Can I send it to family, a best friend or kids?",
        answer:
          "Yes. Choose partner, best friend, family or kids; the question and the certificate change with it, and the playful No button only appears for a partner. You can also have the letter signed by Santa for kids.",
      },
      ...premiumFaqs({
        day: "Christmas",
        twin: "Merry Christmas",
        keepsake: "Christmas certificate with their paper crown",
        voiceAt: "on an old radio beside the fire",
        yesEmail: true,
        photos: 8,
      }),
    ],
    howTo: premiumHowTo({
      photos: 8,
      name: "How to Make a Christmas Surprise Website",
      description: "Name the stockings, write the ornaments, the cracker joke and three wishes, add up to 8 photos with a title and a few words each, your letter, your voice and a song, and send it as a private link.",
      write: { name: "Fill the House", text: "Choose who it is for, name the house and the stockings, write six ornaments, a cracker joke, a snowman line, three wishes, the question and the letter — or let the AI write it from a few lines about the two of you." },
    }),
### "christmas-ultra"

  "christmas-ultra": {
    title: "Christmas Website for Your Partner: Our Christmas Sky",
    description:
      "Falling snow gathers into a Christmas tree of light hung with up to 12 of your photos, 12 advent doors, a music box, a letter by reindeer. Send one link.",
    category: "Festival",
    emoji: "🎄",
    
    faqs: [
      {
        question: "What is Our Christmas Sky?",
        answer:
          "Our Christmas Sky is a premium Christmas website you make on SubhSandesh and send as one private link. They catch the first snowflake with their name on it, then hold the sky and the falling snow gathers into a glowing Christmas tree with your photos hanging in it as polaroids. It goes on through twelve advent doors, a gingerbread to decorate, a music box to wind, a call from the North Pole, your letter's journey and the star on top.",
      },
      {
        question: "Can the advent doors open one a day?",
        answer:
          "Yes. Choose 'One a day from 14 December' and door 1 opens on 14 December at midnight in their own time zone, one more each night, with the last door on Christmas Day. Locked doors show how long is left. Or leave them all open to explore in one go.",
      },
      {
        question: "What can I put in it?",
        answer:
          "Both your names, up to 12 photos with a title and a description for each (six hang on the tree, six hide behind photo doors), up to 12 advent doors with a memory, a photo or a coupon, a wish for the shooting star, your street sign, a line piped on the gingerbread plate, the music box's carol and its engraving, a letter of up to 3,000 characters, a voice note of up to 60 seconds, a question and a sealed P.S.",
      },
      {
        question: "Can they reply?",
        answer:
          "Yes. At the end they can write back in the frost with a finger, wrap a gift back with a line inside, or type a reply. One reply reaches you by email and on your page. They can also save a poster of their tree.",
      },
      {
        question: "Does it work in the day and at night?",
        answer:
          "Yes. It has a Snowy Day look and a Silent Night look with the northern lights. It opens on night after 6 pm their time (or the look you choose), and they can flip it any time with the little pull-chain.",
      },
      {
        question: "Do I have to write everything myself?",
        answer:
          "No. Press Create, tell us a little about the two of you and the AI drafts the letter, the advent doors, the wish and the rest. You can change every word. Photos, music and the voice note are always your own.",
      },
    ],
    howTo: {
      name: "How to Make an Our Christmas Sky Website",
      description: "Turn your photos, twelve little memories, a letter and your voice into a Christmas sky they open on their phone.",
      totalTime: "PT10M",
      steps: [
        { name: "Open the Template", text: "Open Our Christmas Sky on SubhSandesh, press Create and type both your names." },
        { name: "Write It With AI or Yourself", text: "Tell us about the two of you and the AI drafts the doors, the wish and the letter, or write them yourself." },
        { name: "Add Photos", text: "Add up to 12 photos with a title and a description each; frame every one for the polaroid or the door." },
        { name: "Choose the Doors and the Music Box", text: "Pick all-open doors or one a day from 14 December, and the carol the music box plays." },
        { name: "Publish and Send", text: "Add a voice note, a password or an unlock time if you like, press Publish and send the link on WhatsApp." },
      ],
    },
