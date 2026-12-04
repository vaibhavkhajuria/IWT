# linkcheck.py - finds broken local links / images in a website folder
import os, re, sys

site = sys.argv[1] if len(sys.argv) > 1 else "."
pattern = re.compile(r'(?:href|src)="([^"#]+)"')
checked = broken = 0

for name in sorted(os.listdir(site)):
    if not name.endswith(".html"):
        continue
    with open(os.path.join(site, name), encoding="utf-8") as f:
        html = f.read()
    for link in pattern.findall(html):
        if link.startswith(("http", "mailto:", "data:")):
            continue  # skip external links
        checked += 1
        if not os.path.exists(os.path.join(site, link)):
            broken += 1
            print(f"BROKEN {name:13} -> {link}")

print(f"\nChecked {checked} local links in '{site}': {broken} broken link(s) found.")
