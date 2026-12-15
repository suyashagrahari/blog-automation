#!/bin/zsh
# New Year 2028 autocomplete harvest (client=firefox, serial per market). Markets: US, UK, CA, AU, IE, DE (hl=en).
cd /Users/admin/Desktop/Suyash/gifts/blog-automation/content/keywords/2026-12-15-new-year-2028
SEEDS=("new year" "new years" "happy new year" "new year wishes" "new year messages" "new year quotes" "new year captions" "new year resolutions" "new years eve" "new years eve ideas" "new year party" "new year 2028" "new year card" "new year greetings" "new year goals" "new year for boyfriend" "new year for girlfriend" "new years eve date ideas" "new year countdown" "new year traditions" "new year letter")
for g in us gb ca au ie de; do node suggest-ff.mjs ac-$g $g "${SEEDS[@]}" > ac-$g.log 2>&1; echo "$g $(tail -1 ac-$g.log)"; done; echo ALLDONE
