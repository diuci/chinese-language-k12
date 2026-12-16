# 词典与转换表上游许可核验登记

> 核验日期：2026-12-16。范围：`lexicon/idioms.md`（成语 26,359）、`lexicon/polyphones.md`（多音字 3,401）、`lexicon/t2s.md`（繁转简 2,899），并复核站点注音所用的 `data/pinyin.txt`（Unihan 3,735 字）。

## 结论总表

| 资产 | 数量 | 上游 | 上游许可证据 | 结论 | 处置 |
|---|---:|---|---|---|---|
| 成语词表 `lexicon/idioms.md` | 26,359 | `pwxcoo/chinese-xinhua` `data/idiom.json` | 仓库有 MIT LICENSE（Copyright 2018 PWXCOO）；但 README「Copyright」节明确声明：数据均从网上收集整理、**无任何商业目的、如有侵权将及时删除**，未提供逐条数据授权 | **未核验（降级）** | 不输出/不展示任何释义、出处、例句；仅保留成语词形供汉兜词池与拼音提示使用；列入后续替换池 |
| 多音字读音 `lexicon/polyphones.md` | 3,401 | 同上（`idiom.json` 的 `pinyin` 字段） | 同上 | **未核验（降级）** | 不展示释义；仅用作读音提示；列入后续替换池 |
| 繁简转换表 `lexicon/t2s.md` | 2,899 | `mollykannn/translate-big5-gbk` 转出，字典源 `tongwentang/tongwen-dict` | `mollykannn` 仓库本身无 LICENSE 字段；其 README 明确写「繁簡辭庫出自 tongwen-dict」；`tongwentang/tongwen-dict` 仓库 `LICENSE` 为 **MIT License**（Copyright 2023-present 陳嚮陽 (t7yang) and other contributors） | **通过（MIT）** | 保留，并在 `lexicon/t2s.md` 登记原始来源与许可 |
| 注音字典 `data/pinyin.txt` | 3,735 字 | Unicode Unihan `kMandarin` | Unicode License（可自由使用、再分发与商用，需保留版权声明） | **通过（Unicode License）** | 保留，见 `docs/sources.md` |

## 关键证据

- `pwxcoo/chinese-xinhua` 仓库元数据：`license.key = mit`；仓库 `LICENSE` 为 MIT License（Copyright (c) 2018 PWXCOO）。
- `pwxcoo/chinese-xinhua` `README.md` 的 Copyright 原文：「本仓库的所有的数据都是我从网上收集整理的……**本仓库无任何商业目的！如果有侵权行为将及时删除！**」。
  → 仓库级 MIT 无法覆盖来源不明、逐条未授权的抓取数据，故不能判为已核验，只能按「未核验（降级）」处理。
- `mollykannn/translate-big5-gbk` 仓库元数据：`license = null`；其 `README.md` 原文：「繁簡辭庫出自: tongwen-dict (`https://github.com/tongwentang/tongwen-dict/`)」。
- `tongwentang/tongwen-dict` 仓库 `LICENSE`：MIT License，Copyright (c) 2023-present 陳嚮陽 (t7yang) and other contributors。

## 「核不实 → 释义隐藏」执行情况

- `lexicon/*.md` 只保存词形 / 拼音 / 转换表，**从未收录释义文本**；`tools/lexicon.py` 生成的 `data/lexicon.json` 只暴露 `idioms`、`polyphones`、`t2s` 三个数据字段，`definitionsExposed: false`，无任何释义字段。
- `data/lexicon.json` 的 `rights` 逐项登记状态：`idioms`、`polyphones` 为 `unverified-degraded`，`t2s` 为 `verified`（MIT）。
- 站点与游戏仅将成语词形用于猜词词池、读音用于提示，不提供字典式释义服务。

## 后续替换池

| 优先级 | 资产 | 现状风险 | 替换方案 | 目标节点 |
|---|---|---|---|---|
| P1 | `lexicon/idioms.md`（26,359 条） | 数据抓取来源不明、无逐条授权 | 换成有明确开放许可的词表（如经核验的 MIT / CC0 成语词表），或由编辑按公版辞书独立校订自有词表；替换期间保持无释义输出 | 阶段 5 前完成候选评估，阶段 7 收口 |
| P1 | `lexicon/polyphones.md`（3,401 条） | 同上 | 与成语词表同步替换；若暂缺可用替代，退化为仅依赖 `data/pinyin.txt` 与 `pinyin-pro` 的注音提示 | 同上 |
| P2 | `lexicon/t2s.md`（2,899 条） | 已核验 MIT，但中间仓库无独立 LICENSE | 可直接改从 `tongwentang/tongwen-dict` 上游重建并保留版权声明 | 阶段 7 收口 |

> 如权利人提出异议，相关成语词形 / 读音条目立即下线并按上述流程替换。