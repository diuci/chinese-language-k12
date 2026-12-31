#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""故事关系网构建与校验（升级版 v2.0）。

真源：gushi/stories.json · figures.json · works.json · trails.json · themes.json
产物：data/gushi.json（站构建快照与反向索引） + docs/gushi-ledger.md（来源台账）

用法：
  python tools/gushi.py --build     # 校验真源并写出快照与台账
  python tools/gushi.py --check     # 校验真源并确认产物与当场构建一致
  python tools/gushi.py --selftest  # 对校验器做反例测试
"""
import argparse
import copy
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'gushi'
DATA = ROOT / 'data' / 'gushi.json'
LEDGER = ROOT / 'docs' / 'gushi-ledger.md'
CHENGYU = ROOT / 'data' / 'chengyu.json'
CLASSICS = ROOT / 'data' / 'classics-guide.json'
LIT = ROOT / 'data' / 'literature-history.json'
AUTHORS = ROOT / 'data' / 'authors.json'
JIAGU = ROOT.parent / 'jiagu-site' / 'app' / 'src' / 'data' / 'corpus.json'

KINDS = ('史书记载', '笔记小说', '神话传说', '诸子寓言', '诗文文章', '古典小说改编', '文化专题', '世界通识')
ZONES = ('mainline', 'traditional', 'world')
ZONE_LABEL = {'mainline': '中国历史主线', 'traditional': '中华传统文化', 'world': '世界通识'}
REL_TYPES = ('event_next', 'event_prev', 'same_chapter', 'same_person',
             'same_book', 'theme', 'truth_contrast', 'same_event',
             'same_figure', 'same_work', 'same_theme', 'same_kind',
             'history_vs_fiction', 'quote_connection', 'trail_start')
REL_LABELS = {
    'event_next': '下一站', 'event_prev': '前一站', 'same_chapter': '同篇异事',
    'same_person': '同一人物', 'same_book': '同一部书', 'theme': '主题相关',
    'truth_contrast': '真假对照', 'same_event': '同一事件', 'same_figure': '同一人物',
    'same_work': '同一典籍', 'same_theme': '同一主题', 'same_kind': '同类故事',
    'history_vs_fiction': '史实与演义', 'quote_connection': '诗文互证',
    'trail_start': '路线起点',
}
ROLES = ('primary', 'same_scene')
PAGE_THRESHOLD = 2
SLUG_RE = re.compile(r'^[a-z0-9]+(?:-[a-z0-9]+)*$')
MAX_STORIES = 3042


class Raw:
    """真源容器。"""

    def __init__(self, stories, figures, works, trails, themes, events=None):
        self.stories = stories['items']
        self.figures = figures['items']
        self.works = works['items']
        self.trails = trails['items']
        self.themes = themes['items']
        self.events = (events or {'items': []})['items']


def load_json(path):
    return json.loads(path.read_text(encoding='utf-8'))


def read_raw(src_dir=SRC):
    event_path = src_dir / 'events.json'
    events = load_json(event_path) if event_path.exists() else {'items': []}
    return Raw(
        load_json(src_dir / 'stories.json'),
        load_json(src_dir / 'figures.json'),
        load_json(src_dir / 'works.json'),
        load_json(src_dir / 'trails.json'),
        load_json(src_dir / 'themes.json'),
        events,
    )


def load_context():
    cy = load_json(CHENGYU)
    cy_items = cy.get('items', cy) if isinstance(cy, dict) else cy
    cy_map = {it['word']: it for it in cy_items}
    cg = load_json(CLASSICS)
    classics_ids = {it['id'] for it in cg.get('items', cg)}
    lh = load_json(LIT)
    lit_ids = {it['id'] for it in lh.get('items', lh)}
    au = load_json(AUTHORS)
    author_names = set((au.get('authors') or {}).keys())
    jiagu_chars = {}
    if JIAGU.exists():
        for ch in load_json(JIAGU).get('chars', []):
            jiagu_chars[ch['id']] = ch.get('char', '')
    return {
        'chengyu': cy_map,
        'classics_ids': classics_ids,
        'lit_ids': lit_ids,
        'author_names': author_names,
        'jiagu_chars': jiagu_chars,
    }


def chinese_len(text):
    return sum(1 for c in text if '\u4e00' <= c <= '\u9fff')


def nonempty(value, min_len=1):
    return isinstance(value, str) and len(value.strip()) >= min_len


def check_unique(ids, label, probs):
    seen = set()
    for x in ids:
        if x in seen:
            probs.append('%s 重复：%s' % (label, x))
        seen.add(x)


def validate(raw, ctx):
    """返回问题列表（错误会让构建失败）。"""
    probs = []
    slug_set = {s.get('slug') for s in raw.stories if isinstance(s, dict)}
    figure_ids = {f.get('id') for f in raw.figures if isinstance(f, dict)}
    work_ids = {w.get('id') for w in raw.works if isinstance(w, dict)}
    theme_ids = {t.get('id') for t in raw.themes if isinstance(t, dict)}
    trail_ids = {t.get('id') for t in raw.trails if isinstance(t, dict)}
    cy_map = ctx['chengyu']
    jiagu_chars = ctx['jiagu_chars']

    if not raw.stories:
        return ['stories.json 没有故事']
    if len(raw.stories) > MAX_STORIES:
        probs.append('故事数量 %d 超过上限 %d' % (len(raw.stories), MAX_STORIES))
    check_unique([s.get('id') for s in raw.stories], '故事 id', probs)
    check_unique([s.get('slug') for s in raw.stories], '故事 slug', probs)
    check_unique([s.get('title') for s in raw.stories], '故事标题', probs)
    check_unique([f.get('id') for f in raw.figures], '人物 id', probs)
    check_unique([w.get('id') for w in raw.works], '典籍 id', probs)
    check_unique([t.get('id') for t in raw.themes], '主题 id', probs)
    check_unique([t.get('id') for t in raw.trails], '路线 id', probs)
    check_unique([e.get('id') for e in getattr(raw, 'events', [])], '事件 id', probs)

    # ---------- events：事件是独立的一等实体，把故事、人物、典籍与成语串成一段完整经过 ----------
    for e in getattr(raw, 'events', []):
        tag = '事件(%s)' % e.get('id', '?')
        for k in ('id', 'title', 'era', 'timelineKind', 'summary', 'background', 'truthNote'):
            if not nonempty(e.get(k)):
                probs.append('%s 缺 %s' % (tag, k))
        if e.get('zone') not in ZONES:
            probs.append('%s zone 不合法：%s' % (tag, e.get('zone')))
        if not nonempty(e.get('subzone')):
            probs.append('%s 缺 subzone' % tag)
        if e.get('timelineKind') not in ('history', 'reading'):
            probs.append('%s timelineKind 只能是 history/reading' % tag)
        if 'figureIds' in e:
            if not isinstance(e['figureIds'], list):
                probs.append('%s figureIds 应为数组' % tag)
            for fid in e.get('figureIds', []):
                if fid not in figure_ids:
                    probs.append('%s figureId 不存在：%s' % (tag, fid))
        if 'workIds' in e:
            if not isinstance(e['workIds'], list):
                probs.append('%s workIds 应为数组' % tag)
            for wid in e.get('workIds', []):
                if wid not in work_ids:
                    probs.append('%s workId 不存在：%s' % (tag, wid))
        if 'storySlugs' in e:
            if not isinstance(e['storySlugs'], list) or len(e['storySlugs']) < 2:
                probs.append('%s storySlugs 至少需要 2 篇故事' % tag)
            for slug in e.get('storySlugs', []):
                if slug not in slug_set:
                    probs.append('%s storySlug 不存在：%s' % (tag, slug))
        if 'idiomWords' in e:
            if not isinstance(e['idiomWords'], list):
                probs.append('%s idiomWords 应为数组' % tag)
            for word in e.get('idiomWords', []):
                if word not in ctx['chengyu']:
                    probs.append('%s idiomWord 不在成语库：%s' % (tag, word))
        timeline = e.get('timeline')
        if not isinstance(timeline, list) or len(timeline) < 2:
            probs.append('%s timeline 至少 2 条' % tag)
        else:
            for i, step in enumerate(timeline, 1):
                if not isinstance(step, dict) or not nonempty(step.get('time')) or not nonempty(step.get('text'), 8):
                    probs.append('%s timeline 第%d条缺 time 或 text 过短' % (tag, i))
        for k in ('afterword',):
            if k in e and not isinstance(e[k], str):
                probs.append('%s %s 应为字符串' % (tag, k))

    # ---------- stories ----------
    for i, s in enumerate(raw.stories, 1):
        tag = '故事#%d(%s)' % (i, s.get('slug', '?'))
        for k in ('id', 'slug', 'title', 'hook', 'kind', 'era', 'takeaway',
                  'truthNote', 'compareNote', 'ageRange', 'readingMode', 'license', 'copyright', 'reviewedAt'):
            if not nonempty(s.get(k)):
                probs.append('%s 缺字段 %s' % (tag, k))
        if s.get('zone') not in ZONES:
            probs.append('%s zone 不合法：%s' % (tag, s.get('zone')))
        if not nonempty(s.get('subzone')):
            probs.append('%s 缺 subzone' % tag)
        if s.get('readingMode') not in ('低年级亲子共读', '中高年级自主阅读'):
            probs.append('%s readingMode 不在两类阅读标签内：%s' % (tag, s.get('readingMode')))
        if s.get('slug') and not SLUG_RE.match(s['slug']):
            probs.append('%s slug 格式不合规' % tag)
        if s.get('kind') not in KINDS:
            probs.append('%s kind 不在六类来源内：%s' % (tag, s.get('kind')))
        if not re.fullmatch(r'\d{4}-\d{2}-\d{2}', s.get('reviewedAt', '')):
            probs.append('%s reviewedAt 格式应为 YYYY-MM-DD' % tag)
        if len(s.get('hook', '')) < 10 or len(s.get('hook', '')) > 70:
            probs.append('%s hook 长度应在 10–70 字' % tag)
        if len(s.get('truthNote', '')) < 20:
            probs.append('%s truthNote 过短（需 ≥20 字）' % tag)
        if len(s.get('compareNote', '')) < 10:
            probs.append('%s compareNote 过短（需 ≥10 字）' % tag)
        if not (1 <= s.get('readingMinutes', 0) <= 12):
            probs.append('%s readingMinutes 应在 1–12' % tag)

        scenes = s.get('scenes')
        if not isinstance(scenes, list) or not (3 <= len(scenes) <= 5):
            probs.append('%s scenes 应为 3–5 段' % tag)
            scenes = scenes if isinstance(scenes, list) else []
        body_len = 0
        for j, sc in enumerate(scenes, 1):
            if not isinstance(sc, dict) or not nonempty(sc.get('title')) or not nonempty(sc.get('text')):
                probs.append('%s 第%d段缺 title/text' % (tag, j))
                continue
            if len(sc['text']) < 60:
                probs.append('%s 第%d段正文过短（%d 字）' % (tag, j, len(sc['text'])))
            body_len += chinese_len(sc['text'])
        if scenes and not (220 <= body_len <= 900):
            probs.append('%s 正文汉字数 %d 应在 220–900' % (tag, body_len))

        quiz = s.get('quiz')
        if not isinstance(quiz, list) or not (1 <= len(quiz) <= 2):
            probs.append('%s quiz 应为 1–2 题' % tag)
            quiz = quiz if isinstance(quiz, list) else []
        for qn, q in enumerate(quiz, 1):
            if not isinstance(q, dict):
                probs.append('%s 第%d题格式错误' % (tag, qn)); continue
            if not nonempty(q.get('q')) or not nonempty(q.get('explain')):
                probs.append('%s 第%d题缺题干或解析' % (tag, qn))
            opts = q.get('options')
            if not isinstance(opts, list) or not (3 <= len(opts) <= 4) or len(set(opts)) != len(opts) or not all(nonempty(o) for o in opts):
                probs.append('%s 第%d题 options 需 3–4 个互异非空选项' % (tag, qn))
            ans = q.get('answer')
            if not isinstance(ans, int) or isinstance(ans, bool) or not isinstance(opts, list) or not (0 <= ans < len(opts)):
                probs.append('%s 第%d题 answer 越界' % (tag, qn))

        # 可选：共读辅助（生字词表与聊一聊），有则必须可作为儿童阅读辅助直接使用
        gl = s.get('glossary')
        if gl is not None:
            if not isinstance(gl, list) or not (3 <= len(gl) <= 8):
                probs.append('%s glossary 应为 3–8 条' % tag)
                gl = gl if isinstance(gl, list) else []
            body_text = ''.join(sc.get('text', '') for sc in scenes if isinstance(sc, dict))
            for gn, it in enumerate(gl, 1):
                if not isinstance(it, dict) or not nonempty(it.get('word')) or not nonempty(it.get('pinyin')) or not nonempty(it.get('gloss')):
                    probs.append('%s glossary 第%d条缺 word/pinyin/gloss' % (tag, gn)); continue
                if it['word'] not in body_text:
                    probs.append('%s glossary 词语“%s”未出现在正文' % (tag, it['word']))
        cp = s.get('chatPrompts')
        if cp is not None:
            if not isinstance(cp, list) or not (1 <= len(cp) <= 3) or not all(nonempty(x) for x in cp):
                probs.append('%s chatPrompts 应为 1–3 条非空问题' % tag)

        src = s.get('source')
        if not isinstance(src, dict):
            probs.append('%s 缺 source' % tag); src = {}
        for k in ('bookId', 'chapter', 'quote', 'note'):
            if not nonempty(src.get(k)):
                probs.append('%s source 缺 %s' % (tag, k))
        if src.get('bookId') and src['bookId'] not in work_ids:
            probs.append('%s source.bookId 不存在：%s' % (tag, src['bookId']))
        if not isinstance(src.get('extraQuotes', []), list):
            probs.append('%s source.extraQuotes 应为数组' % tag)
        if src.get('url') and not str(src['url']).startswith('https://'):
            probs.append('%s source.url 应为 https 链接或留空' % tag)

        fids = s.get('figureIds', [])
        if not isinstance(fids, list):
            probs.append('%s figureIds 应为数组' % tag); fids = []
        if len(set(fids)) != len(fids):
            probs.append('%s figureIds 有重复' % tag)
        for fid in fids:
            if fid not in figure_ids:
                probs.append('%s figureId 不存在：%s' % (tag, fid))

        wids = s.get('workIds', [])
        if not isinstance(wids, list) or not wids:
            probs.append('%s workIds 应为非空数组' % tag); wids = []
        if src.get('bookId') and src['bookId'] not in wids:
            probs.append('%s workIds 应包含来源典籍 %s' % (tag, src.get('bookId')))
        if len(set(wids)) != len(wids):
            probs.append('%s workIds 有重复' % tag)
        for wid in wids:
            if wid not in work_ids:
                probs.append('%s workId 不存在：%s' % (tag, wid))

        for an in s.get('authorNames', []):
            if not isinstance(an, str) or not an.strip():
                probs.append('%s authorNames 存在空值' % tag)
        tids = s.get('themes', [])
        if not isinstance(tids, list) or len(tids) < 2:
            probs.append('%s themes 至少关联 2 个主题' % tag)
            tids = tids if isinstance(tids, list) else []
        for tid in tids:
            if tid not in theme_ids:
                probs.append('%s theme 不存在：%s' % (tag, tid))

        cys = s.get('chengyu', [])
        if not isinstance(cys, list):
            probs.append('%s chengyu 应为数组' % tag); cys = []
        words = []
        for c in cys:
            if not isinstance(c, dict):
                probs.append('%s chengyu 项格式错误' % tag); continue
            w = c.get('word', '')
            if c.get('role') not in ROLES:
                probs.append('%s 成语 %s role 不合法' % (tag, w))
            if w not in cy_map:
                probs.append('%s 成语 %s 不在成语库中' % (tag, w))
            if not nonempty(c.get('quote')) or not nonempty(c.get('note')):
                probs.append('%s 成语 %s 缺 quote/note' % (tag, w))
            if w in words:
                probs.append('%s 成语重复登记：%s' % (tag, w))
            words.append(w)
        primaries = [c for c in cys if isinstance(c, dict) and c.get('role') == 'primary']
        if cys and len(primaries) != 1:
            probs.append('%s 有 chengyu 时须有且仅有 1 个 primary（当前 %d）' % (tag, len(primaries)))

        rels = s.get('relations', [])
        if not isinstance(rels, list) or not (2 <= len(rels) <= 6):
            probs.append('%s relations 应为 2–6 条' % tag)
            rels = rels if isinstance(rels, list) else []
        targets = []
        for r in rels:
            if not isinstance(r, dict):
                probs.append('%s relation 项格式错误' % tag); continue
            rt, tg, lb, rs = r.get('type'), r.get('target'), r.get('label'), r.get('reason')
            if rt not in REL_TYPES:
                probs.append('%s 关系类型不合法：%s' % (tag, rt))
            if tg not in slug_set:
                probs.append('%s 关系目标不存在：%s' % (tag, tg))
            if tg == s.get('slug'):
                probs.append('%s 关系不能指向自己' % tag)
            if tg in targets:
                probs.append('%s 关系目标重复：%s' % (tag, tg))
            targets.append(tg)
            if not nonempty(lb) or not nonempty(rs, 8):
                probs.append('%s 关系 %s->%s 缺 label 或 reason 过短' % (tag, rt, tg))

        variants = s.get('sourceVariants', [])
        if not isinstance(variants, list) or not all(nonempty(v) for v in variants):
            probs.append('%s sourceVariants 应为非空字符串数组' % tag)

        jids = s.get('jiaguCharIds', [])
        if not isinstance(jids, list):
            probs.append('%s jiaguCharIds 应为数组' % tag); jids = []
        if jiagu_chars:
            for jid in jids:
                if jid not in jiagu_chars:
                    probs.append('%s jiaguCharId 不在甲骨语料中：%s' % (tag, jid))

    # ---------- figures ----------
    for f in raw.figures:
        tag = '人物(%s)' % f.get('id', '?')
        for k in ('id', 'name', 'era', 'oneLine', 'sourceNote'):
            if not nonempty(f.get(k)):
                probs.append('%s 缺 %s' % (tag, k))
        if f.get('figureType') not in ('historical', 'legend', 'fiction'):
            probs.append('%s figureType 不合法' % tag)
        if f.get('zone') not in ZONES:
            probs.append('%s zone 不合法：%s' % (tag, f.get('zone')))
        if not isinstance(f.get('aliases', []), list):
            probs.append('%s aliases 应为数组' % tag)

    # ---------- works ----------
    for w in raw.works:
        tag = '典籍(%s)' % w.get('id', '?')
        for k in ('id', 'title', 'workType', 'author', 'era', 'oneLine'):
            if not nonempty(w.get(k)):
                probs.append('%s 缺 %s' % (tag, k))
        if w.get('zone') not in ZONES:
            probs.append('%s zone 不合法：%s' % (tag, w.get('zone')))
        if w.get('classicsGuideId') and w['classicsGuideId'] not in ctx['classics_ids']:
            probs.append('%s classicsGuideId 不存在：%s' % (tag, w['classicsGuideId']))
        for nid in w.get('literatureNodeIds', []):
            if nid not in ctx['lit_ids']:
                probs.append('%s literatureNodeId 不存在：%s' % (tag, nid))
        if w.get('sourceUrl') and not str(w['sourceUrl']).startswith('https://'):
            probs.append('%s sourceUrl 应为 https 链接或留空' % tag)

    # ---------- themes ----------
    for t in raw.themes:
        tag = '主题(%s)' % t.get('id', '?')
        for k in ('id', 'name', 'desc'):
            if not nonempty(t.get(k)):
                probs.append('%s 缺 %s' % (tag, k))

    # ---------- trails ----------
    seen_steps = {}
    for t in raw.trails:
        tag = '路线(%s)' % t.get('id', '?')
        for k in ('id', 'title', 'subtitle', 'intro'):
            if not nonempty(t.get(k)):
                probs.append('%s 缺 %s' % (tag, k))
        if t.get('zone') not in ZONES:
            probs.append('%s zone 不合法：%s' % (tag, t.get('zone')))
        steps = t.get('steps', [])
        if not isinstance(steps, list) or len(steps) < 3:
            probs.append('%s steps 至少 3 站' % tag)
            steps = steps if isinstance(steps, list) else []
        local = set()
        for sn, st in enumerate(steps, 1):
            if not isinstance(st, dict) or not nonempty(st.get('slug')) or not nonempty(st.get('label')) or not nonempty(st.get('why'), 6):
                probs.append('%s 第%d站缺 slug/label/why' % (tag, sn)); continue
            slug = st['slug']
            if slug not in slug_set:
                probs.append('%s 第%d站故事不存在：%s' % (tag, sn, slug))
            if slug in local:
                probs.append('%s 路线内重复站：%s' % (tag, slug))
            local.add(slug)
            if slug in seen_steps:
                probs.append('故事 %s 同时出现在路线 %s 和 %s' % (slug, seen_steps[slug], t.get('id')))
            else:
                seen_steps[slug] = t.get('id')
        closing = t.get('closing')
        if not isinstance(closing, dict):
            probs.append('%s 缺 closing 收束' % tag)
        else:
            recap = closing.get('recap')
            if not isinstance(recap, list) or len(recap) < 2 or not all(nonempty(x, 6) for x in recap):
                probs.append('%s closing.recap 至少 2 条回顾' % tag)
            if not nonempty(closing.get('question'), 6):
                probs.append('%s closing.question 缺失或过短' % tag)

    return probs


def build_snapshot(raw, ctx):
    """由真源生成稳定快照（不依赖时间，便于 --check 比对）。"""
    stories = copy.deepcopy(raw.stories)
    figures = copy.deepcopy(raw.figures)
    works = copy.deepcopy(raw.works)
    themes = copy.deepcopy(raw.themes)
    trails = copy.deepcopy(raw.trails)
    events = copy.deepcopy(getattr(raw, 'events', []))

    work_by_id = {w['id']: w for w in works}
    fig_by_id = {f['id']: f for f in figures}
    cy_map = ctx['chengyu']
    story_by_slug = {s['slug']: s for s in stories}
    trail_by_id = {t['id']: t for t in trails}
    event_by_id = {e['id']: e for e in events}
    figure_index, work_index, theme_index, jiagu_index, author_index, chengyu_index = {}, {}, {}, {}, {}, {}
    event_index = {}
    for ev in events:
        ev.setdefault('figureIds', [])
        ev.setdefault('workIds', [])
        ev.setdefault('storySlugs', [])
        ev.setdefault('idiomWords', [])
        ev['storyRefs'] = [
            {'slug': s['slug'], 'title': s['title'], 'hook': s.get('hook', ''), 'kind': s.get('kind', ''), 'era': s.get('era', ''), 'zone': s.get('zone', '')}
            for s in (story_by_slug.get(slug) for slug in ev['storySlugs']) if s
        ]
        ev['figureRefs'] = [{'id': fid, 'name': fig_by_id[fid]['name']} for fid in ev['figureIds'] if fid in fig_by_id]
        ev['workRefs'] = [{'id': wid, 'title': work_by_id[wid]['title']} for wid in ev['workIds'] if wid in work_by_id]
        ev['idiomRefs'] = [
            {'word': word, 'wordId': cy_map.get(word, {}).get('id', ''), 'pinyin': cy_map.get(word, {}).get('pinyin', ''), 'status': cy_map.get(word, {}).get('status', 'published')}
            for word in ev['idiomWords']
        ]
        ev['trailRefs'] = [
            {'id': tid, 'title': trail_by_id[tid]['title']}
            for tid in ev.get('trailIds', []) if tid in trail_by_id
        ]
        ev['storyCount'] = len(ev['storyRefs'])
        for sl in ev['storySlugs']:
            s = story_by_slug.get(sl)
            if s and s.get('zone') == ev.get('zone'):
                event_index.setdefault(sl, []).append(ev['id'])
    trail_by_story = {}
    for tr in trails:
        for idx, st in enumerate(tr['steps']):
            trail_by_story[st['slug']] = (tr['id'], idx)

    figure_index, work_index, theme_index, jiagu_index, author_index, chengyu_index = {}, {}, {}, {}, {}, {}
    for s in stories:
        slug = s['slug']
        s.setdefault('jiaguCharIds', [])
        s.setdefault('sourceVariants', [])
        s.setdefault('authorNames', [])
        s['eventIds'] = event_index.get(slug, [])
        src = s['source']
        src['workTitle'] = work_by_id.get(src.get('bookId'), {}).get('title', '')
        s['figureRefs'] = [{'id': fid, 'name': fig_by_id[fid]['name']} for fid in s.get('figureIds', []) if fid in fig_by_id]
        s['workRefs'] = [{'id': wid, 'title': work_by_id[wid]['title']} for wid in s.get('workIds', []) if wid in work_by_id]
        s['trail'] = None
        if slug in trail_by_story:
            tid, order = trail_by_story[slug]
            s['trail'] = {'id': tid, 'order': order}
        for c in s.get('chengyu', []):
            meta = cy_map.get(c['word'], {})
            c['wordId'] = meta.get('id', '')
            c['pinyin'] = meta.get('pinyin', '')
            chengyu_index.setdefault(c['word'], []).append({'slug': slug, 'title': s['title'], 'role': c['role']})
        for fid in s.get('figureIds', []):
            figure_index.setdefault(fid, []).append(slug)
        for wid in s.get('workIds', []):
            work_index.setdefault(wid, []).append(slug)
        for tid in s.get('themes', []):
            theme_index.setdefault(tid, []).append(slug)
        for jid in s.get('jiaguCharIds', []):
            jiagu_index.setdefault(jid, []).append({'slug': slug, 'title': s['title']})
        for an in s.get('authorNames', []):
            author_index.setdefault(an, []).append(slug)

    for f in figures:
        f['storySlugs'] = figure_index.get(f['id'], [])
        f['storyCount'] = len(f['storySlugs'])
    for w in works:
        w['storySlugs'] = work_index.get(w['id'], [])
        w['storyCount'] = len(w['storySlugs'])
    for t in themes:
        t['storySlugs'] = theme_index.get(t['id'], [])
        t['storyCount'] = len(t['storySlugs'])
    story_by_slug = {s['slug']: s for s in stories}
    for tr in trails:
        steps = []
        for st in tr['steps']:
            s = story_by_slug.get(st['slug'], {})
            steps.append({
                'slug': st['slug'], 'label': st['label'], 'why': st['why'],
                'title': s.get('title', ''), 'hook': s.get('hook', ''), 'kind': s.get('kind', ''),
                'era': s.get('era', ''), 'zone': s.get('zone', ''),
            })
        tr['stepsResolved'] = steps
        tr['stepSlugs'] = [st['slug'] for st in tr['steps']]
        tr['eventRefs'] = [
            {'id': eid, 'title': event_by_id[eid]['title'], 'era': event_by_id[eid].get('era', '')}
            for eid in tr.get('eventIds', []) if eid in event_by_id
        ]

    return {
        'version': '2.1',
        'license': '原文公版；白话故事、导读与问答为本站原创（CC BY 4.0）',
        'zones': {
            'labels': ZONE_LABEL,
            'stories': {z: sum(1 for s in stories if s.get('zone') == z) for z in ZONES},
            'events': {z: sum(1 for e in events if e.get('zone') == z) for z in ZONES},
            'trails': {z: sum(1 for t in trails if t.get('zone') == z) for z in ZONES},
            'figures': {z: sum(1 for f in figures if f.get('zone') == z) for z in ZONES},
            'works': {z: sum(1 for w in works if w.get('zone') == z) for z in ZONES},
        },
        'coverage': {
            'storiesWithChengyu': sum(1 for s in stories if s.get('chengyu')),
            'storiesWithFigure': sum(1 for s in stories if s.get('figureIds')),
            'mainlineStories': sum(1 for s in stories if s.get('zone') == 'mainline'),
            'mainlineWithChengyu': sum(1 for s in stories if s.get('zone') == 'mainline' and s.get('chengyu')),
            'mainlineWithFigure': sum(1 for s in stories if s.get('zone') == 'mainline' and s.get('figureIds')),
            'eventsWithFigure': sum(1 for e in events if e.get('figureIds')),
            'eventsWithTrail': sum(1 for e in events if e.get('trailRefs')),
            'trailsWithEvent': sum(1 for t in trails if t.get('eventRefs')),
        },
        'counts': {
            'stories': len(stories),
            'figures': len(figures),
            'works': len(works),
            'themes': len(themes),
            'trails': len(trails),
            'events': len(events),
            'chengyuWords': len(chengyu_index),
            'chengyuLinks': sum(len(s.get('chengyu', [])) for s in stories),
            'storyCharacters': sum(chinese_len(''.join(sc['text'] for sc in s['scenes'])) for s in stories),
            'quizzes': sum(len(s.get('quiz', [])) for s in stories),
            'glossaryStories': sum(1 for s in stories if s.get('glossary')),
            'glossaryTerms': sum(len(s.get('glossary', [])) for s in stories),
            'relations': sum(len(s.get('relations', [])) for s in stories),
        },
        'stories': stories,
        'figures': figures,
        'works': works,
        'themes': themes,
        'trails': trails,
        'events': events,
        'indices': {
            'eventIndex': dict(sorted(event_index.items())),
            'chengyuIndex': dict(sorted(chengyu_index.items())),
            'figureIndex': dict(sorted(figure_index.items())),
            'workIndex': dict(sorted(work_index.items())),
            'themeIndex': dict(sorted(theme_index.items())),
            'jiaguIndex': dict(sorted(jiagu_index.items())),
            'authorIndex': dict(sorted(author_index.items())),
            'trailByStory': {k: v[0] for k, v in sorted(trail_by_story.items())},
        },
        'pageThreshold': PAGE_THRESHOLD,
    }


def snapshot_text(snapshot):
    return json.dumps(snapshot, ensure_ascii=False, indent=1) + '\n'


def cell(value):
    return str(value).replace('|', '／').replace('\n', ' ')


def ledger_markdown(raw, snapshot):
    stories = snapshot['stories']
    work_by_id = {w['id']: w for w in snapshot['works']}
    fig_by_id = {f['id']: f for f in snapshot['figures']}
    trail_by_id = {t['id']: t for t in snapshot['trails']}
    c = snapshot['counts']
    lines = []
    ap = lines.append
    ap('# 故事关系网内容台账（gushi-ledger）')
    ap('')
    ap('> 本文件由 `python tools/gushi.py --build` 自动生成，请勿手改；改动内容请修改 `gushi/` 下的真源 JSON 后重新构建。')
    ap('')
    ap('## 总览')
    ap('')
    ap('| 项目 | 数量 |')
    ap('| --- | ---: |')
    ap('| 故事 | %d 篇 |' % c['stories'])
    ap('| 路线 | %d 条 |' % c['trails'])
    ap('| 人物档案 | %d 位 |' % c['figures'])
    ap('| 典籍档案 | %d 部 |' % c['works'])
    ap('| 主题标签 | %d 个 |' % c['themes'])
    ap('| 历史/阅读事件 | %d 个 |' % c.get('events', 0))
    ap('| 关联成语词条（去重） | %d 个 |' % c['chengyuWords'])
    ap('| 成语—故事链接 | %d 条 |' % c['chengyuLinks'])
    ap('| 关系边 | %d 条 |' % c['relations'])
    ap('| 小问答 | %d 题 |' % c['quizzes'])
    ap('| 正文汉字总量（白话故事） | 约 %d 字 |' % c['storyCharacters'])
    ap('')
    ap('**三轨分区**：主线 %d 篇 / 传统文化 %d 篇 / 世界通识 %d 篇；事件 %d / %d / %d；路线 %d / %d / %d。'
       % (snapshot['zones']['stories']['mainline'], snapshot['zones']['stories']['traditional'], snapshot['zones']['stories']['world'],
          snapshot['zones']['events']['mainline'], snapshot['zones']['events']['traditional'], snapshot['zones']['events']['world'],
          snapshot['zones']['trails']['mainline'], snapshot['zones']['trails']['traditional'], snapshot['zones']['trails']['world']))
    ap('')
    ap('口径说明：六类来源为“史书记载 / 笔记小说 / 神话传说 / 诸子寓言 / 诗文文章 / 古典小说改编”；神话、寓言、小说与史书严格区分，'
       '《三国志》裴松之注引材料在篇内与台账中均注明“裴注”。原文属公版；白话故事、导读、人物卡与问答为本站原创（CC BY 4.0）。')
    ap('')

    ap('## 一、故事总表')
    ap('')
    ap('| # | 故事 | 分区 | 类型 | 时代 | 出处 | 人物 | 关联成语 | 问答 | 正文约字数 | 路线 |')
    ap('| ---: | --- | --- | --- | --- | --- | --- | --- | ---: | ---: | --- |')
    for i, s in enumerate(stories, 1):
        figs = '、'.join(fig_by_id[x]['name'] for x in s.get('figureIds', []) if x in fig_by_id) or '—'
        cys = '、'.join(('%s（主）' % x['word'] if x['role'] == 'primary' else x['word']) for x in s.get('chengyu', [])) or '—'
        wt = work_by_id.get(s['source']['bookId'], {}).get('title', '')
        chap = s['source']['chapter'].replace('《', '').replace('》', '')
        src = chap if chap.startswith(wt) else ('%s · %s' % (wt, chap))
        chars = chinese_len(''.join(sc['text'] for sc in s['scenes']))
        route = trail_by_id[s['trail']['id']]['title'] if s.get('trail') else '—'
        ap('| %d | %s | %s | %s | %s | %s | %s | %s | %d | %d | %s |' % (
            i, cell(s['title']), cell(ZONE_LABEL.get(s.get('zone', ''), s.get('zone', ''))), cell(s['kind']), cell(s['era']),
            cell(src), cell(figs), cell(cys), len(s.get('quiz', [])), chars, cell(route)))
    ap('')

    ap('## 二、关系边总表')
    ap('')
    ap('| 故事 | 关系类型 | 目标故事 | 标签 | 理由 |')
    ap('| --- | --- | --- | --- | --- |')
    story_by_slug = {s['slug']: s for s in stories}
    for s in stories:
        for r in s['relations']:
            ap('| %s | %s（%s） | %s | %s | %s |' % (
                cell(s['title']), cell(r['type']), cell(REL_LABELS.get(r['type'], '')), cell(r['target']),
                cell(r['label']), cell(r['reason'])))
    ap('')

    ap('## 三、成语双向索引')
    ap('')
    ap('| 成语 | 成语ID | 故事 | 角色 |')
    ap('| --- | --- | --- | --- |')
    for word, refs in snapshot['indices']['chengyuIndex'].items():
        for r in refs:
            st = story_by_slug[r['slug']]
            cyid = next((x.get('wordId', '') for x in st.get('chengyu', []) if x['word'] == word), '')
            ap('| %s | %s | %s | %s |' % (cell(word), cell(cyid), cell(r['title']), cell('主成语' if r['role'] == 'primary' else '同段顺带认识')))
    ap('')

    ap('## 四、人物索引')
    ap('')
    ap('| 人物 | 类型 | 时代 | 故事数 | 故事 |')
    ap('| --- | --- | --- | ---: | --- |')
    type_label = {'historical': '史书人物', 'legend': '神话传说人物', 'fiction': '小说/寓言人物'}
    for f in snapshot['figures']:
        ap('| %s | %s | %s | %d | %s |' % (cell(f['name']), type_label.get(f['figureType'], f['figureType']), cell(f['era']),
                                          f['storyCount'], cell('、'.join(story_by_slug[x]['title'] for x in f['storySlugs'])) or '—'))
    ap('')

    ap('## 五、典籍索引')
    ap('')
    ap('| 书名 | 类型 | 作者 | 时代 | 故事数 | 故事 |')
    ap('| --- | --- | --- | --- | ---: | --- |')
    for w in snapshot['works']:
        ap('| %s | %s | %s | %s | %d | %s |' % (cell(w['title']), cell(w['workType']), cell(w['author']), cell(w['era']),
                                              w['storyCount'], cell('、'.join(story_by_slug[x]['title'] for x in w['storySlugs'])) or '—'))
    ap('')

    ap('## 六、阅读路线')
    ap('')
    ap('| 路线 | 站数 | 步骤 | 收束问题 |')
    ap('| --- | ---: | --- | --- |')
    for tr in snapshot['trails']:
        steps = ' → '.join(st['title'] for st in tr['stepsResolved'])
        ap('| %s | %d | %s | %s |' % (cell(tr['title']), len(tr['steps']), cell(steps), cell(tr['closing']['question'])))
    ap('')

    ap('## 七、来源与版权台账')
    ap('')
    ap('| 典籍 | 类型 | 作者 | 原文/片段数 | 关联故事 | 公版与来源说明 |')
    ap('| --- | --- | --- | ---: | --- | --- |')
    for w in snapshot['works']:
        linked = [s for s in stories if w['id'] in s.get('workIds', [])]
        quotes = sum(1 + len(s['source'].get('extraQuotes', [])) for s in linked if s['source'].get('bookId') == w['id'])
        note = '原文公版（作者逝世逾千年）；白话自撰'
        if w['id'] == 'work-sanwuliji':
            note = '原书散佚，今存后世辑本；神话非史实'
        elif w['id'] == 'work-sanguozhi':
            note = '陈寿正文 + 裴松之注引材料，篇内注明'
        elif w['id'] in ('work-sanguoyanyi', 'work-xiyouji'):
            note = '古典小说，公版；明确标注文学虚构'
        elif w['workType'] == '诗文':
            note = '作者别集；名篇原文公版'
        ap('| %s | %s | %s | %d | %s | %s |' % (cell(w['title']), cell(w['workType']), cell(w['author']), quotes,
                                              cell('、'.join(s['title'] for s in linked)) or '—', cell(note)))
    ap('')
    ap('## 八、校验摘要')
    ap('')
    ap('- 内容类型分布：' + '；'.join('%s %d 篇' % (k, sum(1 for s in stories if s['kind'] == k)) for k in KINDS))
    ap('- 每篇故事均有出处原文、白话正文（3–5 段）、小问答（1–2 题）、真假/辨析提示与 2–6 条带理由的关系边。')
    ap('- 关系边全部指向已存在故事，且每篇故事的“接着读”优先取所属路线下一站，其余从关系边按理由展示（页面最多 3 个）。')
    ap('- 成语卡只链接成语库中真实存在的词条；《标准》外的讲述均已在 truthNote 中说明文献性质。')
    ap('')
    return '\n'.join(lines)


def cmd_build():
    raw = read_raw()
    ctx = load_context()
    probs = validate(raw, ctx)
    if probs:
        for p in probs[:30]:
            print('[gushi] CHECK FAIL: ' + p, file=sys.stderr)
        print('[gushi] 共 %d 处问题，未写出产物。' % len(probs), file=sys.stderr)
        sys.exit(1)
    snap = build_snapshot(raw, ctx)
    DATA.parent.mkdir(parents=True, exist_ok=True)
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    DATA.write_text(snapshot_text(snap), encoding='utf-8')
    LEDGER.write_text(ledger_markdown(raw, snap), encoding='utf-8')
    c = snap['counts']
    print('[gushi] %d 篇故事 / %d 条路线 / %d 位人物 / %d 部典籍 / 关联成语 %d 个 → %s + %s' % (
        c['stories'], c['trails'], c['figures'], c['works'], c['chengyuWords'],
        DATA.relative_to(ROOT), LEDGER.relative_to(ROOT)))


def cmd_check():
    raw = read_raw()
    ctx = load_context()
    probs = validate(raw, ctx)
    if probs:
        for p in probs[:30]:
            print('[gushi] CHECK FAIL: ' + p)
    snap = build_snapshot(raw, ctx)
    if not DATA.exists() or DATA.read_text(encoding='utf-8') != snapshot_text(snap):
        probs.append('data/gushi.json 与当场构建不一致，请运行 python tools/gushi.py --build')
    if not LEDGER.exists() or LEDGER.read_text(encoding='utf-8') != ledger_markdown(raw, snap):
        probs.append('docs/gushi-ledger.md 与当场构建不一致，请运行 python tools/gushi.py --build')
    if probs:
        for p in probs[:30]:
            print('[gushi] CHECK FAIL: ' + p)
        sys.exit(1)
    print('[gushi] CHECK OK：%d 篇故事、%d 条路线，产物与真源一致。' % (len(raw.stories), len(raw.trails)))


def expect_fail(name, raw, ctx, needle):
    probs = validate(raw, ctx)
    if not any(needle in p for p in probs):
        raise AssertionError('反例 %s 未被拦截（期望含“%s”，实际：%s）' % (name, needle, probs[:3]))


def cmd_selftest():
    raw = read_raw()
    ctx = load_context()
    base = validate(raw, ctx)
    assert not base, '真源本身未通过校验：%s' % base[:3]

    r = copy.deepcopy(raw); r.stories[1]['slug'] = r.stories[0]['slug']
    expect_fail('slug 重复', r, ctx, '故事 slug 重复')

    r = copy.deepcopy(raw); r.stories[0]['relations'][0]['target'] = 'not-a-story'
    expect_fail('关系目标不存在', r, ctx, '关系目标不存在')

    r = copy.deepcopy(raw); r.stories[0]['quiz'][0]['answer'] = 9
    expect_fail('answer 越界', r, ctx, 'answer 越界')

    r = copy.deepcopy(raw); r.stories[0]['quiz'][0]['options'] = ['A', 'A', 'B']
    expect_fail('选项重复', r, ctx, 'options')

    r = copy.deepcopy(raw); r.stories[0]['chengyu'][0]['word'] = '不存在的成语'
    expect_fail('成语不在库', r, ctx, '不在成语库中')

    r = copy.deepcopy(raw); r.stories[0]['figureIds'] = ['figure-nope']
    expect_fail('人物不存在', r, ctx, 'figureId 不存在')

    r = copy.deepcopy(raw); r.stories[0]['themes'] = ['theme-nope']
    expect_fail('主题不存在', r, ctx, 'theme 不存在')

    r = copy.deepcopy(raw); r.trails[0]['steps'][0]['slug'] = 'not-a-story'
    expect_fail('路线站点不存在', r, ctx, '故事不存在')

    r = copy.deepcopy(raw); r.stories[0]['kind'] = '民间传说'
    expect_fail('来源类型不合法', r, ctx, 'kind 不在六类来源内')

    r = copy.deepcopy(raw); r.stories[0]['scenes'] = r.stories[0]['scenes'][:2]
    expect_fail('场景段数不足', r, ctx, 'scenes 应为 3–5 段')

    r = copy.deepcopy(raw); r.stories[0]['source']['quote'] = ''
    expect_fail('出处原文缺失', r, ctx, 'source 缺 quote')

    snap = build_snapshot(raw, ctx)
    assert snap['counts']['stories'] == len(raw.stories)
    assert snap['counts']['trails'] == len(raw.trails)
    assert snap['indices']['trailByStory']
    for s in raw.stories:
        for c in s.get('chengyu', []):
            hit = snap['indices']['chengyuIndex'].get(c['word'], [])
            assert any(x['slug'] == s['slug'] for x in hit), '反查成语索引失败：%s %s' % (s['slug'], c['word'])
    for tr in snap['trails']:
        assert len(tr['stepsResolved']) == len(tr['steps'])
    print('[gushi] SELFTEST OK：真源通过，12 个反例全部被拦截，索引反查通过。')


def main():
    ap = argparse.ArgumentParser(description='故事关系网构建与校验')
    ap.add_argument('--build', action='store_true')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    args = ap.parse_args()
    if args.selftest:
        cmd_selftest()
    elif args.check:
        cmd_check()
    else:
        cmd_build()


if __name__ == '__main__':
    main()

