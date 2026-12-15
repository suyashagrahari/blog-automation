#!/bin/zsh
# Christmas 2027 autocomplete harvest (client=firefox, serial per market). Markets: US, UK, CA, AU, IE, DE (hl=en).
cd /Users/admin/Desktop/Suyash/gifts/blog-automation/content/keywords/2026-12-15-christmas-2027
SEEDS=("christmas" "merry christmas" "xmas" "christmas wishes" "christmas messages" "christmas quotes" "christmas captions" "christmas card" "christmas card messages" "christmas gift ideas" "christmas gifts for" "christmas ideas" "christmas party" "christmas games" "christmas activities" "christmas eve" "christmas 2027" "christmas for boyfriend" "christmas for girlfriend" "christmas date ideas" "christmas puns" "christmas jokes" "christmas letter" "christmas traditions" "christmas long distance")
for g in us gb ca au ie de; do node suggest-ff.mjs ac-$g $g "${SEEDS[@]}" > ac-$g.log 2>&1; echo "$g $(tail -1 ac-$g.log)"; done; echo ALLDONE
