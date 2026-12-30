# konversacio – brand kit

The brand of **konversacio** – one address for every conversation. A [falkOSS](https://falkoss.org) project.

- **Mark:** an @ that is a speech bubble, with the k of the wordmark in place of the a; the k's leg runs into the
  ring. Read the other way, an arrow comes around in a curve and arrives at a line.
- **Wordmark:** Rubik Bold (`fonts/`, SIL OFL 1.1) as outlines, always lowercase, its "io" in the accent.
- **Colours:** near-black `#0D1117`, paper `#E6EDF3`, ink `#14202B`, and one accent: rosé `#FFA3C7`, on light `#B23A73`.
- **Small:** for 16–48 px the same mark with heavier lines.

Everything here is generated: edit `generate.py` (the drawing) – `brandkit.py` (the export) stays as it is – then run it;
it needs `rsvg-convert` and `uharfbuzz`:

```sh
nix shell --impure --expr 'with import (builtins.getFlake "nixpkgs") {}; [ librsvg (python3.withPackages (p: [ p.uharfbuzz ])) ]' \
  -c python3 generate.py
```

It writes `svg/`, `png/` and `web/`.

| Use | File |
|---|---|
| GitHub organisation avatar | `png/social/github-avatar-500.png` |
| GitHub social preview, link previews | `png/social/konversacio-social-1280x640.png` |
| Website head (copy to the website) | `web/` – favicon.svg (follows light/dark), favicon.ico, apple-touch-icon.png, icon-192/512.png, social.png, site.webmanifest |
| Headers, documents, profile | `svg/konversacio-lockup-on-dark.svg`, `-on-light.svg` (PNG: `png/lockup/`) |
| Wordmark alone | `svg/konversacio-wordmark-on-dark.svg`, `-on-light.svg` |
| Mark alone (transparent) | `svg/konversacio-mark-on-dark.svg`, `-on-light.svg`; one colour: `-black.svg`, `-white.svg` |
| App-like icon | `png/icon/` (rounded), `png/icon-square/` (edge to edge), `png/icon-small/` (16–48 px) |

## Where it is used

This repository is the brand's one source; the others carry copies of what they show and are updated by copying,
never edited there:

| Repository | Copies |
|---|---|
| `konversacio/website` | `web/`, the lockup and mark on dark (`assets/`) |
| `konversacio/.github` | the lockups in the organisation profile |
| `konversacio/whitepaper` | the lockup on light in `template/assets/` |
| `konversacio/konversacio` | `web/favicon.*` and the lockup on dark in `docs/assets/`; `web/favicon.svg` in the web app's `web/public/` (if there is one) |

## Rules

- The name is always lowercase.
- One accent; no gradients, glow or shadows.
- Fonts are never loaded from a font service.

## Licences and rights

| Files | Licence |
|---|---|
| `generate.py`, `brandkit.py`, this README | [MIT](LICENSES/MIT.txt) |
| the font: `fonts/` | [SIL OFL 1.1](LICENSES/OFL-1.1.txt) |
| the artwork: `svg/`, `png/`, `web/` | [CC BY-ND 4.0](LICENSES/CC-BY-ND-4.0.txt) |

The artwork may be copied and passed on – also in apps distributed through app stores and in other software – as it
is and naming falkOSS; changed versions may not be passed on. The licence covers the artwork's copyright, not the
name: konversacio's name and brand belong to falkOSS – Falcon Lake Open Source Software gUG (haftungsbeschränkt) i. G., the publisher of konversacio. They may be used to refer to konversacio,
not for other products or in a way that suggests endorsement. **OPEN**: trademark search and registration, and a
review of these terms by someone who knows the law.
