#!/usr/bin/env python3
"""Make the help.keyman.com pages (source/help/*.php) from the manuals (source/welcome*.htm)."""
import os
import re

source = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'source')
pages = {
    'welcome.htm': ('mantra_svara.php', 'Mantra Svara Keyboard Help'),
    'welcome_ru.htm': ('mantra_svara_ru.php', 'Mantra Svara: инструкция'),
    'welcome_uk.htm': ('mantra_svara_uk.php', 'Mantra Svara: інструкція'),
    'welcome_hi.htm': ('mantra_svara_hi.php', 'Mantra Svara: निर्देशिका'),
    'welcome_bn.htm': ('mantra_svara_bn.php', 'Mantra Svara: নির্দেশিকা'),
}
fonts = {
    'welcome_hi.htm': '"Mantra Svara Devanagari", "Mantra Svara Bengali"',
    'welcome_bn.htm': '"Mantra Svara Bengali", "Mantra Svara Devanagari"',
}
for manual, (page, title) in pages.items():
    text = open(os.path.join(source, manual), encoding='utf-8').read()
    body = text[text.index('<body>') + len('<body>'):text.index('</body>')]
    body = re.sub(r'<h1>.*?</h1>\n', '', body)  # header.php prints the title
    for name, (target, _) in pages.items():
        body = body.replace(f'href="{name}"', f'href="{target}"')
    head = f"<?php\n  $pagename = '{title}';\n  $pagetitle = $pagename;\n  require_once('header.php');\n?>\n"
    style = '<style>\n  kbd { white-space: nowrap; }\n  .big { font-size: 1.35em; }\n</style>\n'
    if manual in fonts:
        # The svara marks on these letters need the fonts that come with the package.
        style = style.replace('</style>', f'  .mantra-svara {{ font-family: {fonts[manual]}, serif; }}\n</style>')
        body = f'<div class="mantra-svara">\n{body.strip()}\n</div>'
    with open(os.path.join(source, 'help', page), 'w', encoding='utf-8') as f:
        f.write(head + style + body.strip() + '\n')
