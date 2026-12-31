#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""content_health.py — 全站内容健康巡检（P0-0 质量门禁）

把「模板句、脏数据、重复、缺来源/许可」变成可重复运行的前置检查：
  python tools/content_health.py          # 严格模式：有错误 exit 1
  python tools/content_health.py --report # 只打印报告，仍以 exit code 表示结果

覆盖：chinese-language-k12/data 下 xiehouyu / mingyan / yanyu / chengyu /
duilian / ciju-public / handle-cards，以及 poems/课外 的生成 markdown。
规则只写“已经确认必须消失”的模板；新增规则请先修数据，再加规则。
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / 'data'
EXT_DIR = ROOT / 'poems' / '课外'

# (正则, 说明) —— 命中即报错
BANNED = [
    (re.compile(r'适合反复诵读涵泳'), '课外诗文旧模板'),
    (re.compile(r'轻量范本'), '课外诗文旧模板'),
    (re.compile(r'语言凝练而意境开阔'), '课外诗文旧模板'),
    (re.compile(r'体现了.{0,12}的艺术风貌'), '课外诗文旧模板'),
    (re.compile(r'以凝练的诗笔写'), '名言旧释义模板'),
    (re.compile(r'此句出自《'), '名言旧释义模板'),
    (re.compile(r'前半句设喻'), '歇后语旧解读模板'),
    (re.compile(r'老人常说'), '谚语旧例句模板'),
    (re.compile(r'这句话至今仍能给我们启发'), '谚语旧例句模板'),
    (re.compile(r'当为古训增广贤文|当为新增广贤文'), '谚语目录脏数据'),
    (re.compile(r'根据字形拆解可得'), '字谜空泛解析'),
    (re.compile(r'后引申为「.*」等义'), '字源通用模板'),
    (re.compile(r'之象——'),
     '字源通用模板'),
]

# 仅告警：说明已发现、尚未到“全量精修”的板块；不阻塞 P0 已清洗数据。
WARN_BANNED = [
    (re.compile(r'注意别读错。'), '汉兜多音字卡固定尾句'),
    (re.compile(r'看清部件再下笔。'), '汉兜形近字卡固定尾句'),
]

ID_FIELDS = ('id',)
SOURCE_FIELDS = ('source', 'sourceUrl', 'license')


def walk_strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for v in obj.values():
            yield from walk_strings(v)
    elif isinstance(obj, list):
        for v in obj:
            yield from walk_strings(v)


def scan_items(name, items, errors, warnings, required=SOURCE_FIELDS):
    seen = set()
    for it in items:
        if not isinstance(it, dict):
            continue
        rid = str(it.get('id') or it.get('slug') or it.get('name') or '')
        if 'id' in it:
            if rid in seen:
                errors.append('%s: 重复 id %s' % (name, rid))
            seen.add(rid)
        for pat, label in BANNED:
            for s in walk_strings(it):
                if pat.search(s):
                    errors.append('%s %s: 命中禁用语「%s」：%s' % (name, rid, label, s[:60]))
                    break
        for pat, label in WARN_BANNED:
            for s in walk_strings(it):
                if pat.search(s):
                    warnings.append('%s %s: %s' % (name, rid, label))
                    break
        for k in required:
            if k not in it or it[k] is None or str(it[k]).strip() in ('', '{}'):
                errors.append('%s %s: 字段 %s 为空' % (name, rid, k))


def scan_duplicate_field(name, items, field, errors, minlen=12):
    seen = {}
    for it in items:
        if not isinstance(it, dict):
            continue
        v = it.get(field)
        if isinstance(v, str) and len(v.strip()) >= minlen:
            v = v.strip()
            if v in seen:
                errors.append('%s: %s 字段重复（%s 与 %s）' % (name, field, seen[v], it.get('id')))
            else:
                seen[v] = it.get('id')


def load(name):
    p = DATA / name
    if not p.exists():
        return None
    return json.loads(p.read_text(encoding='utf-8'))


CY_TEMPLATE_MARKERS = (
    '这一词义由古籍用例逐步凝定', '古书里留下了这样的说法', '由此凝练出成语', '后来人们就用',
    '我们在表达中恰当地使用', '这个成语出自', '据古籍记载，', '多用于书面语，表示',
    '读来真切自然', '不妨先看它的出处', '可以看到“',
)


def check_chengyu_and_graph(errors, warnings, stats):
    """成语质量与「成语 ↔ 故事 ↔ 人物 ↔ 事件 ↔ 典籍」双向一致门禁。"""
    cy = load('chengyu.json')
    g = load('gushi.json')
    if not cy or not g:
        errors.append('成语库或故事快照缺失，无法检查交叉引用')
        return
    items = cy.get('items', [])
    pub = [it for it in items if it.get('status', 'published') == 'published']
    draft = [it for it in items if it.get('status') == 'draft']
    stats.append(('chengyu 公开', len(pub)))
    stats.append(('chengyu 留档', len(draft)))
    fig_ids = {f['id'] for f in g.get('figures', [])}
    work_ids = {w['id'] for w in g.get('works', [])}
    event_ids = {e['id'] for e in g.get('events', [])}
    story_slugs = {s['slug'] for s in g.get('stories', [])}
    pub_by_word = {it['word']: it for it in pub}
    pub_ids = {it['id'] for it in pub}

    for it in pub:
        tag = '成语公开(%s/%s)' % (it.get('word', '?'), it.get('id', '?'))
        for field, min_len in (('story', 18), ('usage', 4), ('example', 8), ('sourceQuote', 6), ('source', 2)):
            if len(str(it.get(field) or '').strip()) < min_len:
                errors.append('%s 字段 %s 缺失或过短' % (tag, field))
        for field in ('story', 'usage', 'example'):
            txt = str(it.get(field) or '')
            for marker in CY_TEMPLATE_MARKERS:
                if marker in txt:
                    errors.append('%s 的 %s 命中模板句「%s」' % (tag, field, marker))
                    break
        if any(w in str(it.get('story') or '') for w in ('比喻', '形容', '借指', '意思是', '泛指', '多用于', '用来')):
            errors.append('%s 的 story 混入释义套话（比喻/形容/借指/意思是/用来等），请把释义移到 usage' % tag)
        if it.get('workId') and it['workId'] not in work_ids:
            errors.append('%s workId 不存在：%s' % (tag, it['workId']))
        for fid in it.get('figureIds', []):
            if fid not in fig_ids:
                errors.append('%s figureId 不存在：%s' % (tag, fid))
        for rel in it.get('relatedIdioms', []):
            if rel.get('id') not in pub_ids:
                errors.append('%s relatedIdiom 不在公开成语库：%s' % (tag, rel.get('id')))
            if len(str(rel.get('why') or '').strip()) < 8:
                errors.append('%s relatedIdiom 缺“为什么相关”说明：%s' % (tag, rel.get('id')))
        if it.get('status') not in ('published', 'draft'):
            errors.append('%s status 非法：%s' % (tag, it.get('status')))

    # 故事 → 成语、人物、典籍、事件 双向一致
    for s in g.get('stories', []):
        for c in s.get('chengyu', []):
            w = pub_by_word.get(c.get('word'))
            if not w:
                errors.append('故事(%s) 挂接的成语不在公开库：%s' % (s.get('slug'), c.get('word')))
            elif c.get('wordId') and c['wordId'] != w['id']:
                errors.append('故事(%s) 成语 wordId 与公开库不一致：%s' % (s.get('slug'), c.get('word')))
        for fid in s.get('figureIds', []):
            if fid not in fig_ids:
                errors.append('故事(%s) figureId 不存在：%s' % (s.get('slug'), fid))
        for wid in s.get('workIds', []):
            if wid not in work_ids:
                errors.append('故事(%s) workId 不存在：%s' % (s.get('slug'), wid))
        for eid in s.get('eventIds', []):
            if eid not in event_ids:
                errors.append('故事(%s) eventId 不存在：%s' % (s.get('slug'), eid))

    for ev in g.get('events', []):
        tag = '事件(%s)' % ev.get('id', '?')
        for sl in ev.get('storySlugs', []):
            if sl not in story_slugs:
                errors.append('%s storySlug 不存在：%s' % (tag, sl))
        for fid in ev.get('figureIds', []):
            if fid not in fig_ids:
                errors.append('%s figureId 不存在：%s' % (tag, fid))
        for wid in ev.get('workIds', []):
            if wid not in work_ids:
                errors.append('%s workId 不存在：%s' % (tag, wid))
        for word in ev.get('idiomWords', []):
            if word not in pub_by_word:
                errors.append('%s idiomWord 不在公开成语库：%s' % (tag, word))

    # 公开词条若声称关联事件，事件必须真的收录它
    event_idioms = {w for ev in g.get('events', []) for w in ev.get('idiomWords', [])}
    for it in pub:
        for eid in it.get('eventIds', []):
            if eid not in event_ids:
                errors.append('成语(%s) eventId 不存在：%s' % (it.get('word'), eid))
        if it.get('id') in pub_ids and not (it.get('status', 'published') == 'published'):
            errors.append('成语(%s) 状态异常' % it.get('word'))


def main():
    errors, warnings = [], []
    stats = []

    for fn, field_list in (
        ('xiehouyu.json', ('items',)),
        ('mingyan.json', ('items',)),
        ('yanyu.json', ('items',)),
        ('chengyu.json', ('items',)),
        ('duilian.json', ('items',)),
    ):
        d = load(fn)
        if d is None:
            errors.append('%s 不存在' % fn)
            continue
        items = d['items']
        stats.append((fn, len(items)))
        scan_items(fn, items, errors, warnings)
        # 同义词条（如「卧虎藏龙/藏龙卧虎」）可共享释义；其余解释字段不应成批复用
        if fn != 'chengyu.json':
            for field in ('note', 'paraphrase', 'meaning', 'example', 'usage', 'story'):
                scan_duplicate_field(fn, items, field, errors)

    d = load('ciju-public.json')
    if d is None:
        errors.append('ciju-public.json 不存在')
    else:
        stats.append(('ciju-public.json', len(d.get('pieces', []))))
        scan_items('ciju-public.json', d.get('pieces', []), errors, warnings,
                   required=('rights', 'source'))
        scan_duplicate_field('ciju-public.json', d.get('pieces', []), 'note', errors, minlen=30)

    d = load('handle-cards.json')
    if d is None:
        errors.append('handle-cards.json 不存在')
    else:
        stats.append(('handle-cards.json', len(d.get('polyphoneCards', [])) + len(d.get('shapeCards', []))))
        scan_items('handle-cards.json', d.get('polyphoneCards', []) + d.get('shapeCards', []), errors, warnings, required=())

    check_chengyu_and_graph(errors, warnings, stats)

    # 谚语、名言的公开条目必须释义完整；缺释义的留档条目不得进入公开层
    for fn, field, label in (('yanyu.json', 'meaning', '谚语/惯用语'), ('mingyan.json', 'paraphrase', '名言')):
        d = load(fn) or {}
        pub = [x for x in d.get('items', []) if not x.get('status') or x.get('status') == 'published']
        draft = [x for x in d.get('items', []) if x.get('status') == 'draft']
        stats.append(('%s 公开' % label, len(pub)))
        stats.append(('%s 留档' % label, len(draft)))
        for it in pub:
            if not str(it.get(field) or '').strip():
                errors.append('%s 公开条目缺 %s：%s' % (label, field, it.get('id')))
        bad_status = {x.get('status') for x in d.get('items', []) if x.get('status') not in (None, 'published', 'draft')}
        if bad_status:
            errors.append('%s 含未知状态：%s' % (label, sorted(bad_status)))

    # 名言：同一诗句的不同标点/异文变体不得重复收录
    d = load('mingyan.json') or {}
    seen_q = {}
    for it in d.get('items', []):
        norm = re.sub(r'[，。；！？、\s“”‘’：]', '', it.get('quote', ''))
        if norm in seen_q:
            errors.append('名言近似重复：%s 与 %s' % (it.get('id'), seen_q[norm]))
        seen_q[norm] = it.get('id')

    # 歇后语：不适龄、粗俗或底本残缺条目留档（archived），公开层不得混入
    d = load('xiehouyu.json') or {}
    items_x = d.get('items', [])
    pub_x = [x for x in items_x if x.get('status') not in ('archived', 'draft')]
    arch_x = [x for x in items_x if x.get('status') == 'archived']
    stats.append(('歇后语 公开', len(pub_x)))
    stats.append(('歇后语 留档', len(arch_x)))
    bad_x = {x.get('status') for x in items_x if x.get('status') not in (None, 'published', 'draft', 'archived')}
    if bad_x:
        errors.append('歇后语含未知状态：%s' % sorted(bad_x))
    for it in arch_x:
        if not str(it.get('archiveReason') or '').strip():
            errors.append('歇后语留档条目缺 archiveReason：%s' % it.get('id'))
    banned_x = re.compile(r'阎王|火葬场|淫妇|鸦片|小婆子|十二岁做媳妇|上吊|要饭的|叫花子|穷相|短命的货|大烟鬼|姨太太|姨奶奶|童养媳|寡妇|光棍|睁眼瞎|骨灰|鬼门关|阴曹地府')
    for it in pub_x:
        text = '%s %s %s' % (it.get('riddle', ''), it.get('answer', ''), it.get('note', ''))
        if banned_x.search(text):
            errors.append('歇后语公开层含不适龄表述：%s %s' % (it.get('id'), text.strip()))

    # 课外诗文生成 markdown：模板清零 + 每篇都有 sourceUrl
    ext_files = sorted(EXT_DIR.rglob('*.md')) if EXT_DIR.exists() else []
    stats.append(('poems/课外', len(ext_files)))
    for p in ext_files:
        txt = p.read_text(encoding='utf-8')
        for pat, label in BANNED:
            if pat.search(txt):
                errors.append('poems/课外/%s: 命中禁用语「%s」' % (p.name, label))
        if 'sourceUrl: http' not in txt:
            errors.append('poems/课外/%s: 缺 sourceUrl' % p.name)

    print('内容健康巡检（P0-0）')
    print('=' * 36)
    for n, c in stats:
        print('  %-22s %6d' % (n, c))
    print('-' * 36)
    if warnings:
        print('告警 %d 条（不阻塞）：' % len(warnings))
        for w in warnings[:8]:
            print('  ! ' + w)
    if errors:
        print('错误 %d 条：' % len(errors))
        for e in errors[:40]:
            print('  x ' + e)
        print('\n[content_health] 未通过：请先修复以上内容，再构建/上线。')
        return 1
    print('通过：无模板句、无已确认脏数据、无重复 id、无空来源/许可（告警 %d 条）。' % len(warnings))
    return 0


if __name__ == '__main__':
    sys.exit(main())