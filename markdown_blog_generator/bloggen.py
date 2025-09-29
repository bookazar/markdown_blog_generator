
import os, glob, markdown

TEMPLATE = """
<!doctype html>
<html><head><meta charset="utf-8"/><title>{title}</title></head>
<body style="font-family:Arial;margin:24px">
<h1>{title}</h1>
<article>{content}</article>
<p><a href="index.html">Back to index</a></p>
</body></html>
"""

INDEX_HEAD = """
<!doctype html><html><head><meta charset="utf-8"/><title>My Blog</title></head>
<body style="font-family:Arial;margin:24px"><h1>My Blog</h1><ul>
"""
INDEX_TAIL = """</ul></body></html>"""

os.makedirs("dist", exist_ok=True)

posts = []
for path in glob.glob("posts/*.md"):
    name = os.path.splitext(os.path.basename(path))[0]
    with open(path, "r", encoding="utf-8") as f:
        md = f.read()
    html = markdown.markdown(md)
    out = TEMPLATE.format(title=name.replace("_"," ").title(), content=html)
    with open(f"dist/{name}.html", "w", encoding="utf-8") as f:
        f.write(out)
    posts.append(name)

with open("dist/index.html", "w", encoding="utf-8") as f:
    f.write(INDEX_HEAD + "\n".join(f'<li><a href="{n}.html">{n}</a></li>' for n in posts) + INDEX_TAIL)

print("Built", len(posts), "posts -> dist/")
