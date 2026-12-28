"""Print the two writing prompts locally. Attach the original paper to the first."""
import argparse
from pathlib import Path


def prompt(stage):
    if stage == "opening":
        sample = Path(__file__).resolve().parents[1] / "references" / "opening.md"
        return ("仅使用所附论文与范文，禁用工具、技能和外部资料。请参照下面这份完整范文，为所附论文写一段中文对话，从开场写到讲完第一个核心实验或关键证据，直接给出稿件。\n\n"
                + sample.read_text(encoding="utf-8"))
    if stage == "continue":
        return ("仅使用本会话已有材料，禁用工具、技能和外部资料。请从上次结尾接着写到全篇结束，保持同样的节奏。沿着小林的思路，让他亲自用论文的证据检验作者的核心主张。最后回到开场，讲清这篇论文贡献了什么。直接给续稿，不重复前文。正文写给没看到图表的读者，去掉导演提示和对图表编号的依赖。只保留最关键的一组比较、适用边界和贡献，续稿尽量在一千字内。保留独立的加粗角色行，空行后写纯文本发言。")
    raise ValueError(stage)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("stage", choices=("opening", "continue"))
    print(prompt(parser.parse_args().stage))
