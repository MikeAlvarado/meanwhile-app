# Meanwhile, the website

The page of Meanwhile, an iPhone app: https://mikealvarado.github.io/meanwhile-app/

`build.py` writes `docs/`, which GitHub Pages serves, from the components, from the words, and from the privacy policy,
the support page and the accessibility page of the app:

    python3 build.py <folder of the app>

- `components/` has one piece of the page in each name: its HTML in Python, and its styles and its script next to it.
  `build.py` says which ones each kind of page takes, and puts them together in one style sheet and one script.
- `words/` has everything the page says, in English and in Spanish, with one block for each component.
- `checks/` uses the page as people do, in a Chrome of its own: every section in eleven sizes, the whole page with the
  keyboard, and everything that can be touched. It takes about a minute:

      node checks/run.mjs

No framework, no packages, no trackers and nothing from other sites. The font is Mona Sans, under the license next to it.

The three ways of blocking are the pictures of the tutorial of the app. `components/ways.py` has their times and writes
what moves, so a change in the app is a change of a number there.

The first screen follows the scroll with `animation-timeline`, and a few lines of `scene.js` do the same where a browser
does not have it. The iPhones are made of the pieces of the app, and only move and fade them. One button stops
everything that moves by itself, and with Reduce Motion nothing moves at all. The shapes of the icons of other apps come
from Simple Icons (CC0). Their names and icons belong to their owners.
