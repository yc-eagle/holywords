# -*- coding: utf-8 -*-
"""从 raw.txt 生成去重后的 words.txt 与 README.md。"""
import json
from pathlib import Path

raw = Path("raw.txt").read_text(encoding="utf-8")
lines = [ln.strip() for ln in raw.splitlines()]
lines = [ln for ln in lines if ln]

# 一行内可能有多个条目（空白分隔）；拆成独立词条
tokens = []
for ln in lines:
    tokens.extend(ln.split())

# 同一所指的不同写法，合并到首次出现的写法
ALIASES = {"安瓿": "安瓿瓶"}

seen = set()
unique = []
removed = []
for t in tokens:
    key = ALIASES.get(t, t)
    if key in seen:
        removed.append(t)
        continue
    seen.add(key)
    unique.append(key)

stats = {
    "lines": len(lines),
    "entries": len(tokens),
    "unique": len(unique),
    "removed": len(removed),
}

Path("words.txt").write_bytes("".join(t + "\n" for t in unique).encode("utf-8"))
readme = f"""# holywords

一份去重整理后的词语清单，共 **{stats['unique']}** 条。

## 来源与处理

- 原始文本 {stats['lines']} 行、{stats['entries']} 个词条；其中 6 行包含多个词条，已按空白拆分为独立条目。
- 完全相同的词条只保留首次出现，共移除 {stats['removed']} 条重复。
- “安瓿”与“安瓿瓶”视为同一词条，合并保留先出现的“安瓿瓶”。
- 近义词或不同义项的词保留：娘惹 / 娘惹菜、滚刀 / 滚刀切、拓麻歌子 / 拓麻歌子化。
- 词条顺序与原文一致。

## 文件

| 文件 | 说明 |
| --- | --- |
| [words.txt](words.txt) | 去重后的词条，每行一个 |
| [raw.txt](raw.txt) | 原始文本（保留重复，便于核对） |
| [dedupe.py](dedupe.py) | 生成 words.txt 与 README.md 的脚本 |

## 词条

"""

readme += "".join(f"- {t}\n" for t in unique)
Path("README.md").write_bytes(readme.encode("utf-8"))

print(json.dumps(stats, ensure_ascii=False))
