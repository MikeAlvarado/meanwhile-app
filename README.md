# Meanwhile, the website

The page of Meanwhile, an iPhone app: https://mikealvarado.github.io/meanwhile-app/

`build.py` writes `docs/`, which GitHub Pages serves, from its own words and from the privacy policy, the support
page and the accessibility page of the app:

    python3 build.py <folder of the app>

No framework, no trackers and nothing from other sites. The font is Mona Sans, under the license next to it.

The first screen follows the scroll with `animation-timeline`, and a few lines of `site.js` do the same where a browser
does not have it. The iPhone in the second part is made of the pieces of the app, and only moves and fades them. The
shapes of the icons of other apps come from Simple Icons (CC0). Their names and icons belong to their owners.
