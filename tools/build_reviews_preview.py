#!/usr/bin/env python3
"""Builds drafts/reviews-preview.html: the home page with the draft client results section added.

The draft section holds placeholder reviews, so it lives outside the site folder and is never deployed.
Run this again after changing site/index.html or drafts/reviews-section.html.
"""
from pathlib import Path

root = Path(__file__).resolve().parent.parent
page = (root / 'site' / 'index.html').read_text()
section = (root / 'drafts' / 'reviews-section.html').read_text()

marker = '<section class="invest" id="investment"'
assert page.count(marker) == 1, 'investment section not found'
page = page.replace(marker, section + '\n' + marker)
# Load images, audio, and links from the real site folder, keep the preview out of search, and switch analytics off.
page = page.replace('<head>', '<head>\n<base href="../site/">\n<meta name="robots" content="noindex">\n<script>try{localStorage.setItem("plausible_ignore","true")}catch(e){}</script>', 1)
(root / 'drafts' / 'reviews-preview.html').write_text(page)
print('wrote drafts/reviews-preview.html')
