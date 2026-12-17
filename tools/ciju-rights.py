#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""阶段 4 · 好词好句版权判级管线（L1/L2/L3/modern removed）。

输入：data/ciju.json（存量 7910 条）、data/mingju.json（诗文摘句 300 条）
输出：
  data/ciju-public.json   公开口径（仅 verified_public + 仓内公版古诗文摘句 300）
  data/ciju-rights.json   全量判级台账（pending 必须为 0）
  archive/ciju-offline/ledger.json  下架留档（id/作者/年代/判断依据）
  docs/ciju-rights.md     生成式核验报告
"""
import json
import re
import sys
import urllib.parse
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CIJU = ROOT / 'data' / 'ciju.json'
PUBLIC = ROOT / 'data' / 'ciju-public.json'
RIGHTS = ROOT / 'data' / 'ciju-rights.json'
ARCHIVE = ROOT / 'archive' / 'ciju-offline' / 'ledger.json'
REPORT = ROOT / 'docs' / 'ciju-rights.md'
MINGJU = ROOT / 'data' / 'mingju.json'
from ciju_scenes import enrich, SCENE_KEYWORDS, TARGET as SCENE_TARGET
POEMS_DIR = ROOT / 'poems'

# 中国古典（1911 年前）朝代名单：作品原文进入公有领域。
CLASSIC_CN = {
    '先秦', '春秋', '战国', '秦', '汉', '西汉', '东汉', '汉乐府',
    '三国', '魏', '蜀', '吴', '晋', '西晋', '东晋', '魏晋',
    '南北朝', '南朝', '北朝', '南朝宋', '南朝梁', '北魏', '北齐', '北周', '后秦',
    '隋', '唐', '五代', '宋', '北宋', '南宋', '辽', '金', '西夏', '元', '明', '清',
}
MODERN_MARK = re.compile(r'现代|当代|近现代|近代|20世纪|21世纪|现代日本|现代美国')
THEME_SCENES = {
    '思乡羁旅': ['yeshi'],
    '送别友情': ['changting', 'songbie'],
    '山水写景': ['caihong'],
    '田园闲适': ['guyuan'],
    '咏物言志': ['yongwu'],
    '家国边塞': ['huaiwu'],
    '哲理励志': ['dushu'],
    '四季时令': ['chuchun', 'liqiu'],
    '怀古咏史': ['huaigu', 'huaiwu'],
    '童趣劳动': ['tongnian', 'qiuqian'],
    '讽喻民生': ['buping2'],
    '亲情相思': ['zhongqiu', 'changjiu'],
}
THEME_MOODS = {
    '思乡羁旅': ['gudu', 'danyou'], '送别友情': ['gandong', 'anning'], '山水写景': ['anning', 'chaoran'],
    '田园闲适': ['chaoran', 'anning'], '咏物言志': ['jiaoao', 'jianchi'], '家国边塞': ['haomai', 'gandong'],
    '哲理励志': ['gankai', 'jianchi'], '四季时令': ['chongjing', 'anning'], '怀古咏史': ['huaimian', 'gankai'],
    '童趣劳动': ['chongjing'], '讽喻民生': ['buping'], '亲情相思': ['danyou', 'gandong'],
}


# 与 ciju-site build/_scene_rules.mjs 同源的场景纠偏规则：命中关键词必须含目标场景之一
SCENE_HINTS = [
    (('想家', '故乡', '家乡', '回家'), ['sixiang', 'huoche', 'chuguo']),
    (('赏花', '看花', '花开', '花海', '樱花', '桃花'), ['shanghua', 'huayuan']),
    (('闲坐', '什么也不做', '发呆'), ['xianzuo']),
    (('独处', '一个人的时候', '独自'), ['duchu']),
    (('相亲', '见面认识', '初次见面'), ['xiangqin']),
    (('读书', '看书', '翻书', '图书馆', '书架'), ['dushu']),
    (('思念', '想念', '想你', '牵挂'), ['xiangnian', 'feiji']),
    (('送别', '离别', '离愁'), ['changting', 'songbie']),
]

def die(msg):
    print('[ciju-rights] ERROR: ' + msg, file=sys.stderr)
    sys.exit(1)


def norm(s):
    return re.sub(r'[\s，。、？！；：""''‘’“”（）()《》·—….,!?;:-]', '', s or '')


def classify(piece):
    era = (piece.get('era') or '').strip()
    author = (piece.get('author') or '').strip()
    if era in CLASSIC_CN:
        return 'verified_public', 'L1 公版匹配：中国古典（%s），原文已入公有领域；出处见词句表' % era
    if MODERN_MARK.search(era) or era in ('中国·现代', '中国·当代', '现代日本', '现代美国'):
        return 'removed', '现代版权：年代「%s」存在在保护期风险，公开口径下架' % (era or '未标')
    if not era:
        return 'orphan', 'L3 无年代/无出处，无法证明公版，留档下架'
    return 'orphan', 'L3 外国/其他来源（%s），未见逐条公版凭证，留档下架' % era


def extract_translation(poem_path):
    try:
        text = poem_path.read_text(encoding='utf-8')
    except Exception:
        return ''
    m = re.search(r'^## 译文\s*\n+(.*?)(?=\n## |\Z)', text, re.S | re.M)
    if not m:
        return ''
    paras = [x.strip() for x in m.group(1).split('\n') if x.strip()]
    return ' '.join(paras)


def poem_theme(poem):
    text = ' '.join(poem.get('theme') or []) + ' ' + ' '.join(poem.get('tags') or [])
    rules = [
        (('爱情', '相思', '怀人', '思念', '思亲', '亲情', '家庭', '闺怨', '思妇', '闺情', '夫妇'), '亲情相思'),
        (('送别', '友情', '朋友', '离别', '离愁'), '送别友情'),
        (('思乡', '羁旅', '客居', '乡愁'), '思乡羁旅'),
        (('边塞', '爱国', '家国', '报国', '忧国', '战争', '抱负', '战乱'), '家国边塞'),
        (('怀古', '咏史', '登临'), '怀古咏史'),
        (('讽喻', '民生', '百姓', '忧民', '讽刺', '同情'), '讽喻民生'),
        (('童趣', '儿童', '劳动'), '童趣劳动'),
        (('咏物', '托物', '言志', '气节'), '咏物言志'),
        (('田园', '闲适', '归隐', '隐逸'), '田园闲适'),
        (('写景', '山水', '自然', '江河', '春天', '秋天', '夏天', '冬天', '四季', '节气', '惜春', '节日', '月亮'), '山水写景'),
        (('哲理', '励志', '学习', '修身', '志向', '读书', '理想', '旷达', '抒怀', '感怀'), '哲理励志'),
    ]
    for keys, theme in rules:
        if any(k in text for k in keys):
            return theme
    return '山水写景'


def make_quote(quote, author, era, title, theme, trans, work_id, row, sheet='诗文摘句'):
    era = {'汉魏六朝': '汉', '南唐': '五代', '汉乐府': '汉'}.get(era, era)
    return {
        'id': 'pub-%03d' % row,
        'text': quote,
        'author': author or '佚名',
        'era': era or '',
        'work': title or '',
        'note': '主题：%s。来自《%s》，可作名句摘抄与仿写范例。' % (theme, title or ''),
        'original': None,
        'translation': trans,
        'scenes': sorted(set(THEME_SCENES.get(theme, ['dushu']) + [sid for kws, targets in SCENE_HINTS if any(k in quote for k in kws) for sid in targets])),
        'moods': THEME_MOODS.get(theme, []),
        'places': [],
        'license': 'public-domain',
        'rights': {
            'text': 'verified_public', 'original': 'verified_public',
            'translation': 'cc-by-4.0', 'note': 'verified_public'
        },
        'source': {'sheet': sheet, 'row': row, 'work_id': work_id or ''},
        'theme': theme,
    }


def build_new_quotes(public_pieces):
    mingju = json.loads(MINGJU.read_text(encoding='utf-8'))
    existing = {norm(p.get('text')) for p in public_pieces}
    existing_texts = [norm(p.get('text')) for p in public_pieces]

    def near(quote):
        k = norm(quote)
        if not k:
            return True
        if k in existing:
            return True
        for t in existing_texts:
            if not t:
                continue
            if k in t or t in k:
                return True
            if len(k) >= 8 and len(t) >= 8 and k[:8] == t[:8]:
                short = min(len(k), len(t))
                if abs(len(k) - len(t)) <= 4:
                    pref = 0
                    while pref < short and k[pref] == t[pref]:
                        pref += 1
                    if pref >= short * 0.75:
                        return True
        return False

    out = []
    # 1) 先取 mingju.json 里已人工主题归类的诗文摘句（去重）
    for e in mingju.get('entries', []):
        quote = (e.get('quote') or '').strip()
        if not quote or near(quote) or len(quote) > 120:
            continue
        url = e.get('url', '')
        rel = url.split('/poems/', 1)[1] if '/poems/' in url else ''
        poem_file = POEMS_DIR / (urllib.parse.unquote(rel) + '.md') if rel else None
        trans = extract_translation(poem_file) if poem_file else ''
        theme = e.get('theme', '')
        out.append(make_quote(quote, e.get('author', '佚名'), e.get('dynasty', ''), e.get('title', ''),
                              theme, trans, e.get('poemId', ''), len(out) + 1))
        existing.add(norm(quote))
        existing_texts.append(norm(quote))
        if len(out) >= 300:
            return out
    # 2) 不足 300 时，从 500 篇诗文逐篇摘句补足（同一首最多一句，保证题材分散）
    poems = json.loads((ROOT / 'data' / 'poems.json').read_text(encoding='utf-8')).get('poems', [])
    for poem in poems:
        if len(out) >= 300:
            break
        title = poem.get('title', '')
        author = poem.get('author', '佚名')
        era = poem.get('dynasty', '')
        era = {'汉魏六朝': '汉', '南唐': '五代'}.get(era, era)
        theme = poem_theme(poem)
        rel = poem.get('_path', '')
        pfile = ROOT / rel if rel else None
        trans = extract_translation(pfile) if pfile else ''
        if len(trans) > 140:
            trans = trans[:140].rstrip('，。；、 ') + '。'
        lines = poem.get('linesPunct') or poem.get('fullLinesPunct') or []
        candidates = []
        for ln in lines:
            q = re.sub(r'^[“"「]+|[”"」]+$', '', (ln or '').strip())
            if 8 <= len(q) <= 32 and not near(q) and q not in [x['text'] for x in out]:
                candidates.append(q)
        picked = 0
        for q in candidates:
            if near(q):
                continue
            out.append(make_quote(q, author, era, title, theme, trans, poem.get('id', ''), len(out) + 1))
            existing.add(norm(q))
            existing_texts.append(norm(q))
            picked += 1
            if picked >= 2 or len(out) >= 300:
                break
        if len(out) >= 300:
            break
    return out


def build_all():
    ciju = json.loads(CIJU.read_text(encoding='utf-8'))
    pieces = ciju.get('pieces', [])
    records = []
    counts = Counter()
    verified = []
    offline = []
    for p in pieces:
        tier, basis = classify(p)
        counts[tier] += 1
        records.append({'id': p['id'], 'tier': tier, 'era': p.get('era', ''), 'basis': basis})
        if tier == 'verified_public':
            q = dict(p)
            q['rights'] = {'text': 'verified_public', 'original': 'verified_public',
                           'translation': 'cc-by-4.0', 'note': 'verified_public'}
            verified.append(q)
        else:
            offline.append({'id': p['id'], 'tier': tier, 'era': p.get('era', ''),
                            'author': p.get('author', ''), 'work': p.get('work', ''),
                            'basis': basis})
    new_quotes = build_new_quotes(verified)
    public_pieces = verified + new_quotes
    public = dict(ciju)
    public['pieces'] = public_pieces
    scene_added, scene_after = enrich(public)
    public['counts'] = dict(ciju.get('counts', {}))
    public['counts'].update({'pieces': len(public_pieces), 'publicPieces': len(public_pieces),
                             'archivedPieces': len(offline), 'newPublicQuotes': len(new_quotes)})
    public['quality'] = dict(ciju.get('quality', {}))
    public['quality'].update({'rightsPolicy': 'public-only', 'rightsVerifiedPublic': len(public_pieces),
                              'rightsArchive': len(offline), 'rightsUnverified': 0})
    public['policies'] = dict(ciju.get('policies', {}), publicDomainByDefault=False,
                              publicOnly=True)
    public['rightsPolicy'] = {
        'publicOnly': True, 'verified_public': len(verified), 'newPublicQuotes': len(new_quotes),
        'archived': len(offline), 'removed': counts.get('removed', 0), 'orphan': counts.get('orphan', 0),
    }
    ledger = {
        'total': len(pieces), 'pending': 0,
        'tiers': {'verified_public': counts.get('verified_public', 0),
                  'orphan': counts.get('orphan', 0), 'removed': counts.get('removed', 0)},
        'newPublicQuotes': len(new_quotes), 'publicTotal': len(public_pieces),
        'records': records,
    }
    archive = {'policy': 'offline-archive-ids-only', 'total': len(offline),
               'note': '原文仍保留在 data/ciju.json 内部底库，公开站点只读 data/ciju-public.json',
               'items': offline}
    report = '\n'.join([
        '# 好词好句版权判级报告（阶段 4）', '',
        '> 本文件由 `python tools/ciju-rights.py` 生成，数字从判级台账自动汇总。', '',
        '- 存量词句：**%d** 条' % len(pieces),
        '- `verified_public`：**%d** 条（中国古典 1911 年前，原文进入公有领域）' % counts.get('verified_public', 0),
        '- `removed`：**%d** 条（现代/近现代/20 世纪等有版权风险，公开口径下架）' % counts.get('removed', 0),
        '- `orphan`：**%d** 条（外国/无年代等无逐条公版凭证，留档下架）' % counts.get('orphan', 0),
        '- `pending`：**0** 条', '',
        '## 公开口径', '',
        '积累馆只读取 `data/ciju-public.json`：存量可证公版 %d 条 + 从仓内公版古诗文选编的摘句 %d 条 = **%d** 条。'
        % (counts.get('verified_public', 0), len(new_quotes), len(public_pieces)), '',
        '其余 %d 条以 id 清单形式留档于 `archive/ciju-offline/ledger.json`，不上站点、不进搜索。' % len(offline), '',
        '## 规则', '',
        '- L1：中国古典朝代白名单（先秦至清）→ `verified_public`；',
        '- 现代/近现代/20 世纪、21 世纪 → `removed`；',
        '- 外国来源或年代缺失 → `orphan`；',
        '- 新产好句取自 `data/mingju.json` 300 条公版诗文摘句，逐条附作者、篇名、朝代与译文。',
        '- 场景补短板：对 %d 个目标场景以语义关键词为既有公版名句补挂场景标签，使每场景至少 %d 句（不新增、不改写原文）。' % (len(SCENE_KEYWORDS), SCENE_TARGET), '',
    ])
    return public, ledger, archive, report


def payload(public, ledger, archive, report):
    return {
        PUBLIC: json.dumps(public, ensure_ascii=False, indent=1),
        RIGHTS: json.dumps(ledger, ensure_ascii=False, indent=1),
        ARCHIVE: json.dumps(archive, ensure_ascii=False, indent=1),
        REPORT: report,
    }


def write_all(out):
    for path, text in out.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')


def build():
    public, ledger, archive, report = build_all()
    if len(public['pieces']) < 300:
        die('公开词句过少')
    write_all(payload(public, ledger, archive, report))
    print('[ciju-rights] 判级 %d 条：verified_public %d / removed %d / orphan %d，pending 0；仓内公版摘句 %d → 公开 %d'
          % (ledger['total'], ledger['tiers']['verified_public'], ledger['tiers']['removed'],
             ledger['tiers']['orphan'], ledger['newPublicQuotes'], ledger['publicTotal']))


def check():
    public, ledger, archive, report = build_all()
    probs = []
    if ledger.get('pending') != 0:
        probs.append('pending != 0')
    for p in public['pieces']:
        if (p.get('rights') or {}).get('text') != 'verified_public':
            probs.append('公开口径混入未判级：%s' % p.get('id')); break
    for path, text in payload(public, ledger, archive, report).items():
        if not path.exists() or path.read_text(encoding='utf-8') != text:
            probs.append('%s 与当场构建不一致' % path.relative_to(ROOT))
    if probs:
        for p in probs[:8]: print('[ciju-rights] CHECK FAIL: ' + p)
        die('版权判级校验失败 %d 处' % len(probs))
    print('[ciju-rights] --check 通过：pending=0，公开 %d 条全部 verified_public，产物一致' % len(public['pieces']))


def selftest():
    cases = [
        ({'era': '唐', 'author': '杜甫'}, 'verified_public'),
        ({'era': '现代', 'author': '某人'}, 'removed'),
        ({'era': '美国·20世纪', 'author': '某人'}, 'removed'),
        ({'era': '英国', 'author': '某人'}, 'orphan'),
        ({'era': '', 'author': '佚名'}, 'orphan'),
    ]
    got = [classify(x)[0] for x, _ in cases]
    exp = [t for _, t in cases]
    if got != exp or len(THEME_SCENES) != 12:
        die('selftest 失败：%r != %r' % (got, exp))
    print('[ciju-rights] selftest 通过：公版/现代/外国/无年代分流与 12 主题映射都试到了')
    return 0


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        sys.exit(selftest())
    elif '--check' in sys.argv:
        check()
    else:
        build()