# Friends with Friends

An unofficial Friends quiz for groups of 2 to 8. Live at https://friends-with-friends-e1649.web.app

- `friends-with-friends-site/`: the live game (page, Firebase settings, database rules)
- `friends-quiz/`: the earlier Claude artifact version
- `working-files/`: question lists and the scripts used to check them

Pull requests that change the site get a preview URL, and merging to `main` publishes the page to the live site (see `.github/workflows/`). Database rules are not published automatically.

To publish everything by hand, including the rules, run this from `friends-with-friends-site/`:

    npx firebase-tools deploy --only hosting,firestore:rules --project friends-with-friends-e1649

## Admin stats

`/admin` is a private stats page for the game's owner (not linked from the game). It reads every player profile, answer and question-open record and counts groups, players and completed challenges. Only the owner's Google account passes: the page and `firestore.rules` (`isAdmin`) both check the SHA-256 of the owner's email. Reading question-open times needs the rules in this repo to be published.

The game also sends Firebase Analytics events (`practice_started`, `challenge_started`, `challenge_completed`, `group_created`, `group_joined`). They only arrive once Google Analytics is turned on for the Firebase project.
