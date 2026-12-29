"""Wraps the pages in src/ in the shared header and footer. Run: python3 build.py"""
import pathlib, re
here = pathlib.Path(__file__).parent
menu = [("index", "Help"), ("privacy", "Privacy"), ("terms", "Terms")]
for f in sorted((here / "src").glob("*.html")):
    text = f.read_text()
    title, about, head, body = re.match(r"title: (.*)\nabout: (.*)\n\n(.*?)\n---\n(.*)", text, re.S).groups()
    links = "".join(f'<a href="{n}.html"{" aria-current=page" if n == f.stem else ""}>{t}</a>' for n, t in menu)
    (here / f.name).write_text(f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{about}">
<link rel="icon" href="icon.png">
<link rel="stylesheet" href="style.css">
</head>
<body>
<div class="sky">
<nav aria-label="Pages"><a class="home" href="index.html"><img src="icon.png" alt="">One Pocket</a>{links}</nav>
{head}
</div>
<main>
{body.strip()}
</main>
<footer>© 2026 Jiberish Labs, LLC · Salt Lake City, Utah · <a href="mailto:support@jiberishlabs.com">support@jiberishlabs.com</a></footer>
</body>
</html>
""")
