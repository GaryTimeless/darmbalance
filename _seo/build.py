"""Run python3 _seo/build.py after editing seo.json. Commit index.html with it."""
import json
from html import escape
from pathlib import Path
import re

folder = Path(__file__).resolve().parent
page = folder.parent / 'index.html'
data = json.loads((folder / 'seo.json').read_text())
source = page.read_text()
title = escape(data['title'].strip())
description = escape(data['description'].strip())
if not title or not description:
    raise ValueError('Title and description are required')
website = json.dumps(data['website'], ensure_ascii=False, indent=2).replace('<', r'\u003c')
block = f'''  <!-- SEO -->
  <title>{title}</title>
  <meta name="description" content="{description}" />
  <script type="application/ld+json">
{website}
  </script>
  <!-- /SEO -->'''
updated, count = re.subn(r'  <!-- SEO -->.*?<!-- /SEO -->', lambda _: block, source, flags=re.S)
if count != 1:
    raise ValueError('Expected exactly one SEO block')
page.write_text(updated)
