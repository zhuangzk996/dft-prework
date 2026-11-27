"""Render the saved DFT notebook into an offline, interactive reading page."""
from pathlib import Path
import html
import json
import re
import markdown

ROOT = Path(__file__).resolve().parent

def joined(value):
    return "".join(value) if isinstance(value, list) else value

def render():
    book = json.loads((ROOT/"dft-prework.ipynb").read_text(encoding="utf-8"))
    meta = book["metadata"]["course"]
    sections, nav = [], []
    logo, cover = "", ""
    for c in book["cells"]:
        info = c["metadata"].get("course", {})
        role = info.get("role", "")
        source = joined(c["source"])
        if role == "brand":
            logo = "data:image/png;base64," + joined(c["attachments"]["company-logo.png"]["image/png"])
            continue
        if role in ("setup", "notebook-guide", "title"):
            continue
        if role == "section":
            if nav:
                sections.append("</section>")
            anchor, title = info["anchor"], html.escape(info["title"])
            if not re.fullmatch(r"[a-z0-9-]+", anchor):
                raise ValueError(anchor)
            sections.append(f'<section class="chapter" id="{anchor}" aria-label="{title}">')
            nav.append(f'<a href="#{anchor}">{title}</a>')
            source = source.replace(f'<a id="{anchor}"></a>',"",1).lstrip()
        if c["cell_type"] == "markdown":
            sections.append(markdown.markdown(source, extensions=["tables","fenced_code","sane_lists"]))
        elif role in ("demo","optional-demo","hero"):
            figure = next((joined(o["data"]["text/html"]) for o in c["outputs"] if "text/html" in o.get("data",{})), "")
            if not figure:
                raise ValueError(f"Execute and save the figure before rendering: {info['title']}")
            if role == "hero":
                cover = figure
            elif role == "optional-demo":
                sections.append(figure)
            else:
                sections.append('<div class="experiment">'+figure+'</div>')
        elif c["cell_type"] == "code":
            output="".join(joined(o.get("text",o.get("data",{}).get("text/plain",""))) for o in c["outputs"])
            sections.append('<details class="python"><summary>查看 Python 小实验与计算结果</summary>'
                            '<pre><code>'+html.escape(source)+'</code></pre><pre class="out">'+html.escape(output.strip())+'</pre></details>')
    sections.append("</section>")
    if not cover or not logo or not nav:
        raise ValueError("Missing cover, logo or course sections")
    template=(ROOT/"reader-template.html").read_text(encoding="utf-8")
    slots={"TITLE":html.escape(meta["title"]),"LEAD":html.escape(meta["lead"]),"LOGO":logo,
           "COMPANY":html.escape(meta["company"]),"FIGURE":cover,"NAV":"".join(nav),"ARTICLE":"\n".join(sections)}
    phrases = re.findall(r"[^、，]+[、，]?", meta["title"])
    slots["HEADING"] = "<wbr>".join('<span style="white-space:nowrap">'+html.escape(p)+'</span>' for p in phrases)
    page=re.sub(r"@@([A-Z]+)@@",lambda m:slots[m.group(1)],template)
    (ROOT/"index.html").write_text(page,encoding="utf-8")

if __name__=="__main__":
    render()
