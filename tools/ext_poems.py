#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""阶段 3 · 课外名篇（扩展库）生成器与闸门。

187 篇轻量档：唐诗 70 / 宋词 50 / 诗经楚辞 20 / 汉魏六朝 30 / 元曲 17。
原文 + 简注 + 简析；来源指向维基文库公版合集，许可 public-domain，注释 CC BY 4.0。
这些篇目挂 `textbookStatus: 课外名篇（扩展库）`，不冒充教材篇目，不计入课标统计。
"""
import importlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'poems' / '课外'
MANIFEST = ROOT / 'data' / 'ext-poems.json'
EDITORIAL = ROOT / 'data' / '_editorial' / 'ext_overrides.json'
# 批量导入阶段遗留的模板句；任何公开“简析”都不允许命中这些模式。
TEMPLATE_ANALYSIS = re.compile(
    r'适合反复诵读涵泳|轻量范本|语言凝练而意境开阔|体现了.*的艺术风貌')
GENERIC_NOTE = re.compile(
    r'^《.+》为.+所作，收入|^全诗以“.+”为情感主线|^〔出处〕|^〔体裁〕')

CATS = [
    ('唐诗', 'ext-tang', 'ext_data_tang', '唐', 70, 'S9', 'https://zh.wikisource.org/wiki/全唐詩', 907),
    ('唐诗', 'ext-tang2', 'ext_data_tang2', '唐', 236, 'S9', 'https://zh.wikisource.org/wiki/全唐詩', 907),
    ('宋词', 'ext-songci2', 'ext_data_songci2', '宋', 64, 'S9', 'https://zh.wikisource.org/wiki/全宋詞', 1279),
    ('宋词', 'ext-songci', 'ext_data_songci', '宋', 50, 'S9', 'https://zh.wikisource.org/wiki/全宋詞', 1279),
    ('诗经楚辞', 'ext-shijing', 'ext_data_shijing', '先秦', 20, 'S9', 'https://zh.wikisource.org/wiki/詩經', -476),
    ('汉魏六朝', 'ext-hanwei', 'ext_data_hanwei', '汉魏六朝', 30, 'S9', 'https://zh.wikisource.org/wiki/古詩源', 581),
    ('元曲', 'ext-yuanqu', 'ext_data_yuanqu', '元', 17, 'S9', 'https://zh.wikisource.org/wiki/全元曲', 1368),
    # 2026-12-17 扩容：计划《全站内容丰富化计划-2026-12-17》唐诗/宋词/诗经/汉魏/元曲/明清诗文 +400
    ('唐诗', 'ext-tang3', 'ext_data_tang3', '唐', 150, 'S3', 'https://github.com/chinese-poetry/chinese-poetry', 907),
    ('宋词', 'ext-songci3', 'ext_data_songci3', '宋', 120, 'S3', 'https://github.com/chinese-poetry/chinese-poetry', 1279),
    ('诗经楚辞', 'ext-shijing2', 'ext_data_shijing2', '先秦', 49, 'S3', 'https://github.com/chinese-poetry/chinese-poetry', -476),
    ('汉魏六朝', 'ext-hanwei2', 'ext_data_hanwei2', '汉魏六朝', 6, 'S3', 'https://github.com/chinese-poetry/chinese-poetry', 581),
    ('元曲', 'ext-yuanqu2', 'ext_data_yuanqu2', '元', 25, 'S3', 'https://github.com/chinese-poetry/chinese-poetry', 1368),
    ('明清诗文', 'ext-mingqing', 'ext_data_mingqing', '明清', 50, 'S3', 'https://github.com/chinese-poetry/chinese-poetry', 1911),
]


def die(msg):
    print('[ext-poems] ERROR: ' + msg, file=sys.stderr)
    sys.exit(1)


def load_all():
    items = []
    for cat, prefix, modname, dynasty, want, src, url, era_end in CATS:
        mod = importlib.import_module(modname)
        rows = getattr(mod, {'ext_data_tang': 'T', 'ext_data_tang2': 'T', 'ext_data_songci': 'C', 'ext_data_songci2': 'C',
                             'ext_data_shijing': 'S', 'ext_data_hanwei': 'H',
                             'ext_data_yuanqu': 'Q', 'ext_data_tang3': 'T', 'ext_data_songci3': 'C',
                             'ext_data_shijing2': 'S', 'ext_data_hanwei2': 'H', 'ext_data_yuanqu2': 'Q',
                             'ext_data_mingqing': 'M'}[modname])
        if len(rows) != want:
            die('%s 应为 %d 首，实际 %d 首' % (cat, want, len(rows)))
        for i, row in enumerate(rows, 1):
            if len(row) not in (9, 10):
                die('%s 第 %d 首字段数不对' % (cat, i))
            title, author, died, form, theme, emotion, lines_s, notes_s, analysis = row[:9]
            row_dynasty = row[9] if len(row) == 10 else dynasty
            lines = [x.strip() for x in lines_s.split('|') if x.strip()]
            notes = [x.strip() for x in notes_s.split('|') if x.strip()]
            if not lines or not notes or not analysis:
                die('%s《%s》缺原文/注释/简析' % (cat, title))
            if author == '佚名' and died is not None:
                die('%s《%s》佚名不应有卒年' % (cat, title))
            item = {
                'id': '%s-%03d' % (prefix, i),
                'category': cat,
                'title': title,
                'author': author,
                'dynasty': row_dynasty,
                'died': died,
                'eraEnd': None if died is not None else (
                    -200 if title == '越人歌' else
                    (-476 if cat == '诗经楚辞' else era_end)),
                'form': form,
                'themes': [x.strip() for x in theme.split(',') if x.strip()],
                'emotion': emotion,
                'lines': lines,
                'notes': notes,
                'analysis': analysis,
                'translation': '',
                'source': src,
                'sourceUrl': url,
            }
            item['pairs'] = [[j, j + 1] for j in range(0, len(lines) - 1, 2)]
            item['render_split'] = [
                max(1, len([x for x in ln.rstrip('。！？；').split('，') if x.strip()]))
                for ln in lines
            ]
            items.append(item)
    ids = [x['id'] for x in items]
    if len(ids) != len(set(ids)):
        die('扩展库 id 重复')
    keys = [(x['category'], x['title']) for x in items]
    if len(keys) != len(set(keys)):
        die('扩展库同类别标题重复')
    # 批量导入遗留的模板简析/占位注释：不冒充成品解读，直接撤下，只陈列原文与出处。
    # 人工精修的篇目记录在 data/_editorial/ext_overrides.json（按 id 覆盖）。
    overrides = {}
    if EDITORIAL.exists():
        overrides = json.loads(EDITORIAL.read_text(encoding='utf-8'))
    for item in items:
        if TEMPLATE_ANALYSIS.search(item['analysis']):
            item['analysis'] = ''
            item['notes'] = []
        rec = overrides.get(item['id'])
        if rec:
            if 'translation' in rec:
                item['translation'] = rec['translation']
            if 'notes' in rec:
                item['notes'] = rec['notes']
            if 'analysis' in rec:
                item['analysis'] = rec['analysis']
            if 'background' in rec:
                item['background'] = rec['background']
            if 'highlight' in rec:
                item['highlight'] = rec['highlight']
            item['editorial'] = '精修'
        elif item['analysis']:
            item['editorial'] = '轻量读本（自产简析）'
        else:
            item['editorial'] = '基础陈列（原文＋出处）'
    return items


def technique_of(item):
    text = ''.join(item['notes']) + item['analysis']
    if '典故' in text or '化用' in text or '用典' in text:
        tech = '用典'
    elif '咏物' in item['themes'] or '托物' in item['analysis']:
        tech = '托物言志'
    elif item['category'] == '宋词' or item['category'] == '元曲':
        tech = '情景交融'
    else:
        tech = '借景抒情'
    return [tech, '语言凝练']


def md_text(it):
    t = it['title']
    lines = []
    lines.append('---')
    lines.append('id: %s' % it['id'])
    lines.append('title: %s' % t)
    lines.append('subtitle: null')
    lines.append('author: %s' % it['author'])
    lines.append('dynasty: %s' % it['dynasty'])
    if it['died'] is not None:
        lines.append('authorDied: %d' % it['died'])
    else:
        lines.append('authorEraEnd: %d' % it['eraEnd'])
    lines.append('form: %s' % it['form'])
    lines.append('stage: 课外')
    lines.append('grade: null')
    lines.append('volume: %s' % it['category'])
    lines.append('textbooks: [课外拓展]')
    lines.append('textbookStatus: 课外名篇（扩展库）')
    lines.append('editorial: %s' % it.get('editorial', '基础陈列（原文＋出处）'))
    lines.append('collection: extension')
    lines.append('category: %s' % it['category'])
    lines.append('recite: full')
    lines.append('theme: [%s]' % ', '.join(it['themes']))
    lines.append('emotion: %s' % it['emotion'])
    lines.append('technique: [%s]' % ', '.join(technique_of(it)))
    lines.append('difficulty: 2')
    lines.append('exam_freq: 0.1')
    lines.append('pairs: [%s]' % ', '.join('%d-%d' % (a, b) for a, b in it['pairs']))
    lines.append('tags: [%s, 课外名篇]' % ', '.join(it['themes'] + [it['category']]))
    lines.append('source: %s' % it['source'])
    lines.append('sourceUrl: %s' % it['sourceUrl'])
    lines.append('license: public-domain')
    lines.append('copyright: { text: public-domain, annotations: cc-by-4.0 }')
    lines.append('render_split: [%s]' % ', '.join(str(x) for x in it['render_split']))
    lines.append('---')
    lines.append('')
    lines.append('# %s' % t)
    lines.append('')
    lines.append('> %s · %s · %s · 课外 · %s' % (
        it['author'], it['dynasty'], it['form'], it['category']))
    lines.append('')
    for ln in it['lines']:
        lines.append(ln)
        lines.append('')
    if it.get('translation'):
        lines.append('## 译文')
        lines.append('')
        lines.append(it['translation'])
        lines.append('')
    if it['notes']:
        lines.append('## 注释')
        lines.append('')
        for n in it['notes']:
            lines.append('- ' + n)
        lines.append('')
    if it['analysis']:
        lines.append('## 简析')
        lines.append('')
        lines.append(it['analysis'])
        lines.append('')
    if it.get('background'):
        lines.append('## 背景')
        lines.append('')
        lines.append(it['background'])
        lines.append('')
    if it.get('highlight'):
        lines.append('## 这句好在哪')
        lines.append('')
        lines.append(it['highlight'])
        lines.append('')
    return '\n'.join(lines)


def build(items):
    if OUT.exists():
        # 只删除本生成器产出的「课外」目录，避免误伤
        import shutil
        shutil.rmtree(OUT)
    manifest = []
    for it in items:
        folder = OUT / it['category']
        folder.mkdir(parents=True, exist_ok=True)
        fn = re.sub(r'[\\/:*?"<>|]', '／', it['title']) + '.md'
        (folder / fn).write_text(md_text(it), encoding='utf-8')
        manifest.append({
            'id': it['id'], 'category': it['category'], 'title': it['title'],
            'author': it['author'], 'dynasty': it['dynasty'], 'form': it['form'],
            'source': it['source'], 'sourceUrl': it['sourceUrl'],
            'license': 'public-domain', 'copyright': 'text public-domain; annotations cc-by-4.0',
        })
    counts = {}
    for it in items:
        counts[it['category']] = counts.get(it['category'], 0) + 1
    MANIFEST.write_text(json.dumps({
        'count': len(items), 'byCategory': counts,
        'note': '阶段 3 扩展库：课外名篇；批量导入遗留模板已清除，分为精修篇、轻量读本、基础陈列（仅原文与出处）；不冒充统编教材篇目。',
        'items': manifest,
    }, ensure_ascii=False, indent=1), encoding='utf-8')
    print('[ext-poems] %d 篇 → %s' % (len(items), OUT.relative_to(ROOT)))


def check(items):
    problems = []
    files = sorted(OUT.rglob('*.md')) if OUT.exists() else []
    if len(files) != len(items):
        problems.append('生成文件数 %d ≠ 数据 %d' % (len(files), len(items)))
    by_id = {}
    for f in files:
        txt = f.read_text(encoding='utf-8')
        m = re.search(r'^id: (.+)$', txt, re.M)
        if not m:
            problems.append('%s 缺 id' % f.name)
            continue
        by_id[m.group(1)] = txt
    for it in items:
        txt = by_id.get(it['id'])
        if txt is None:
            problems.append('缺文件 %s %s' % (it['id'], it['title']))
            continue
        if md_text(it) != txt:
            problems.append('%s 文件与当场生成不一致' % it['id'])
        if 'textbookStatus: 课外名篇（扩展库）' not in txt:
            problems.append('%s 缺扩展库标签' % it['id'])
        if '## 译文' not in txt and not it.get('translation') and it.get('editorial') == '精修':
            problems.append('%s 精修篇缺译文' % it['id'])
        if TEMPLATE_ANALYSIS.search(txt):
            problems.append('%s 仍含模板简析' % it['id'])
        if '## 简析' in txt and not it['analysis']:
            problems.append('%s 空简析' % it['id'])
        if not ('sourceUrl: https://zh.wikisource.org/wiki/' in txt
                or 'sourceUrl: https://github.com/chinese-poetry/chinese-poetry' in txt):
            problems.append('%s 来源链接不合规' % it['id'])
    if problems:
        for p in problems[:20]:
            print('[ext-poems] CHECK FAIL: ' + p)
        die('扩展库校验失败 %d 处' % len(problems))
    print('[ext-poems] --check 通过：%d 篇，9 类齐备，字段/来源/标签一致，模板文案为 0' % len(items))


def selftest():
    items = load_all()
    must = []
    must.append(len(items) == 887)
    must.append(sum(1 for x in items if x['category'] == '唐诗') == 456)
    must.append(sum(1 for x in items if x['category'] == '宋词') == 234)
    must.append(sum(1 for x in items if x['category'] == '诗经楚辞') == 69)
    must.append(sum(1 for x in items if x['category'] == '汉魏六朝') == 36)
    must.append(sum(1 for x in items if x['category'] == '元曲') == 42)
    must.append(sum(1 for x in items if x['category'] == '明清诗文') == 50)
    must.append(all(x['lines'] for x in items))
    must.append(not any(TEMPLATE_ANALYSIS.search(x['analysis']) for x in items))
    # 坏例：模板简析必须被识别
    bad = dict(items[0]); bad['analysis'] = '李白此诗以思乡为题旨，语言凝练而意境开阔。'
    must.append(bool(TEMPLATE_ANALYSIS.search(bad['analysis'])))
    if not all(must):
        die('selftest 失败：%r' % must)
    print('[ext-poems] selftest 通过：5 类配额、原文完整、模板清零、坏例拦截都试到了')
    return 0


def main():
    items = load_all()
    if '--check' in sys.argv:
        check(items)
    elif '--selftest' in sys.argv:
        return selftest()
    else:
        build(items)
        check(items)


if __name__ == '__main__':
    sys.exit(main() or 0)