# LewisCloud website

Plain HTML, CSS and a small script. No framework and nothing to install.

- `src/` holds the page text, styles and drawings. Edit these.
- `site/` holds the finished pages. Don't edit these by hand.

After an edit, run `python3 src/build.py` and commit both folders.

Hosting: Cloudflare Pages runs `npm run build` and serves the `dist` folder.
