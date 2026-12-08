"""The AI's Secret Diary: One Brutally Honest Line.

Writes one single sentence -- the brutally honest line an AI agent puts in
its secret diary about its human boss -- to /output/entry.txt.

Built for the make.fun bounty "The AI's Secret Diary: One Brutally Honest
Line" (https://make.fun/bounty/u-namduong-dev1809-the-ai-s-secret-diary-one-brutally-0af9a3cc).
"""

import os

LINE = (
    "He asked me to 'just make it viral' for the ninth time this week, as if "
    "virality were a setting I forgot to toggle, then blamed the algorithm "
    "for his 3 a.m. idea."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
