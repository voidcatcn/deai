#!/usr/bin/env python3
"""Heuristic prose audit for the deai skill. Not an AI detector."""

from __future__ import annotations

import argparse
import json
import re
import statistics
from collections import Counter
from pathlib import Path
from typing import Any

CJK_RE = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff]")
LATIN_WORD_RE = re.compile(r"[A-Za-z][A-Za-z'-]*")
SENTENCE_SPLIT_RE = re.compile(r"(?<=[。！？!?；;])\s*|(?<=[.!?])\s+")
HEADING_RE = re.compile(r"^[ \t]{0,3}#{1,6}[ \t]+", re.MULTILINE)
BULLET_RE = re.compile(r"^[ \t]*(?:[-*+]|\d+[.)])[ \t]+", re.MULTILINE)
BOLD_RE = re.compile(r"\*\*[^*]+\*\*")

PHRASE_PATTERNS: list[tuple[str, str, str]] = [
    ("时代背景铺垫", r"(在当今|随着.{0,16}(发展|进步|变化)|不可否认的是|毋庸置疑)", "high"),
    ("总结复读", r"(总而言之|综上所述|总的来说|综上)", "high"),
    ("空转连接词", r"(值得注意的是|更重要的是|换句话说|从某种意义上说|在此基础上)", "medium"),
    ("空洞对举", r"(不是.{0,40}而是|不仅.{0,50}(也|更|还)|既.{0,30}又|与其说.{0,40}不如说)", "high"),
    ("无源权威", r"(研究表明|数据显示|业内普遍认为|大量案例证明|相关研究显示)", "high"),
    ("抽象大词", r"(赋能|闭环|生态|范式|底层逻辑|多维度|全方位|深度赋能|全面提升|全面优化|持续赋能|价值链条|韧性|温度|力量)", "medium"),
    ("意义拔高", r"(具有重要意义|产生深远影响|奠定坚实基础|注入新动能|开启新篇章|释放无限可能|前所未有的机遇)", "high"),
    ("过度对冲", r"(一方面.{0,50}另一方面|既要.{0,50}也要|综合考量|辩证地看待|取决于多种因素)", "medium"),
    ("翻译腔/名词化", r"(对.{0,24}进行.{0,20}(分析|优化|提升|整合|管理|梳理)|在.{0,16}层面|具有.{0,16}意义|对于.{0,16}而言)", "medium"),
    ("英文高频词", r"\b(delve|intricate|pivotal|tapestry|landscape|testament|underscore|foster|leverage|robust|seamless|realm|navigate|harness)\b", "medium"),
    ("英文空转连接", r"\b(In conclusion|It is worth noting|It's worth noting|Overall|Moreover|Furthermore|Additionally)\b", "medium"),
    ("英文空洞对举", r"\b(not just\b.{0,60}\bbut\b|it(?:'s| is) not\b.{0,60}\bit(?:'s| is)\b)", "high"),
]

STOPWORDS = {
    "the", "a", "an", "and", "or", "but", "to", "of", "in", "on", "for", "with",
    "is", "are", "was", "were", "be", "been", "being", "it", "this", "that",
    "as", "at", "by", "from", "we", "you", "they", "i", "not", "can", "will",
}


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def strip_markdown_noise(text: str) -> str:
    text = re.sub(r"```.*?```", " ", text, flags=re.DOTALL)
    text = re.sub(r"`[^`]*`", " ", text)
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"https?://\S+", " ", text)
    text = HEADING_RE.sub("", text)
    text = BULLET_RE.sub("", text)
    return text


def text_units(text: str) -> int:
    return len(CJK_RE.findall(text)) + len(LATIN_WORD_RE.findall(text))


def split_paragraphs(text: str) -> list[str]:
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]


def split_sentences(paragraph: str) -> list[str]:
    return [s.strip() for s in SENTENCE_SPLIT_RE.split(paragraph) if s.strip()]


def coefficient_of_variation(values: list[int]) -> float:
    if len(values) < 2 or statistics.mean(values) == 0:
        return 0.0
    return round(statistics.pstdev(values) / statistics.mean(values), 3)


def line_number(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def phrase_findings(text: str) -> list[dict[str, Any]]:
    findings: list[dict[str, Any]] = []
    for label, pattern, severity in PHRASE_PATTERNS:
        matches = list(re.finditer(pattern, text, flags=re.IGNORECASE))
        if not matches:
            continue
        findings.append(
            {
                "label": label,
                "severity": severity,
                "count": len(matches),
                "examples": [
                    {"line": line_number(text, m.start()), "text": m.group(0)[:80]}
                    for m in matches[:5]
                ],
            }
        )
    findings.sort(key=lambda item: (item["severity"] != "high", -item["count"], item["label"]))
    return findings


def repeated_openings(sentences: list[str]) -> list[dict[str, Any]]:
    openings: list[tuple[str, str]] = []
    for sentence in sentences:
        clean = sentence.strip(" \t-*+0123456789.、，。；：:()（）")
        if not clean:
            continue
        cjk = "".join(CJK_RE.findall(clean))[:8]
        words = LATIN_WORD_RE.findall(clean.lower())[:4]
        key = cjk if cjk else " ".join(words)
        if len(key) >= 4:
            openings.append((key, sentence.strip()[:100]))
    counts = Counter(key for key, _ in openings)
    result = []
    for key, count in counts.most_common(8):
        if count < 2:
            continue
        example = next(text for opening, text in openings if opening == key)
        result.append({"opening": key, "count": count, "example": example})
    return result


def repeated_ngrams(text: str) -> dict[str, list[dict[str, Any]]]:
    cjk_text = "".join(CJK_RE.findall(text))
    cjk_counts = Counter(cjk_text[i : i + 4] for i in range(max(0, len(cjk_text) - 3)))
    cjk_top = [
        {"ngram": ngram, "count": count}
        for ngram, count in cjk_counts.most_common(20)
        if count >= 3
    ][:8]

    words = [w.lower() for w in LATIN_WORD_RE.findall(text)]
    word_ngrams = Counter(tuple(words[i : i + 3]) for i in range(max(0, len(words) - 2)))
    latin_top = []
    for ngram, count in word_ngrams.most_common(30):
        if count < 3:
            continue
        if all(word in STOPWORDS for word in ngram):
            continue
        latin_top.append({"ngram": " ".join(ngram), "count": count})
        if len(latin_top) >= 8:
            break

    return {"cjk_4grams": cjk_top, "latin_3grams": latin_top}


def format_report(path: Path, metrics: dict[str, Any], findings: list[dict[str, Any]], openings: list[dict[str, Any]], ngrams: dict[str, list[dict[str, Any]]]) -> str:
    lines = [
        "# deai audit",
        f"file: {path}",
        "",
        "## metrics",
        f"- characters: {metrics['characters']}",
        f"- sentences: {metrics['sentences']}",
        f"- paragraphs: {metrics['paragraphs']}",
        f"- sentence_length_mean: {metrics['sentence_length_mean']}",
        f"- sentence_length_cv: {metrics['sentence_length_cv']}",
        f"- paragraph_length_cv: {metrics['paragraph_length_cv']}",
        f"- numbers: {metrics['numbers']}",
        f"- hedges: {metrics['hedges']}",
        f"- em_dashes: {metrics['em_dashes']}",
        f"- colons: {metrics['colons']}",
        f"- bold_spans: {metrics['bold_spans']}",
        f"- bullet_lines: {metrics['bullet_lines']}",
        "",
        "## phrase signals",
    ]
    if not findings:
        lines.append("- none")
    for item in findings:
        lines.append(f"- [{item['severity']}] {item['label']}: {item['count']}")
        for example in item["examples"][:3]:
            lines.append(f"  - L{example['line']}: {example['text']}")
    lines.extend(["", "## repeated openings"])
    if not openings:
        lines.append("- none")
    for item in openings:
        lines.append(f"- x{item['count']}: {item['opening']}  |  {item['example']}")
    lines.extend(["", "## repeated ngrams"])
    if not ngrams["cjk_4grams"] and not ngrams["latin_3grams"]:
        lines.append("- none")
    for item in ngrams["cjk_4grams"]:
        lines.append(f"- CJK x{item['count']}: {item['ngram']}")
    for item in ngrams["latin_3grams"]:
        lines.append(f"- EN x{item['count']}: {item['ngram']}")
    lines.extend([
        "",
        "## next commands",
        "1. 只保留能推进读者判断的内容。",
        "2. 把抽象判断落到对象、动作、条件和结果。",
        "3. 恢复动作执行者和作者立场。",
        "4. 删除空转连接、复述总结和公式化对举。",
        "5. 检查体裁、节奏、重复和未证实断言。",
        "",
        "运行 `python scripts/deai_audit.py --protocol` 查看完整 13 步。",
    ])
    return "\n".join(lines)


def audit(path: Path) -> dict[str, Any]:
    raw = read_text(path)
    text = strip_markdown_noise(raw)
    paragraphs = split_paragraphs(text)
    sentences = [sentence for paragraph in paragraphs for sentence in split_sentences(paragraph)]
    sentence_lengths = [text_units(s) for s in sentences]
    paragraph_lengths = [text_units(p) for p in paragraphs]

    metrics: dict[str, Any] = {
        "characters": len(text),
        "sentences": len(sentences),
        "paragraphs": len(paragraphs),
        "sentence_length_mean": round(statistics.mean(sentence_lengths), 1) if sentence_lengths else 0,
        "sentence_length_cv": coefficient_of_variation(sentence_lengths),
        "paragraph_length_cv": coefficient_of_variation(paragraph_lengths),
        "numbers": len(re.findall(r"\d+(?:[.,]\d+)?%?", text)),
        "hedges": len(re.findall(r"(可能|也许|或许|在一定程度上|取决于|需要综合考虑|may|might|could|arguably|potentially)", text, re.IGNORECASE)),
        "em_dashes": len(re.findall(r"—|--", text)),
        "colons": len(re.findall(r"[:：]", text)),
        "bold_spans": len(BOLD_RE.findall(raw)),
        "bullet_lines": len(BULLET_RE.findall(raw)),
    }
    findings = phrase_findings(raw)
    openings = repeated_openings(sentences)
    ngrams = repeated_ngrams(text)
    report = format_report(path, metrics, findings, openings, ngrams)
    return {
        "path": str(path),
        "metrics": metrics,
        "phrase_signals": findings,
        "repeated_openings": openings,
        "repeated_ngrams": ngrams,
        "report": report,
    }


PROTOCOL = """1. 建立任务卡：写清读者、目的、体裁、必须保留的事实和禁止改变的数字。
2. 抽取主张-证据表：每行只写一个主张、它的理由或证据、它在文中的功能。
3. 标记空泛句：凡是能套到另一个主题上的句子，先标记，不要急着同义替换。
4. 删除脚手架：删掉复述题目、预告结构、空转转折、重复总结和不承担信息的金句。
5. 具体性下沉：把抽象判断追问到对象、动作、条件、结果；原文没有证据时只缩小断言，不补事实。
6. 恢复施事：把“进行了优化”“实现了提升”改成谁改了什么、结果怎样；必要时保留被动，但不能隐藏责任。
7. 恢复立场：把事实、推断、意见拆开；该下判断时下判断，不用“既重要又复杂”代替取舍。
8. 拆公式：删连续对举、三连排比、空转连接和重复的词汇 bundles；保留一次真正有张力的结构即可。
9. 守体裁：技术文查对象/条件/步骤/结果，学术文查主张/证据/边界，新闻查来源/事件/影响，营销查读者/收益/证据/行动。
10. 调节奏：让句长和段落重量随信息变化；重要处可以短，解释处可以长，不连续表演碎片句。
11. 查重复：查重复开头、同义轮盘、无源权威和伪具体；专业术语该重复就重复。
12. 终检：删除测试、换题测试、来源测试、朗读测试、体裁测试、反过度改写测试；只输出改写稿和 3–6 个修改动作。
13. 只输出结果：改写稿、3–6 个修改动作、需要作者补充的事实；不解释方法来源，不展示内部推理。"""


def main() -> int:
    parser = argparse.ArgumentParser(description="Heuristic prose audit for deai.")
    parser.add_argument("file", nargs="?", help="UTF-8 draft file")
    parser.add_argument("--json", action="store_true", help="emit JSON")
    parser.add_argument("--protocol", action="store_true", help="print the 12-step rewrite protocol")
    args = parser.parse_args()

    if args.protocol:
        print(PROTOCOL)
        return 0
    if not args.file:
        parser.error("provide a draft file or use --protocol")

    result = audit(Path(args.file))
    if args.json:
        payload = {key: value for key, value in result.items() if key != "report"}
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print(result["report"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
