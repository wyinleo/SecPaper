"""Turn reviewed short and long Markdown into EasyCatch v5 content. No database writes."""
import argparse
import json
import re
from pathlib import Path


def pack(short: str, long: str) -> dict:
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", short.strip())]
    if len(paragraphs) != 3 or not all(paragraphs):
        raise ValueError("短版需要三个自然段，以空行分隔")
    dialogue = []
    speaker = None
    parts = []

    def flush():
        if speaker:
            if not parts:
                raise ValueError(f"{speaker} 的发言为空")
            dialogue.append({"speaker": speaker, "text": "\n\n".join(parts)})

    for block in re.split(r"\n\s*\n", long.strip()):
        block = block.strip()
        label = re.fullmatch(r"\*\*(主持人|小林|研究员|图表)\*\*", block)
        if label:
            flush()
            speaker = label[1]
            parts = []
        elif not speaker or block.startswith(("#", "---", "*")):
            raise ValueError("请保留独立角色行和纯文本正文，先把舞台提示换成图表解读")
        else:
            parts.append(block)
    flush()
    if not {"主持人", "小林", "研究员"} <= {t["speaker"] for t in dialogue}:
        raise ValueError("长版需要主持人、小林和研究员的完整对话")
    return {"skill_version": 5, "paragraphs": paragraphs, "dialogue": dialogue}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("short", type=Path)
    parser.add_argument("long", type=Path)
    args = parser.parse_args()
    print(json.dumps(pack(args.short.read_text(encoding="utf-8"), args.long.read_text(encoding="utf-8")),
                     ensure_ascii=False, indent=2))
