#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""阶段 7 · 谚语与惯用语 500 条（谚语 300 + 惯用语 200）。

原文：谚语取自公版《增广贤文》（维基文库）；惯用语为民间口传常用语。
释义与例句为本站自撰（CC BY 4.0）。
产物：data/yanyu.json + yanyu/<类别>/<id>.md
"""
import hashlib, json, shutil, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'yanyu'
DATA = ROOT / 'data' / 'yanyu.json'
SUMS = ROOT / 'data' / 'yanyu-checksums.json'
SRC = ROOT / 'data' / '_expansion' / 'yanyu_extra.json'
CATS = ['谚语', '惯用语']


def die(msg):
    print('[yanyu] ERROR: ' + msg, file=sys.stderr)
    sys.exit(1)


def load_items():
    if not SRC.exists():
        die('缺少 data/_expansion/yanyu_extra.json')
    return json.loads(SRC.read_text(encoding='utf-8'))['items']


def md_text(it):
    L = ['---', 'id: ' + it['id'], 'kind: ' + it['kind'], 'text: ' + it['text'],
         'theme: ' + it['theme'], 'license: ' + it['license'], '---', '',
         '# ' + it['text'], '',
         '> %s · %s · %s' % (it['kind'], it['theme'], it['stage']), '']
    if it['meaning'].strip():
        L += ['## 释义', '', it['meaning'], '']
    if it['example'].strip():
        L += ['## 例句', '', it['example'], '']
    L += ['**来源**：' + it['source'], '']
    return '\n'.join(L)


def payload(items):
    cats = {k: sum(1 for x in items if x['kind'] == k) for k in CATS}
    return json.dumps({'count': len(items), 'categories': cats, 'items': items}, ensure_ascii=False, indent=1)


def sums(items):
    return json.dumps({x['id']: hashlib.sha256(json.dumps(x, ensure_ascii=False, sort_keys=True).encode('utf-8')).hexdigest()[:16] for x in items}, ensure_ascii=False, indent=1)


def validate(items):
    probs = []
    if len(items) != 500:
        probs.append('条数 %d != 500' % len(items))
    if len({x['id'] for x in items}) != len(items):
        probs.append('id 重复')
    if len({x['text'] for x in items}) != len(items):
        probs.append('正文重复')
    if sum(1 for x in items if x['kind'] == '谚语') < 300:
        probs.append('谚语不足 300')
    if sum(1 for x in items if x['kind'] == '惯用语') < 200:
        probs.append('惯用语不足 200')
    required = ('id', 'kind', 'text', 'theme', 'source', 'sourceUrl', 'license', 'copyright', 'stage', 'grade', 'verification')
    for x in items:
        for k in required:
            if not str(x.get(k, '')).strip():
                probs.append('%s 缺 %s' % (x.get('id'), k))
        if x['kind'] == '惯用语' and not str(x.get('meaning', '')).strip():
            probs.append('%s 惯用语缺释义' % x.get('id'))
        joined = str(x.get('meaning', '')) + ' ' + str(x.get('example', ''))
        for bad in ('老人常说：', '这句话至今仍能给我们启发', '当为古训增广贤文', '当为新增广贤文的上篇部分', '从自然景物与农事说起，借物明理'):
            if bad in joined:
                probs.append('%s 含模板/脏文案：%s' % (x.get('id'), bad))
        if x['kind'] not in CATS:
            probs.append('%s 类别非法' % x['id'])
        if len(x['text']) < (2 if x['kind'] == '惯用语' else 3) or len(x['text']) > 40:
            probs.append('%s 正文长度异常' % x['id'])
    return probs


def build():
    items = load_items(); probs = validate(items)
    if probs:
        die('校验失败：' + '；'.join(probs[:6]))
    if OUT.exists():
        shutil.rmtree(OUT)
    for it in items:
        d = OUT / it['kind']; d.mkdir(parents=True, exist_ok=True)
        (d / (it['id'] + '.md')).write_text(md_text(it), encoding='utf-8')
    DATA.write_text(payload(items), encoding='utf-8')
    SUMS.write_text(sums(items), encoding='utf-8')
    print('[yanyu] %d 条 → %s + %s' % (len(items), OUT.relative_to(ROOT), DATA.relative_to(ROOT)))


def check():
    items = load_items(); probs = validate(items)
    if not DATA.exists() or DATA.read_text(encoding='utf-8') != payload(items):
        probs.append('data/yanyu.json 与当场构建不一致')
    if not SUMS.exists() or SUMS.read_text(encoding='utf-8') != sums(items):
        probs.append('data/yanyu-checksums.json 不一致')
    files = sorted(OUT.rglob('*.md')) if OUT.exists() else []
    if len(files) != len(items):
        probs.append('文件数 %d != %d' % (len(files), len(items)))
    for it in items:
        f = OUT / it['kind'] / (it['id'] + '.md')
        if not f.exists() or f.read_text(encoding='utf-8') != md_text(it):
            probs.append('%s 文件不一致' % it['id'])
    if probs:
        for p in probs[:12]:
            print('[yanyu] CHECK FAIL: ' + p)
        die('谚语与惯用语校验失败 %d 处' % len(probs))
    print('[yanyu] --check 通过：500 条（谚语 300 + 惯用语 200），来源齐备，未精修释义不展示模板，产物一致')


def selftest():
    items = load_items()
    bad = [{'id': 'x', 'kind': '未知', 'text': '短', 'theme': '', 'meaning': '', 'example': '', 'source': '', 'sourceUrl': '', 'license': '', 'copyright': '', 'stage': '', 'grade': '', 'verification': ''}]
    ok = [len(items) == 500, not validate(items), bool(validate(bad))]
    if not all(ok):
        die('selftest 失败: %r' % ok)
    print('[yanyu] selftest 通过：配额、字段与坏例子拦截都试到了')
    return 0


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        sys.exit(selftest())
    elif '--check' in sys.argv:
        check()
    else:
        build()
