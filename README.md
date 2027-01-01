# noor-policy

The privacy policy and the terms of use of Noor: https://mrnimebot1452.github.io/noor-policy/

- `en/` holds the same five pages in English, for people who search in English; `sitemap.xml` lists all ten. Both are built. `google*.html` proves to Google whose site this is and has to stay.
- Five pages: the front page, `privacy/`, `terms/`, `faq/`, `contact/`. Their `index.html` files are built. Change the words in `src/content.py`, the drawings in `src/art.py`, a page in `src/<page>.html` or the frame in `src/layout.html`, then run `python3 src/build.py`.
- `python3 src/build.py ../noor` also writes `lib/core/policy_texts.dart` for the admin panel of the apps. Copy it to noor-pc too.
- What the admin changes in the app (texts and contact links) is kept in `app_settings`, key `policy`, and laid over the page by `site.js`. Without a list of its own the page shows the links of the developer page, Telegram first.
- `privacy/#privacy-place` or `faq/#faq-paid` open that card. The apps open the front page with `#privacy` or `#terms`; `site.js` sends those old addresses on to the right page, so keep that. `?lang=en` opens in English; `?move=1` plays the movement even where animations are switched off and is remembered on that device (`?move=0` forgets it).
