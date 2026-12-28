"""Make an offline reading copy from a successfully built issue."""
import argparse
import html
import json
from pathlib import Path
import re

STYLE = """
*{box-sizing:border-box}body{margin:0;background:#f5f4ee;color:#192f32;font:17px/1.88 system-ui,"PingFang SC",sans-serif;overflow-wrap:anywhere}
main{max-width:850px;margin:auto;padding:40px 22px}header{padding:1em 0}h1,h2,h3{line-height:1.42;margin:.5em 0}h1{font-size:clamp(27px,5vw,40px);letter-spacing:.03em}
h2{font-size:23px}h3{font-size:17px;margin:20px 0 4px}small,.meta{font-size:14px;color:#456360}p{margin:.45em 0 1em}a{color:#006658;text-underline-offset:4px;margin-right:12px}
article,section{background:#fffefa;border:1px solid #dddcd0;border-radius:12px;padding:clamp(18px,4vw,34px);margin:18px 0}
summary{cursor:pointer;font-weight:600;color:#12605a;padding:.57em 0}summary:hover{color:#973e20}details{border-top:1px solid #e1e6de}
.short{border-left:3px solid #af4e30;margin:12px 0 25px;padding-left:18px}.short p:nth-child(2){font-weight:650}
.turn{display:grid;grid-template-columns:4em 1fr;padding:10px 0}.turn b{color:#006658}.turn p{white-space:pre-line;margin:0}.turn.learner b{color:#a23b1a}
nav{display:flex;flex-wrap:wrap;gap:5px 14px;padding-bottom:10px}nav a{font-size:15px}article:target{border-color:#618a80}a:focus-visible,summary:focus-visible{outline:2px solid #b15228}
@media(max-width:550px){main{padding:16px 10px}body{font-size:16px}.turn{display:block}.turn b{font-size:14px}h2{font-size:20px}}
"""
esc = html.escape
HEADS = (("question","核心问题"),("method","方法与贡献"),("method_example","方法示例"),
         ("evidence","实验与证据"),("limitations","局限与风险"),("practice","实践关系"),("recommendation","推荐理由"))


def link(url, label):
    if not url.startswith("https://"):
        raise ValueError(url)
    return f'<a href="{esc(url)}" target="_blank" rel="noreferrer">{esc(label)}</a>'


def prose(text):
    return re.sub(r"\[([^\]]+)\]\((https://[^)]+)\)", lambda m: link(html.unescape(m[2]),html.unescape(m[1])), esc(text))


def card(n,p):
    d = p["details"]
    fields = "".join(f"<h3>{title}</h3><p>{esc(d[k])}</p>" for k,title in HEADS)
    glossary = "".join(f'<p><b>{esc(g["term"])}</b>　{esc(g["definition"])}</p>' for g in d["glossary"])
    short = "".join(f"<p>{esc(v)}</p>" for v in d["easycatch"])
    turns = "".join('<div class="turn'+(' learner' if t["speaker"]=="小林" else '')+'"><b>'+
                    esc(t["speaker"])+'</b><p>'+esc(t["text"])+'</p></div>' for t in d["easycatch_dialogue"])
    links = "".join(link(x["url"],x["label"]) for x in d["original_links"] + d["evidence_links"])
    kind = "补充阅读" if p.get("weekly_selection",{}).get("kind")=="supplement" else "当期入选"
    return f"""<article id="p{n}"><small>{n:02d}　{esc(p['venues'][0])}　{kind}　{esc(p['card_date']['value'])}</small>
<h2>{esc(p['title'])}</h2><p>{esc(d['intro'])}</p>
<details class="quick"><summary>EasyCatch · 三段速读</summary><div class="short">{short}</div></details>
<details class="deep"><summary>论文精读 · 七个要点</summary>{fields}<h3>名词解释</h3>{glossary}</details>
<details class="long"><summary>EasyCatch · 完整对话</summary>{turns}</details>
<details class="refs"><summary>核对原文与证据</summary><p>{links}</p><p class="meta">{esc(d['author_affiliations'])}</p></details>
</article>"""


def render(papers,edit):
    week = papers[0]["week"]
    parts = [f'<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>SecPaper · {esc(week)} 试读</title><style>{STYLE}</style><main id="top">',
             f'<header><small>SecPaper　／　{esc(week)}　·　本地试读</small><h1>本周安全论文选读</h1>',
             *[f"<p>{prose(t)}</p>" for t in edit["overview"]],'<nav>']
    for i,p in enumerate(papers,1):
        parts.append(f'<a href="#p{i}">{i:02d} {esc(p["venue_series"])}</a>')
    parts.append('<a href="#extra">期刊与行业</a></nav></header>')
    parts.extend(card(i,p) for i,p in enumerate(papers,1))
    parts += ['<section id="extra"><h2>期刊观察</h2>',f'<p>{prose(edit["tracking"])}</p><h2>行业报告</h2>']
    for v in edit["industry"]:
        parts.append(f'<h3>{link(v["url"],v["source"]+" · "+v["title"])}</h3><p>{esc(v["summary"])}</p><p class="meta">{esc(v["limitations"])}</p>')
    parts += ['<h2>接着读</h2>',f'<p>{prose(edit["related"])}</p></section>',f'<p class="meta">{esc(edit["scope"])}</p>',
              '<a href="#top">返回目录 ↑</a></main></html>']
    return "\n".join(parts)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for key in ("issue","editorial","out"):
        parser.add_argument("--"+key,type=Path,required=True)
    args=parser.parse_args()
    args.out.write_text(render(json.loads(args.issue.read_text()),json.loads(args.editorial.read_text())),encoding="utf-8")
