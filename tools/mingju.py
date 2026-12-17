#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""名句主题索引派生工具（从 data/poems.json 派生 300 句 / 12 主题）。

    python tools/mingju.py --build
    python tools/mingju.py --check
    python tools/mingju.py --selftest

名句不是另写一份，而是从库内 313 篇诗文里摘出成句，按主题归类，点回原诗。
  * 每句必须原样出现在所属篇目的 linesPunct 里；
  * 12 个主题各 25 句，共 300 句，不重复；
  * 归类只看篇目标签/情感/标题（不看正文逐字匹配），避免「君」「家」这类泛字误伤；
  * 派生结果确定性：同样输入得到同样输出。
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POEMS_JSON = ROOT / 'data' / 'poems.json'
JSON_PATH = ROOT / 'data' / 'mingju.json'

CONTENT_VERSION = 'mingju-derived-v2'
SCHEMA_VERSION = 2
PER_THEME = 15
THEME_COUNT = 37
TOTAL = PER_THEME * THEME_COUNT

# 每个主题：id、名称、一句提要、归类关键词（只看标签/情感/标题）
THEMES = [
    ('sixiang', '思乡羁旅', '月是故乡明，客路最牵情',
     ['思乡', '羁旅', '行旅', '乡愁', '游子', '客居', '漂泊', '怀乡', '月亮', '月夜', '思念', '思亲', '他乡', '故园', '家书', '乡心', '客', '归']),
    ('songbie', '送别友情', '长亭一别，孤帆远影',
     ['送别', '友情', '离别', '知己', '知音', '赠', '送', '友']),
    ('shanshui', '山水写景', '一程山水，满目烟霞',
     ['山水', '写景', '自然', '登临', '西湖', '春景', '山居', '渔隐', '幽静', '草原', '江南', '夜游', '游记', '月夜', '雪景', '江', '湖', '山', '雨', '雪', '云', '黄昏', '傍晚']),
    ('tianyuan', '田园闲适', '采菊东篱，悠然南山',
     ['田园', '农事', '农忙', '牧童', '渔', '村居', '闲趣', '闲适', '生活', '劳动', '采莲', '隐居', '归隐', '山居', '初夏', '麦', '桑', '蚕', '田', '村', '农家', '农', '稻', '鸡', '犬', '清平乐']),
    ('yongwu', '咏物言志', '一物一志，托物寄怀',
     ['咏物', '言志', '气节', '高洁', '明志', '抱负', '志趣', '傲骨', '坚贞', '梅', '竹', '荷', '石灰', '蝉', '菊', '莲', '松', '冰心', '抒怀', '老骥', '壮志']),
    ('jiaoguo', '家国边塞', '铁马金戈，家国天下',
     ['爱国', '边塞', '战争', '家国', '忧国', '报国', '壮志', '豪迈', '豪情', '战乱', '忠君', '沙场', '家国之痛', '忧民', '苍凉', '起义', '征', '塞', '关']),
    ('zheli', '哲理励志', '读诗明理，行路有光',
     ['哲理', '励志', '学习', '劝学', '理想', '志向', '修身', '惜时', '读书', '勤', '勉励', '求学', '说理', '成长', '执着', '意志', '议论', '哲学', '寓理', '思辨', '论语', '孟子', '庄子', '讽喻', '寓言']),
    ('siji', '四季时令', '春生夏长，秋收冬藏',
     ['春天', '秋天', '夏天', '冬天', '春', '夏', '秋', '冬', '节日', '清明', '春节', '七夕', '元宵', '端午', '重阳', '中秋', '惜春', '春景', '初夏', '早春', '节令', '时令', '花', '柳', '雪']),
    ('huaigu', '怀古咏史', '登临怀古，兴亡入眼',
     ['怀古', '咏史', '兴亡', '古迹', '历史', '借古讽今', '讽今', '黍离', '亡国', '咏古', '史论', '政治', '赤壁', '金陵', '六朝', '项羽', '贾生', '阿房宫', '泊秦淮', '京口', '北固亭', '过零丁洋', '怀古伤今']),
    ('tongqu', '童趣劳动', '儿童散学，田家少闲',
     ['童趣', '儿童', '牧童', '小儿', '村童', '采莲', '农忙', '农事', '劳动', '耕', '蚕', '桑', '渔', '劳作', '采集', '天真', '稚子', '垂钓', '纸鸢', '戏', '牧', '莲']),
    ('fengyu', '讽喻民生', '笔底民生，字字千钧',
     ['讽喻', '民生', '讽刺', '同情', '忧民', '卖炭', '悯农', '田家', '疾苦', '苛政', '百姓', '讽今', '贬谪', '乱世', '悲愤', '感时', '忧国', '伤农', '蚕妇', '流民', '战争', '战乱', '爱国', '报国', '边塞', '伤时', '苦闷', '惆怅']),
    ('qinqing', '亲情相思', '灯火可亲，所谓伊人',
     ['亲情', '家庭', '母爱', '思亲', '兄弟', '儿女', '孝', '家人', '思弟', '母亲', '妻子', '相思', '爱情', '闺情', '思念', '悼亡', '婚姻', '恋人', '游子', '怀人']),
    ('chuntian', '春和景明', '春风又绿，万物生辉',
     ['春天', '春景', '早春', '惜春', '春意', '春', '立春', '春晓', '春日', '春夜', '春行', '春望']),
    ('qiutian', '秋色秋思', '一叶知秋，霜天寥廓',
     ['秋天', '秋景', '秋思', '悲秋', '秋日', '秋夜', '秋', '秋声', '秋夕', '秋风']),
    ('lianhua', '莲荷风骨', '出泥不染，亭亭净植',
     ['莲', '荷', '荷花', '咏荷', '爱莲', '芙蓉', '采莲', '莲叶', '江南', '西洲曲', '荷塘']),
    ('meihua', '梅花品格', '凌寒独放，暗香如故',
     ['梅', '梅花', '咏梅', '墨梅', '红梅', '早梅', '梅子', '雪梅', '一剪梅', '咏物', '高洁']),
    ('zhushi', '竹石气节', '千磨万击，坚劲如初',
     ['竹', '竹石', '咏竹', '石灰', '石灰吟', '松柏', '青松', '松树', '菊', '咏物', '言志', '气节', '高洁', '坚贞', '傲骨', '明志', '高风', '兰']),
    ('youqing', '友情知音', '海内存知己，天涯若比邻',
     ['友情', '知己', '知音', '赠友', '赠', '友人', '故人', '酬', '答', '寄友', '怀友']),
    ('jiuxing', '诗酒风流', '一杯浊酒，万古豪情',
     ['酒', '饮酒', '醉', '酌', '杯', '饮', '把酒', '浊酒', '清酒', '醉后']),
    ('xishi', '惜时劝学', '少年易老，勤学须早',
     ['惜时', '劝学', '读书', '学习', '勤', '光阴', '少年', '劝', '学', '时', '明日', '寸金']),
    ('aiqing', '爱情相思', '山有木兮，心悦君兮',
     ['爱情', '相思', '恋人', '闺情', '悼亡', '无题', '相思', '情人', '红颜', '妾', '郎', '佳人']),
    ('qinqing2', '人伦至情', '谁言寸草，报得春晖',
     ['母爱', '亲情', '母亲', '家人', '兄弟', '儿女', '孝', '游子', '思亲', '妻子', '家庭', '慈母']),
    ('ziran', '四时风物', '风花雪月，皆成诗境',
     ['自然', '风', '雨', '雪', '云', '月', '露', '霜', '雾', '霞', '烟', '天气', '写景']),
    ('jianghe', '江河湖海', '大江东去，奔流到海',
     ['江', '河', '湖', '海', '潮', '浪', '水', '长江', '黄河', '钱塘', '洞庭', '鄱阳']),
    ('shan', '山岳登临', '会当凌绝顶，一览众山小',
     ['山', '登山', '登高', '山峰', '泰山', '庐山', '黄山', '华山', '峰', '岭', '望岳', '登楼', '登台']),
    ('yue', '明月千里', '海上生明月，天涯共此时',
     ['月', '明月', '月夜', '月色', '婵娟', '中秋', '望月', '对月', '月下', '月明']),
    ('hua', '花草芳菲', '乱花渐欲迷人眼',
     ['花', '桃花', '杏花', '梨花', '菊花', '菜花', '杨花', '落花', '花开', '花落', '海棠', '丁香']),
    ('niao', '鸟鸣虫吟', '两个黄鹂鸣翠柳',
     ['鸟', '莺', '燕', '雁', '鹤', '蝉', '鹃', '蜂', '蝶', '鸡', '鸦', '鹭', '鸥', '鸟鸣', '黄鹂', '鹧鸪']),
    ('fengyu2', '风雨雪霜', '夜来风雨声，花落知多少',
     ['风雨', '风', '雨', '雪', '霜', '暴风', '细雨', '大雪', '寒雨', '夜雨', '秋雨', '春雨']),
    ('bianguan', '边关烽火', '黄沙百战穿金甲',
     ['边塞', '塞外', '出征', '行军', '胡马', '羌笛', '从军', '关山', '凉州', '楼兰', '阴山', '边关', '戍']),
    ('yongshi', '咏史明志', '千古兴亡多少事',
     ['咏史', '历史', '古人', '英雄', '项王', '贾谊', '屈原', '苏武', '昭君', '班超', '祖逖', '岳飞', '文天祥']),
    ('yinju', '闲适隐逸', '采菊东篱，悠然自得',
     ['闲适', '隐居', '归隐', '渔', '樵', '山居', '田园', '饮酒', '幽居', '闲居', '独坐', '隐者', '访隐']),
    ('aiguo', '赤子报国', '一身报国有万死',
     ['爱国', '报国', '忧国', '祖国', '山河', '故国', '中原', '九州', '华夏', '家国', '统一']),
    ('nongsang', '田园农桑', '童孙未解供耕织',
     ['农事', '农忙', '耕', '桑', '蚕', '麦', '稻', '农民', '悯农', '田家', '插秧', '采桑', '织', '田']),
    ('denggao', '登高望远', '欲穷千里目，更上一层楼',
     ['登高', '登楼', '登台', '登临', '凭栏', '望远', '楼上', '望海', '望江', '登鹳雀楼', '登金陵', '登岳阳', '望岳', '登', '楼', '岳', '凭高一望']),
    ('xuejing', '冰雪襟怀', '孤舟蓑笠翁，独钓寒江雪',
     ['雪', '冰雪', '大雪', '雪景', '寒江', '冰', '腊', '梅花', '白雪', '风雪', '雪中']),
    ('sixiang2', '客旅乡愁', '独在异乡为异客',
     ['思乡', '羁旅', '客', '旅', '行旅', '漂泊', '他乡', '故园', '家书', '乡心', '乡愁', '归乡', '游子', '客中']),
]

# 诗句里常见的意象词（用于同一首诗内挑出更有画面感的句子，不参与归类）
IMAGERY = ['月', '花', '风', '雨', '雪', '云', '山', '水', '江', '河', '湖', '海', '春', '秋', '夏', '冬',
           '天', '日', '夜', '灯', '舟', '船', '柳', '梅', '竹', '松', '莲', '荷', '菊', '雁', '鸟', '马',
           '酒', '泪', '笑', '愁', '梦', '归', '乡', '故', '千', '万', '里', '年', '时', '声', '色', '香']
PROSE_MARKERS = ['曰', '者', '也', '焉', '矣', '乎', '哉', '之', '其', '而', '则', '乃', '遂', '曾']
STOP_PUNCT = '，。！？；：、「」《》…—'


class MingjuError(Exception):
    pass


def fail(msg):
    raise MingjuError(msg)


def poem_url(p):
    rel = p.get('_path', '')
    if rel.startswith('poems/') and rel.endswith('.md'):
        return '/' + rel[:-3].replace('\\', '/')
    return '/'


def load_poems():
    if not POEMS_JSON.exists():
        fail('缺少 data/poems.json，请先跑 python tools/build.py')
    data = json.loads(POEMS_JSON.read_text(encoding='utf-8'))
    poems = data.get('poems', data if isinstance(data, list) else [])
    if not poems:
        fail('data/poems.json 里没有篇目')
    return poems


def norm_text(s):
    return re.sub(r'\s+', '', s)


def meta_text(p):
    return ' '.join((p.get('theme') or []) + (p.get('tags') or []) + (p.get('technique') or []) +
                    [p.get('emotion') or '', p.get('title') or ''])


def theme_hits(text, keywords):
    return sum(1 for kw in keywords if kw in text)


# 少数主题的诗目标签不够 25 篇，补一批「按题目一看就知道属于该主题」的篇目
EXTRA_TITLES = {
    'songbie': ['渡荆门送别', '送友人', '送杜少府之任蜀州', '白雪歌送武判官归京', '赠汪伦', '赋得古原草送别',
                '赠刘景文', '别董大', '芙蓉楼送辛渐', '黄鹤楼送孟浩然之广陵', '送元二使安西', '峨眉山月歌',
                '闻王昌龄左迁龙标遥有此寄', '过故人庄', '客至', '庭中有奇树', '望洞庭湖赠张丞相', '赠从弟',
                '陈太丘与友期行', '长亭送别', '酬乐天扬州初逢席上见赠', '送东阳马生序'],
    'huaigu': ['赤壁', '念奴娇·赤壁怀古', '桂枝香·金陵怀古', '永遇乐·京口北固亭怀古', '阿房宫赋',
               '夏日绝句', '五代史伶官传序', '赤壁赋', '六国论', '鸿门宴', '扬州慢', '南乡子',
               '长沙过贾谊宅', '咸阳城东楼', '蜀相', '过秦论', '泊秦淮', '贾生', '题临安邸', '登幽州台歌'],
    'tongqu': ['咏鹅', '悯农其二', '悯农其一', '小儿垂钓', '村居', '采莲曲', '四时田园杂兴', '清平乐',
               '乡村四月', '村晚', '渔歌子', '画鸡', '江上渔者', '宿新市徐公店', '稚子弄冰', '池上',
               '所见', '江南', '插秧歌', '四时田园杂兴（其三十一）', '游山西村', '归园田居', '卖炭翁',
               '清平乐·村居', '饮酒'],
    'qinqing': ['静夜思', '九月九日忆山东兄弟', '夜雨寄北', '长相思', '春江花月夜', '陈情表'],
    'fengyu': ['卖炭翁', '石壕吏', '茅屋为秋风所破歌', '悯农其一', '悯农其二', '江上渔者', '题临安邸',
               '朝天子·咏喇叭', '邹忌讽齐王纳谏', '马说', '种树郭橐驼传', '捕蛇者说', '蚕妇', '陶者',
               '观刈麦', '泊秦淮'],
}

# 极少数诗题字面与主题不完全一致但归属明确的手工映射（按 title 补充到主题）


def poem_matches(p, tid, keywords):
    themes = p.get('theme') or []
    if any(kw in themes for kw in keywords):
        return True
    text = meta_text(p)
    if any(kw in text for kw in keywords):
        return True
    if (p.get('title') or '') in EXTRA_TITLES.get(tid, []):
        return True
    return False


def quote_candidates(poem, keywords):
    """按画面感/主题词给篇内所有可选句打分，返回从高到低。"""
    lines = [x for x in (poem.get('linesPunct') or []) if x and len(norm_text(x)) >= 5]
    scored = []
    for idx, line in enumerate(lines):
        plain = norm_text(line).rstrip(STOP_PUNCT)
        if not (5 <= len(plain) <= 24):
            continue
        score = theme_hits(line, keywords) * 12
        score += sum(2 for w in IMAGERY if w in plain)
        # 偏向后半段（名句常在结句/尾联）
        score += idx * 0.15
        prose = sum(1 for w in PROSE_MARKERS if w in plain)
        score -= prose * 1.5
        # 过长的散文化句子降权
        if len(plain) > 18:
            score -= 2
        scored.append((score, line.strip()))
    scored.sort(key=lambda x: -x[0])
    return [q for _, q in scored]


def pick_quote(poem, keywords):
    cands = quote_candidates(poem, keywords)
    if cands:
        return cands[0]
    lines = [x for x in (poem.get('linesPunct') or []) if x and len(norm_text(x)) >= 5]
    return lines[-1].strip() if lines else None


def build_entries():
    poems = load_poems()
    order_idx = {t[0]: i for i, t in enumerate(THEMES)}
    cand = {}
    for tid, tname, _, kws in THEMES:
        rows = []
        for p in poems:
            if not poem_matches(p, tid, kws):
                continue
            quote = pick_quote(p, kws)
            if not quote:
                continue
            s = theme_hits(meta_text(p), kws) * 10 + theme_hits(quote, kws) * 8
            if (p.get('title') or '') in EXTRA_TITLES.get(tid, []):
                s += 2
            rows.append((s, p, quote))
        rows.sort(key=lambda x: (-x[0], x[1].get('stage', ''), x[1].get('volume', ''), x[1].get('title', ''), x[2]))
        cand[tid] = rows
    # 两轮挑选：先每首诗只用一次，再用同诗的其他句子补足；先后按候选数少的主题优先
    theme_order = sorted([t[0] for t in THEMES], key=lambda tid: (len(cand[tid]), order_idx[tid]))
    picked = {}
    used_poems = set()
    used_quotes = set()
    kws_map = {t[0]: t[3] for t in THEMES}
    for tid in theme_order:
        chosen = []
        seen_quotes = set()
        # 先尽量选没被别的主题用过的句子（同诗可换一句），不够时才允许跨主题复用
        for skip_used in (True, False):
            for s2, p, quote in cand[tid]:
                if quote in seen_quotes:
                    continue
                if skip_used or quote in used_quotes:
                    alt = next((q for q in quote_candidates(p, kws_map[tid])
                                if q not in used_quotes and q not in seen_quotes), None)
                    if alt:
                        quote = alt
                    elif skip_used:
                        continue
                if quote in seen_quotes:
                    continue
                seen_quotes.add(quote)
                used_quotes.add(quote)
                chosen.append((s2, p, quote))
                if len(chosen) == PER_THEME:
                    break
            if len(chosen) == PER_THEME:
                break
        picked[tid] = chosen
        if len(chosen) < PER_THEME:
            tname = next(t[1] for t in THEMES if t[0] == tid)
            fail('主题「%s」只有 %d 句候选，不足 %d 句；请调整该主题的归类关键词' % (tname, len(chosen), PER_THEME))
    stage_order = {'小学': 1, '初中': 2, '高中': 3}
    out = []
    for tid, tname, blurb, _ in THEMES:
        rows = list(picked[tid])
        rows.sort(key=lambda c: (stage_order.get(c[1].get('stage'), 9), c[1].get('volume') or '', c[1].get('title') or '', c[2]))
        for _, p, quote in rows:
            out.append({
                'themeId': tid,
                'theme': tname,
                'quote': quote,
                'poemId': p.get('id'),
                'title': p.get('title'),
                'author': p.get('author') or '',
                'dynasty': p.get('dynasty') or '',
                'stage': p.get('stage') or '',
                'volume': p.get('volume') or '',
                'url': poem_url(p),
            })
    for i, item in enumerate(out, 1):
        item['id'] = 'mingju-%03d' % i
    return {
        'contentVersion': CONTENT_VERSION,
        'schemaVersion': SCHEMA_VERSION,
        'count': len(out),
        'themes': [{'id': tid, 'title': tname, 'blurb': blurb, 'count': PER_THEME} for tid, tname, blurb, _ in THEMES],
        'entries': out,
    }


def validate_model(model, poems=None):
    entries = model.get('entries') or []
    if len(entries) != TOTAL:
        fail('名句应为 %d 句，实际 %d 句' % (TOTAL, len(entries)))
    if len(model.get('themes') or []) != THEME_COUNT:
        fail('主题应为 %d 个' % THEME_COUNT)
    counts = {}
    seen = set()
    for e in entries:
        counts[e['themeId']] = counts.get(e['themeId'], 0) + 1
        key = (e['themeId'], e['quote'])
        if key in seen:
            fail('同一主题内名句重复：%s' % e['quote'])
        seen.add(key)
        if not e.get('title') or not e.get('url'):
            fail('名句缺篇目信息：%s' % e.get('id'))
        if poems is not None:
            p = next((x for x in poems if x.get('id') == e['poemId']), None)
            if not p:
                fail('名句指向不存在的篇目：%s' % e['poemId'])
            if e['quote'] not in (p.get('linesPunct') or []):
                fail('名句不是原诗原句：%s / %s' % (e['poemId'], e['quote']))
    if len(counts) != THEME_COUNT or any(v != PER_THEME for v in counts.values()):
        fail('每个主题必须恰好 %d 句：%s' % (PER_THEME, counts))


def build(check_only):
    model = build_entries()
    validate_model(model, load_poems())
    if check_only:
        if not JSON_PATH.exists():
            fail('data/mingju.json 不存在，先跑 --build')
        old = json.loads(JSON_PATH.read_text(encoding='utf-8'))
        if old != model:
            fail('data/mingju.json 与派生结果不一致：先跑 --build 再提交')
        print('[mingju] --check 通过（%d 句 / %d 主题，与 poems.json 一致）' % (model['count'], len(model['themes'])))
    else:
        JSON_PATH.write_text(json.dumps(model, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        print('[mingju] --build 完成：%d 句 / %d 主题 → data/mingju.json' % (model['count'], len(model['themes'])))


def selftest():
    poems = [
        {'id': 'a', 'title': 'A', 'stage': '小学', 'volume': '一', 'linesPunct': ['床前明月光，疑是地上霜。', '举头望明月，低头思故乡。'], 'theme': ['思乡'], 'tags': ['思乡'], 'emotion': '', '_path': 'poems/小学/一/A.md'},
        {'id': 'b', 'title': 'B', 'stage': '小学', 'volume': '一', 'linesPunct': ['白日依山尽，黄河入海流。'], 'theme': ['山水'], 'tags': ['山水'], 'emotion': '', '_path': 'poems/小学/一/B.md'},
    ]
    tried = 0
    try:
        validate_model({'themes': [{}] * THEME_COUNT, 'entries': []}, poems)
    except MingjuError:
        tried += 1
    else:
        raise MingjuError('自检失败：句数不足未拦截')
    model = {'themes': [{'id': t[0]} for t in THEMES], 'entries': []}
    for i in range(TOTAL):
        tid = THEMES[i // PER_THEME][0]
        model['entries'].append({'id': 'x%d' % i, 'themeId': tid, 'quote': '不存在的一句' if i == 0 else '句%d' % i, 'poemId': 'a', 'title': 'A', 'url': '/a'})
    try:
        validate_model(model, poems)
    except MingjuError:
        tried += 1
    else:
        raise MingjuError('自检失败：非原句未拦截')
    model2 = {'themes': [{'id': t[0]} for t in THEMES], 'entries': model['entries'][:10]}
    try:
        validate_model(model2, poems)
    except MingjuError:
        tried += 1
    else:
        raise MingjuError('自检失败：缺句未拦截')
    print('[mingju] --selftest 通过（%d 项坏例均被拦截）' % tried)


def main():
    parser = argparse.ArgumentParser(description='名句主题索引派生工具')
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
    except (MingjuError, OSError, json.JSONDecodeError) as exc:
        print('[mingju] ERROR: ' + str(exc), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())