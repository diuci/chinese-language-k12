#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""修辞语法知识卡片真源工具。

    python tools/rhetoric.py --build     # Markdown → data/rhetoric.json + checksums
    python tools/rhetoric.py --check     # 只校验并比对派生产物，不写盘
    python tools/rhetoric.py --selftest  # 检查器自检（先证明它抓得住坏例子）

设计沿用本仓惯例（见 docs/quality-protocol.md）：
  * 纯标准库，不依赖 pyyaml；
  * 所有读写显式 encoding='utf-8'；
  * 每张卡片是「人读的文章」：frontmatter（元数据）+ 正文（知识 + 公版例句 + 自造例句 + 易错点）；
  * 版权闸门：自产内容必须 license=CC-BY-4.0；正文里「《篇名》」形式的诗文引用必须能在
    poems.json 里找到，找不到就报错——防止把现代文例句混进来（现代文有版权，本仓不收）。
"""

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RHETORIC_DIR = ROOT / 'rhetoric'
DATA_DIR = ROOT / 'data'
JSON_PATH = DATA_DIR / 'rhetoric.json'
SUMS_PATH = DATA_DIR / 'rhetoric-checksums.json'
POEMS_JSON = DATA_DIR / 'poems.json'

CONTENT_VERSION = 'rhetoric-md-v1'
SCHEMA_VERSION = 1

REQUIRED_FIELDS = ('id', 'title', 'category', 'stage', 'source', 'license')
STAGES = ('小学', '初中', '高中')


class RhetoricError(Exception):
    pass


def die(msg):
    raise RhetoricError(msg)


# ---------- frontmatter 解析（不依赖 pyyaml） ----------

def split_frontmatter(text, rel):
    """切出 frontmatter 原文与正文。frontmatter 原文保留，供嵌套块正则用。"""
    lines = text.splitlines()
    if not lines or lines[0].strip() != '---':
        die('%s: 缺少 frontmatter' % rel)
    try:
        end = lines.index('---', 1)
    except ValueError:
        die('%s: frontmatter 未闭合' % rel)
    raw = '\n'.join(lines[1:end])
    body = '\n'.join(lines[end + 1:]).strip()
    return raw, body


def top_level(raw):
    """只取顶层 key: value（嵌套块的值会是空串）。"""
    meta = {}
    for line in raw.splitlines():
        if not line.strip() or line.lstrip().startswith('#') or line.startswith(' '):
            continue
        key, _, value = line.partition(':')
        meta[key.strip()] = value.strip()
    return meta


def nested(raw, block):
    """取某个嵌套块下的 key: value（如 copyright / verification）。"""
    out = {}
    m = re.search(r'^%s:\s*\n((?:[ \t]+.*\n?)+)' % re.escape(block), raw, re.M)
    if not m:
        return out
    for line in m.group(1).splitlines():
        if not line.strip():
            continue
        key, _, value = line.strip().partition(':')
        out[key.strip()] = value.strip()
    return out


# ---------- 校验 ----------

def parse_list(value):
    value = (value or '').strip()
    if not value or value == '[]':
        return []
    value = value.strip('[]')
    return [v.strip().strip('"\'') for v in value.split(',') if v.strip()]


def extract_poem_titles(body):
    """从正文里提取「《篇名》」形式的诗文引用。"""
    return set(m.group(1) for m in re.finditer(r'《([^》]+)》', body))


def validate_card(raw, body, rel, poem_titles):
    """校验一张卡片。违反协议即 die。"""
    meta = top_level(raw)
    for field in REQUIRED_FIELDS:
        if not str(meta.get(field, '')).strip():
            die('%s: 缺少必填字段 %s' % (rel, field))

    cid = meta['id']
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]*', cid):
        die('%s: id「%s」不合法（只允许小写字母/数字/连字符）' % (rel, cid))
    if meta['stage'] not in STAGES:
        die('%s: stage「%s」不合法（%s）' % (rel, meta['stage'], '/'.join(STAGES)))
    if meta['category'] != '修辞':
        die('%s: category 必须是「修辞」' % rel)

    # 版权闸门：自产内容 license 与 copyright.text 都必须是 CC-BY-4.0
    if meta['license'] != 'CC-BY-4.0':
        die('%s: 自产知识卡片 license 必须是 CC-BY-4.0（当前：%s）' % (rel, meta['license']))
    cp = nested(raw, 'copyright')
    if cp.get('text') != 'CC-BY-4.0':
        die('%s: copyright.text 必须是 CC-BY-4.0' % rel)

    # 核对状态
    ver = nested(raw, 'verification')
    if not ver.get('checkedAt'):
        die('%s: 缺少 verification.checkedAt' % rel)

    # 正文非空且有实质内容
    if len(body) < 80:
        die('%s: 正文过短（<80 字），知识卡片必须有实质内容' % rel)

    # 公版例句闸门：正文引用的《篇名》必须都在 poems.json 里
    for title in sorted(extract_poem_titles(body)):
        if title not in poem_titles:
            die('%s: 引用的诗文「%s」不在 poems.json 里——本仓只允许引用公版诗文例句，'
                '现代文有版权不收。请删除该例句或改用自造例句。' % (rel, title))

    return {
        'id': cid,
        'title': meta['title'],
        'category': meta['category'],
        'stage': meta['stage'],
        'grade': meta.get('grade', ''),
        'source': meta['source'],
        'license': meta['license'],
        'textbooks': parse_list(meta.get('textbooks', '')),
        'body': body,
    }


def load_poem_titles():
    """从 data/poems.json 取所有篇名，用于公版例句闸门。"""
    if not POEMS_JSON.exists():
        return set()
    try:
        data = json.loads(POEMS_JSON.read_text(encoding='utf-8'))
    except (json.JSONDecodeError, OSError):
        return set()
    titles = set()
    items = data if isinstance(data, list) else data.get('poems', data.get('items', []))
    for item in items:
        if isinstance(item, dict):
            for key in ('title', 'name'):
                if item.get(key):
                    titles.add(str(item[key]).strip())
    return titles


def load_cards():
    if not RHETORIC_DIR.exists():
        die('rhetoric/ 目录不存在')
    poem_titles = load_poem_titles()
    cards = []
    seen_ids = set()
    for path in sorted(RHETORIC_DIR.rglob('*.md')):
        rel = path.relative_to(ROOT).as_posix()
        raw, body = split_frontmatter(path.read_text(encoding='utf-8'), rel)
        card = validate_card(raw, body, rel, poem_titles)
        if card['id'] in seen_ids:
            die('id 重复：%s' % card['id'])
        seen_ids.add(card['id'])
        cards.append(card)
    if not cards:
        die('rhetoric/ 下没有任何卡片')
    return cards


def js_hash(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def build_model(cards):
    return {
        'contentVersion': CONTENT_VERSION,
        'schemaVersion': SCHEMA_VERSION,
        'count': len(cards),
        'cards': cards,
    }


def build(check_only):
    cards = load_cards()
    model = build_model(cards)
    checksums = {c['id']: js_hash(c) for c in cards}
    if check_only:
        if not JSON_PATH.exists():
            die('data/rhetoric.json 不存在，先跑 --build')
        old = json.loads(JSON_PATH.read_text(encoding='utf-8'))
        if old != model:
            die('data/rhetoric.json 与真源不一致：先跑 --build 再提交')
        old_sums = json.loads(SUMS_PATH.read_text(encoding='utf-8')) if SUMS_PATH.exists() else {}
        if old_sums != checksums:
            die('data/rhetoric-checksums.json 与真源不一致：先跑 --build 再提交')
        print('[rhetoric] --check 通过（%d 张卡片，派生产物一致）' % len(cards))
    else:
        DATA_DIR.mkdir(exist_ok=True)
        JSON_PATH.write_text(json.dumps(model, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        SUMS_PATH.write_text(json.dumps(checksums, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print('[rhetoric] --build 完成：%d 张卡片 → data/rhetoric.json + checksums' % len(cards))
    return 0


# ---------- 自检：先证明检查器抓得住坏例子 ----------

def _raw(copyright_text='CC-BY-4.0', checked_at='2026-12-12'):
    return ('id: r-x\ntitle: x\ncategory: 修辞\nstage: 小学\nsource: 自产\n'
            'license: CC-BY-4.0\ncopyright:\n  text: %s\n  annotations: CC-BY-4.0\n'
            'verification:\n  textChecked: true\n  checkedAt: %s\n' % (copyright_text, checked_at))


def selftest():
    tried = 0

    def must(cond, msg):
        nonlocal tried
        tried += 1
        if not cond:
            raise RhetoricError('自检失败：' + msg)

    def expect_error(raw, body, titles, msg):
        nonlocal tried
        tried += 1
        try:
            validate_card(raw, body, 't.md', titles)
        except RhetoricError:
            return
        raise RhetoricError('自检失败：' + msg + '（坏例子居然通过了）')

    # 1. 缺必填字段要报错
    expect_error('title: x\n', 'x' * 100, set(), '缺字段未报错')

    # 2. license 非 CC-BY-4.0 要报错
    raw = _raw().replace('license: CC-BY-4.0', 'license: all-rights-reserved')
    expect_error(raw, 'x' * 100, set(), 'license 非 CC-BY 未报错')

    # 3. copyright.text 非 CC-BY-4.0 要报错
    expect_error(_raw(copyright_text='all-rights-reserved'), 'x' * 100, set(), 'copyright.text 非 CC-BY 未报错')

    # 4. 引用了 poems.json 里没有的诗文要报错（现代文例句拦截）
    expect_error(_raw(), '例句：「今天天气真好」——《现代文选》'.ljust(100, 'x'), {'咏鹅', '静夜思'}, '现代文例句未拦截')

    # 5. 正文过短要报错
    expect_error(_raw(), '太短', set(), '正文过短未报错')

    # 6. 合法卡片要过，且公版例句放行
    raw = _raw()
    body = '这是一张合法的修辞知识卡片，引用公版《咏鹅》作为例句。'.ljust(100, '知')
    card = validate_card(raw, body, 't.md', {'咏鹅', '静夜思'})
    must(card['id'] == 'r-x', '合法卡片未通过')
    must(card['license'] == 'CC-BY-4.0', 'license 未透传')

    print('[rhetoric] --selftest 通过（%d 项：必填字段、license、copyright、公版例句闸门、正文长度、合法放行）' % tried)


def main():
    parser = argparse.ArgumentParser(description='修辞语法知识卡片真源工具')
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument('--build', action='store_true', help='从 Markdown 构建 JSON/checksums')
    actions.add_argument('--check', action='store_true', help='校验并比对派生产物，不写盘')
    actions.add_argument('--selftest', action='store_true', help='检查器自检')
    args = parser.parse_args()
    try:
        if args.selftest:
            selftest()
        else:
            build(args.check or not args.build)
    except (RhetoricError, OSError) as exc:
        print('[rhetoric] ERROR: ' + str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())