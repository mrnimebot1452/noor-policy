# noor-policy

The privacy policy and the terms of use of Noor: https://mrnimebot1452.github.io/noor-policy/

- `index.html` is built. Change the words in `src/content.py`, the drawings in `src/art.py` or the frame in `src/page.html`, then run `python3 src/build.py`.
- `python3 src/build.py ../noor` also writes `lib/core/policy_texts.dart` for the admin panel of the apps. Copy it to noor-pc too.
- What the admin changes in the app (texts and contact links) is kept in `app_settings`, key `policy`, and laid over the page by `site.js`. Without a list of its own the page shows the links of the developer page, Telegram first.
- `#privacy`, `#terms`, or the id of a card such as `#privacy-place` open that part; `?lang=en` opens it in English; `?move=1` plays the movement even where animations are switched off.
