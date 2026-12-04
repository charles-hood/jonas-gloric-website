# Jonas Gloric / Echoes of the Hollow Star Website

Official website for the science fiction novella 'Echoes of the Hollow Star' by Jonas Gloric.

## Website
Live at: https://jonasgloric.com

## Files
- Static HTML site with Tailwind CSS
- Chapter pages (chapter1.html through chapter10.html)
- Author bio page
- Book cover and chapter artwork

## Deployment
Hosted on DigitalOcean VPS at /var/www/jonas-gloric/

## Update Process
```bash
git push origin main
ssh -i ~/.ssh/reverse-proxy-key root@167.71.24.36 'cd /var/www/jonas-gloric && git pull'
```

## Landing page (since 2026-12-03)
`index.html` is the landing page for the short story *The Sovereign Ascendant*. It is generated, so do not edit it by hand:

```bash
"/Users/charles/Projects/writing/The Sovereign Ascendant/web/build_web.sh" excerpt   # opening scene plus "coming soon"
"/Users/charles/Projects/writing/The Sovereign Ascendant/web/build_web.sh"           # full story (what is live since 2026-12-03)
```

The page shell is `web/page_head.html` and `web/page_tail.html` in that folder; the story text comes from `The_Sovereign_Ascendant.md`. To add a Kindle link later, put it in `web/page_tail.html` and rebuild.

The old home page for *Echoes of the Hollow Star* is now `echoes-of-the-hollow-star.html`. `generate_chapters.py`, `generate_serial.py` and `index_template.html` date from the Echoes serial and would overwrite `index.html` with the old Echoes home page if run.

The free reader edition (`the-sovereign-ascendant.epub` and `.pdf`, linked under the story) is built by `ARC/build_reader.sh` in the same writing folder, into its `Reader Edition/` folder; copy the two files here after a rebuild.

The landing page's "Hear the story" section plays the audiobook from YouTube on click (nothing loads from YouTube before that). The video id is in `web/page_head.html` in the writing folder, on the `data-yt` attribute. The march section below it is the MP3 player only.
