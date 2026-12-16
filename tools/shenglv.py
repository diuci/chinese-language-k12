#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""声律启蒙真源工具。

    python tools/shenglv.py --build
    python tools/shenglv.py --check
    python tools/shenglv.py --selftest

沿用本仓质量协议：
  * 原文为清·车万育《声律启蒙》（1705 年作者卒，公有领域）；
  * 「读一读」解析为本仓自产，CC-BY-4.0；
  * 每条必须有 source / license / copyright / verification；
  * 30 篇齐全（上卷 15、下卷 15），order 连续不重复，每篇 3 段原文 + 解析。
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT / 'shenglv'
DATA_DIR = ROOT / 'data'
JSON_PATH = DATA_DIR / 'shenglv.json'
SUMS_PATH = DATA_DIR / 'shenglv-checksums.json'

CONTENT_VERSION = 'shenglv-md-v1'
SCHEMA_VERSION = 1
EXPECT_COUNT = 30
VOLUMES = ('上卷', '下卷')


class ShenglvError(Exception):
    pass


def die(msg):
    raise ShenglvError(msg)


def split_frontmatter(text, rel):
    lines = text.splitlines()
    if not lines or lines[0].strip() != '---':
        die('%s: 缺少 frontmatter' % rel)
    try:
        end = lines.index('---', 1)
    except ValueError:
        die('%s: frontmatter 未闭合' % rel)
    return '\n'.join(lines[1:end]), '\n'.join(lines[end + 1:]).strip()


def top_level(raw):
    meta = {}
    for line in raw.splitlines():
        if not line.strip() or line.lstrip().startswith('#') or line.startswith(' '):
            continue
        key, _, value = line.partition(':')
        meta[key.strip()] = value.strip()
    return meta


def nested(raw, block):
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


def parse_item(raw, body, rel):
    meta = top_level(raw)
    for field in ('id', 'order', 'title', 'volume', 'rhyme', 'source', 'license'):
        if not str(meta.get(field, '')).strip():
            die('%s: 缺少必填字段 %s' % (rel, field))
    if not re.fullmatch(r'[a-z0-9][a-z0-9-]*', meta['id']):
        die('%s: id「%s」不合法' % (rel, meta['id']))
    try:
        order = int(meta['order'])
    except ValueError:
        die('%s: order 必须是整数' % rel)
    if not 1 <= order <= EXPECT_COUNT:
        die('%s: order 超出 1..%d' % (rel, EXPECT_COUNT))
    if meta['volume'] not in VOLUMES:
        die('%s: volume 必须是 上卷/下卷' % rel)
    if meta['license'] != 'public-domain':
        die('%s: 原文 license 必须是 public-domain' % rel)
    cp = nested(raw, 'copyright')
    if cp.get('text') != 'public-domain':
        die('%s: copyright.text 必须是 public-domain' % rel)
    if cp.get('annotations') != 'CC-BY-4.0':
        die('%s: copyright.annotations 必须是 CC-BY-4.0' % rel)
    ver = nested(raw, 'verification')
    if not ver.get('checkedAt'):
        die('%s: 缺少 verification.checkedAt' % rel)

    lines = body.splitlines()
    if not lines or lines[0].strip() != '# ' + meta['title']:
        die('%s: 正文必须以「# %s」开头' % (rel, meta['title']))
    try:
        cut = lines.index('## 读一读')
    except ValueError:
        die('%s: 缺少「## 读一读」小节' % rel)
    paras = [p.strip() for p in '\n'.join(lines[1:cut]).split('\n\n') if p.strip() and not p.strip().startswith('>')]
    if len(paras) != 3:
        die('%s: 原文应为 3 段，实际 %d 段' % (rel, len(paras)))
    for p in paras:
        if len(p) < 30:
            die('%s: 有一段原文过短，疑似残缺' % rel)
    analysis = '\n'.join(lines[cut + 1:]).strip()
    if len(analysis) < 60:
        die('%s: 读一读解析过短（<60 字）' % rel)
    return {
        'id': meta['id'],
        'order': order,
        'title': meta['title'],
        'volume': meta['volume'],
        'rhyme': meta['rhyme'],
        'source': meta['source'],
        'license': meta['license'],
        'paragraphs': paras,
        'analysis': analysis,
    }


def load_items():
    if not SRC_DIR.exists():
        die('shenglv/ 目录不存在')
    items = []
    seen_ids = set()
    seen_orders = set()
    for path in sorted(SRC_DIR.glob('*.md')):
        rel = path.relative_to(ROOT).as_posix()
        raw, body = split_frontmatter(path.read_text(encoding='utf-8'), rel)
        item = parse_item(raw, body, rel)
        if item['id'] in seen_ids:
            die('id 重复：%s' % item['id'])
        if item['order'] in seen_orders:
            die('order 重复：%s' % item['order'])
        seen_ids.add(item['id'])
        seen_orders.add(item['order'])
        items.append(item)
    if len(items) != EXPECT_COUNT:
        die('声律启蒙应有 %d 篇，实际 %d 篇' % (EXPECT_COUNT, len(items)))
    if sorted(seen_orders) != list(range(1, EXPECT_COUNT + 1)):
        die('order 必须恰好覆盖 1..%d' % EXPECT_COUNT)
    if sum(1 for x in items if x['volume'] == '上卷') != 15 or sum(1 for x in items if x['volume'] == '下卷') != 15:
        die('上卷与下卷必须各 15 篇')
    items.sort(key=lambda x: x['order'])
    return items


def js_hash(value):
    return hashlib.sha256(json.dumps(value, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()


def build(check_only):
    items = load_items()
    model = {
        'contentVersion': CONTENT_VERSION,
        'schemaVersion': SCHEMA_VERSION,
        'count': len(items),
        'items': items,
    }
    sums = {x['id']: js_hash(x) for x in items}
    if check_only:
        if not JSON_PATH.exists():
            die('data/shenglv.json 不存在，先跑 --build')
        old = json.loads(JSON_PATH.read_text(encoding='utf-8'))
        if old != model:
            die('data/shenglv.json 与真源不一致：先跑 --build 再提交')
        old_sums = json.loads(SUMS_PATH.read_text(encoding='utf-8')) if SUMS_PATH.exists() else {}
        if old_sums != sums:
            die('data/shenglv-checksums.json 与真源不一致：先跑 --build 再提交')
        print('[shenglv] --check 通过（%d 篇，派生产物一致）' % len(items))
    else:
        DATA_DIR.mkdir(exist_ok=True)
        JSON_PATH.write_text(json.dumps(model, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        SUMS_PATH.write_text(json.dumps(sums, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print('[shenglv] --build 完成：%d 篇 → data/shenglv.json + checksums' % len(items))


def _raw(**kw):
    vals = {'id': 'shenglv-x', 'order': '1', 'title': '一东', 'volume': '上卷', 'rhyme': '东',
            'source': '清·车万育《声律启蒙》（公版）', 'license': 'public-domain'}
    vals.update(kw)
    return ('id: {id}\norder: {order}\ntitle: {title}\nvolume: {volume}\nrhyme: {rhyme}\n'
            'source: {source}\nlicense: {license}\ncopyright:\n  text: public-domain\n  annotations: CC-BY-4.0\n'
            'verification:\n  textChecked: true\n  checkedAt: 2026-12-16\n').format(**vals)


def _body(title='一东', paras=3, analysis='解' * 80):
    b = ['# ' + title, '']
    for i in range(paras):
        b += ['对' * 60, '']
    b += ['## 读一读', '', analysis]
    return '\n'.join(b)


def selftest():
    tried = 0

    def expect_error(raw, body, msg):
        nonlocal tried
        tried += 1
        try:
            parse_item(raw, body, 't.md')
        except ShenglvError:
            return
        raise ShenglvError('自检失败：' + msg + '（坏例子居然通过了）')

    ok = parse_item(_raw(), _body(), 't.md')
    tried += 1
    if ok['order'] != 1 or ok['rhyme'] != '东':
        raise ShenglvError('自检失败：合法样张未通过')
    expect_error(_raw(license='CC-BY-4.0'), _body(), '原文 license 非公版未报错')
    expect_error(_raw(), _body(paras=2), '原文段数不足未报错')
    expect_error(_raw(), _body(analysis='太短'), '解析过短未报错')
    expect_error(_raw(order='abc'), _body(), 'order 非整数未报错')
    expect_error(_raw(volume='中卷'), _body(), 'volume 非法未报错')
    print('[shenglv] --selftest 通过（%d 项）' % tried)


def main():
    parser = argparse.ArgumentParser(description='声律启蒙真源工具')
    g = parser.add_mutually_exclusive_group()
    g.add_argument('--build', action='store_true')
    g.add_argument('--check', action='store_true')
    g.add_argument('--selftest', action='store_true')
    args = parser.parse_args()
    try:
        if args.selftest:
            selftest()
        else:
            build(args.check or not args.build)
    except (ShenglvError, OSError, json.JSONDecodeError) as exc:
        print('[shenglv] ERROR: ' + str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())