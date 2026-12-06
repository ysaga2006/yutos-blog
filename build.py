from pathlib import Path

import markdown

Path("docs").mkdir(exist_ok=True)

posts = Path("posts").glob("*.md")
for p in posts:
    text = p.read_text(encoding="utf-8")
    meta = {}
    _, info, body = text.split("---", 2)
    info = info.splitlines()
    for line in info:
        if not line.strip():
            continue
        key, value = line.split(":", 1)
        value = value.strip()
        meta[key] = value

    body = markdown.markdown(body)

    html = f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{meta["title"]}</title>
</head>
<body>
<h1>{meta["title"]}</h1>
<time datetime="{meta["date"]}">{meta["date"]}</time>
{body}
</body>
</html>"""
        
    file = Path("docs") / (p.stem + ".html")
    file.write_text(html, encoding="utf-8")



