#!/usr/bin/env node
// 故事馆内容门禁：三轨归位、实体完整、双向可达、主线不串世界通识。
// 只读真源与公开成语库；错误退出码 1，警告不阻断。
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const read = f => JSON.parse(fs.readFileSync(path.join(ROOT, f), 'utf8')).items;
const stories = read('gushi/stories.json');
const events = read('gushi/events.json');
const trails = read('gushi/trails.json');
const figures = read('gushi/figures.json');
const works = read('gushi/works.json');
const themes = read('gushi/themes.json');
const chengyu = read('data/chengyu.json');

const ZONES = ['mainline', 'traditional', 'world'];
const SUBZONES = new Set([
  'chengyu_history', 'history_story', 'classical_literature',
  'architecture_and_heritage', 'folk_craft_and_custom', 'academy_and_craft', 'geography_and_nature',
  'arts_and_music', 'culture_and_heritage', 'modern_culture', 'festivals_and_folklore',
  'world_history', 'general_knowledge', 'science_and_technology', 'culture_and_arts', 'modern_life', 'modern_china',
]);
const ERAS = new Set(['上古传说', '先秦', '秦汉', '魏晋南北朝', '隋唐五代', '宋元', '明清', '近现代', '现当代', '跨时代', '世界古代', '世界近现代', '世界当代']);
const KINDS = new Set(['史书记载', '笔记小说', '神话传说', '诸子寓言', '诗文文章', '古典小说改编', '文化专题', '世界通识']);

const errors = [];
const warnings = [];
const err = msg => errors.push(msg);
const warn = msg => warnings.push(msg);
const nonempty = v => typeof v === 'string' ? v.trim().length > 0 : Array.isArray(v) ? v.length > 0 : !!v;

function unique(list, key, label) {
  const seen = new Set();
  for (const x of list) {
    if (!x[key]) err(`${label} 缺少 ${key}`);
    else if (seen.has(x[key])) err(`${label} 重复 ${key}：${x[key]}`);
    seen.add(x[key]);
  }
}
unique(stories, 'slug', '故事');
unique(events, 'id', '事件');
unique(trails, 'id', '路线');
unique(figures, 'id', '人物');
unique(works, 'id', '典籍');
unique(themes, 'id', '主题');

const storyBy = new Map(stories.map(s => [s.slug, s]));
const eventBy = new Map(events.map(e => [e.id, e]));
const trailBy = new Map(trails.map(t => [t.id, t]));
const figureBy = new Map(figures.map(f => [f.id, f]));
const workBy = new Map(works.map(w => [w.id, w]));
const cyBy = new Map(chengyu.map(c => [c.word, c]));
const cyById = new Map(chengyu.map(c => [c.id, c]));
const EVENT_SUBZONES = new Set([...SUBZONES, 'history_event', 'reading_topic']);

const storyToEvents = new Map();
for (const e of events) for (const sl of e.storySlugs || []) {
  if (!storyToEvents.has(sl)) storyToEvents.set(sl, []);
  storyToEvents.get(sl).push(e.id);
}

// 1) 三轨归位与基础字段
for (const s of stories) {
  const tag = `故事 ${s.slug || '(无 slug)'}`;
  if (!ZONES.includes(s.zone)) err(`${tag} zone 非法：${s.zone}`);
  if (!SUBZONES.has(s.subzone)) err(`${tag} subzone 非法：${s.subzone}`);
  if (!ERAS.has(s.era)) err(`${tag} era 未标准化：${s.era}`);
  if (!s.eraLabel) warn(`${tag} 缺 eraLabel`);
  if (!KINDS.has(s.kind)) err(`${tag} kind 非法：${s.kind}`);
  for (const k of ['title', 'hook', 'takeaway', 'truthNote', 'compareNote', 'ageRange', 'readingMode', 'license', 'copyright', 'reviewedAt']) {
    if (!nonempty(s[k])) err(`${tag} 缺 ${k}`);
  }
  if (!s.source || !nonempty(s.source.bookId) || !nonempty(s.source.quote) || !nonempty(s.source.chapter)) err(`${tag} 来源信息不完整`);
  else if (!workBy.has(s.source.bookId)) err(`${tag} source.bookId 不存在：${s.source.bookId}`);
  if (!Array.isArray(s.scenes) || s.scenes.length < 1) err(`${tag} 缺场景正文`);
  else for (const sc of s.scenes) if (!nonempty(sc.title) || !nonempty(sc.text)) err(`${tag} 存在空场景`);

  const rels = s.relations || [];
  if (rels.length < 2 || rels.length > 6) err(`${tag} relations 数量应为 2–6，实际 ${rels.length}`);
  const relSeen = new Set();
  for (const r of rels) {
    if (!storyBy.has(r.target)) err(`${tag} relation 目标不存在：${r.target}`);
    if (!nonempty(r.reason) || !nonempty(r.label)) err(`${tag} relation 缺 label/reason`);
    if (relSeen.has(r.target)) err(`${tag} relation 重复指向：${r.target}`);
    relSeen.add(r.target);
    if (s.zone === 'mainline' && storyBy.get(r.target)?.zone === 'world') err(`${tag} 主线关系指向世界通识：${r.target}`);
  }
  for (const fid of s.figureIds || []) if (!figureBy.has(fid)) err(`${tag} figureId 不存在：${fid}`);
  for (const wid of s.workIds || []) if (!workBy.has(wid)) err(`${tag} workId 不存在：${wid}`);
  if (s.zone === 'mainline') {
    if (!(s.workIds || []).length) err(`${tag} 主线故事缺来源典籍`);
    if (!(s.chengyu || []).length && !(s.figureIds || []).length) warn(`${tag} 主线故事既无成语也无人物流转入口`);
    for (const fid of s.figureIds || []) if (figureBy.get(fid)?.zone !== 'mainline') err(`${tag} 主线故事引用非主线人物：${fid}`);
    for (const wid of s.workIds || []) if (workBy.get(wid)?.zone !== 'mainline') err(`${tag} 主线故事引用非主线典籍：${wid}`);
  }
  for (const c of s.chengyu || []) {
    const meta = cyBy.get(c.word);
    if (!meta) err(`${tag} 成语未收录：${c.word}`);
    if (!nonempty(c.role)) err(`${tag} 成语缺 role：${c.word}`);
    if (!nonempty(c.note)) err(`${tag} 成语缺 note：${c.word}`);
  }
}

// 2) 事件、路线、人物、典籍
for (const e of events) {
  const tag = `事件 ${e.id}`;
  if (!ZONES.includes(e.zone)) err(`${tag} zone 非法`);
  if (!EVENT_SUBZONES.has(e.subzone)) err(`${tag} subzone 非法：${e.subzone}`);
  if (!ERAS.has(e.era)) err(`${tag} era 未标准化：${e.era}`);
  for (const k of ['title', 'summary', 'background', 'truthNote']) if (!nonempty(e[k])) err(`${tag} 缺 ${k}`);
  if (!Array.isArray(e.timeline) || e.timeline.length < 2) err(`${tag} timeline 少于 2 段`);
  if (!(e.storySlugs || []).length) err(`${tag} 缺相关故事`);
  for (const sl of e.storySlugs || []) {
    if (!storyBy.has(sl)) err(`${tag} story 不存在：${sl}`);
    else if (e.zone === 'mainline' && storyBy.get(sl).zone !== 'mainline') err(`${tag} 主线事件引用非主线故事：${sl}`);
  }
  for (const fid of e.figureIds || []) if (!figureBy.has(fid)) err(`${tag} figure 不存在：${fid}`);
  for (const wid of e.workIds || []) if (!workBy.has(wid)) err(`${tag} work 不存在：${wid}`);
  if (!(e.workIds || []).length) err(`${tag} 缺典籍`);
  if (e.zone === 'mainline') {
    if (!(e.figureIds || []).length) err(`${tag} 主线事件缺人物`);
    if (!(e.idiomWords || []).length) err(`${tag} 主线事件缺成语`);
    if (!(e.trailIds || []).length) err(`${tag} 主线事件缺路线`);
    for (const tid of e.trailIds || []) {
      if (!trailBy.has(tid)) err(`${tag} trail 不存在：${tid}`);
      else if (!(trailBy.get(tid).eventIds || []).includes(e.id)) err(`${tag} 与路线 ${tid} 未双向关联`);
    }
    for (const fid of e.figureIds || []) if (figureBy.get(fid)?.zone !== 'mainline') err(`${tag} 主线事件引用非主线人物：${fid}`);
    for (const wid of e.workIds || []) if (workBy.get(wid)?.zone !== 'mainline') err(`${tag} 主线事件引用非主线典籍：${wid}`);
  }
  for (const w of e.idiomWords || []) if (!cyBy.has(w)) warn(`${tag} idiomWords 未在成语库：${w}`);
}

for (const t of trails) {
  const tag = `路线 ${t.id}`;
  if (!ZONES.includes(t.zone)) err(`${tag} zone 非法`);
  if (!Array.isArray(t.steps) || t.steps.length < 3) err(`${tag} 少于 3 步`);
  if (!t.closing || !(t.closing.recap || []).length || !nonempty(t.closing.question)) err(`${tag} 缺 closing recap/question`);
  if (!(t.eventIds || []).length) err(`${tag} 缺关联事件`);
  const stepZones = new Set();
  for (const st of t.steps || []) {
    if (!nonempty(st.slug) || !nonempty(st.label) || !nonempty(st.why)) err(`${tag} 存在空步骤`);
    const s = storyBy.get(st.slug);
    if (!s) err(`${tag} 步骤故事不存在：${st.slug}`);
    else stepZones.add(s.zone);
    if (t.zone === 'mainline' && s && s.zone !== 'mainline') err(`${tag} 主线路线含非主线步骤：${st.slug}`);
  }
  const isCross = [...stepZones].some(z => z !== t.zone);
  if (!!t.crossZone !== isCross) err(`${tag} crossZone 标记与实际跨区不一致（标记 ${!!t.crossZone}，实际 ${isCross}）`);
  for (const eid of t.eventIds || []) {
    const e = eventBy.get(eid);
    if (!e) err(`${tag} event 不存在：${eid}`);
    else {
      if (t.zone === 'mainline' && e.zone !== 'mainline') err(`${tag} 主线路线关联非主线事件：${eid}`);
      if (!(e.trailIds || []).includes(t.id)) err(`${tag} 与事件 ${eid} 未双向关联`);
    }
  }
}

const referencedFigures = new Set();
for (const s of stories) for (const id of s.figureIds || []) referencedFigures.add(id);
for (const e of events) for (const id of e.figureIds || []) referencedFigures.add(id);
for (const f of figures) {
  const tag = `人物 ${f.id}`;
  if (!ZONES.includes(f.zone)) err(`${tag} zone 非法`);
  if (!ERAS.has(f.era)) err(`${tag} era 未标准化：${f.era}`);
  for (const k of ['name', 'oneLine', 'sourceNote']) if (!nonempty(f[k])) err(`${tag} 缺 ${k}`);
  if (f.zone === 'mainline' && !referencedFigures.has(f.id)) err(`${tag} 主线人物无故事/事件引用`);
}

const referencedWorks = new Set();
for (const s of stories) for (const id of s.workIds || []) referencedWorks.add(id);
for (const e of events) for (const id of e.workIds || []) referencedWorks.add(id);
for (const w of works) {
  const tag = `典籍 ${w.id}`;
  if (!ZONES.includes(w.zone)) err(`${tag} zone 非法`);
  if (!ERAS.has(w.era)) err(`${tag} era 未标准化：${w.era}`);
  for (const k of ['title', 'workType', 'author', 'oneLine']) if (!nonempty(w[k])) err(`${tag} 缺 ${k}`);
  if (w.zone === 'mainline') {
    if (!(w.readingGuide || []).length) err(`${tag} 主线典籍缺 readingGuide`);
    if (!referencedWorks.has(w.id)) err(`${tag} 主线典籍无故事/事件引用`);
  }
}

for (const t of themes) {
  const tag = `主题 ${t.id}`;
  if (!nonempty(t.name) || !nonempty(t.desc)) err(`${tag} 缺 name/desc`);
  const n = stories.filter(s => s.zone === 'mainline' && (s.themes || []).includes(t.id)).length;
  if (n < 3) err(`${tag} 主线故事少于 3 篇（${n}）`);
}

// 2b) 出版级来源与辅文质量门禁（结构门禁之外）
const quoteGeneric = /^《[^》]+》所载故事。$/;
for (const [label, list] of [['故事', stories], ['事件', events], ['人物', figures], ['典籍/专题', works]]) {
  for (const x of list.filter(item => ['mainline', 'traditional'].includes(item.zone))) {
    if (!x.eraLabel || x.eraLabel === '中国') err(`${label} ${x.id || x.slug} eraLabel 未按时代归位：${x.eraLabel}`);
  }
}
for (const s of stories) {
  if (!['mainline', 'traditional'].includes(s.zone)) continue;
  const tag = `故事 ${s.slug}`;
  const src = s.source || {};
  if (quoteGeneric.test(src.note || '')) err(`${tag} 来源注记仍是通用模板：${src.note}`);
  if (src.url === 'https://zh.wikisource.org/') err(`${tag} 来源链接只指向维基文库首页`);
  if (s.zone === 'traditional') {
    if (src.quoteKind !== 'summary') err(`${tag} 传统文化专题未标记 quoteKind=summary，页面会把提要误作原文`);
    if (src.url) err(`${tag} 传统文化专题来源链接应为空或具体来源：${src.url}`);
    if (!/^文化专题编辑稿：/.test(src.note || '')) err(`${tag} 传统文化专题来源说明不规范`);
  }
}
for (const f of figures.filter(x => x.zone === 'traditional')) {
  const tag = `传统文化人物 ${f.id}`;
  if (String(f.oneLine || '').length < 20) err(`${tag} oneLine 过薄（${String(f.oneLine || '').length} 字）`);
  if (/^(相关史料|相关传说|相关戏曲史料|相关曲艺史料|相关川剧史料)。$/.test(f.sourceNote || '')) err(`${tag} sourceNote 仍是泛称：${f.sourceNote}`);
  if (!f.eraLabel || f.eraLabel === '中国') err(`${tag} eraLabel 未按时代归位：${f.eraLabel}`);
}
for (const w of works.filter(x => ['mainline', 'traditional'].includes(x.zone))) {
  const tag = `典籍/专题 ${w.id}`;
  if (!Array.isArray(w.readingGuide) || !w.readingGuide.length) err(`${tag} 缺 readingGuide`);
  else if (w.readingGuide.some(g => typeof g !== 'string' || g.length < 15)) err(`${tag} readingGuide 存在过短项`);
  if (!w.eraLabel || w.eraLabel === '中国') err(`${tag} eraLabel 未按时代归位：${w.eraLabel}`);
  if (w.zone === 'traditional' && /^(相关作者|本站编辑)$/.test(w.author || '')) err(`${tag} author 仍是占位称谓：${w.author}`);
}
const guideSeen = new Map();
for (const w of works.filter(x => ['mainline', 'traditional'].includes(x.zone))) {
  const key = JSON.stringify(w.readingGuide || []);
  if (guideSeen.has(key)) err(`readingGuide 批量重复：${guideSeen.get(key)} 与 ${w.id}`);
  else guideSeen.set(key, w.id);
}
for (const e of events.filter(x => x.zone === 'mainline')) {
  if (String(e.background || '').length < 40) err(`事件 ${e.id} background 过短（${String(e.background || '').length} 字）`);
}

// 3) 公开成语：有出处、释义、用法、例句，且能进入故事或说明为非叙事性
const mainlineWords = new Map();
for (const s of stories.filter(x => x.zone === 'mainline')) for (const c of s.chengyu || []) {
  if (!mainlineWords.has(c.word)) mainlineWords.set(c.word, []);
  mainlineWords.get(c.word).push(s.slug);
}
for (const c of chengyu.filter(x => (x.status || 'published') === 'published')) {
  const tag = `公开成语 ${c.word}`;
  for (const k of ['word', 'pinyin', 'source', 'sourceQuote', 'story', 'usage', 'example']) if (!nonempty(c[k])) err(`${tag} 缺 ${k}`);
  const linked = mainlineWords.has(c.word);
  if (!linked && c.storyType !== 'non_narrative') err(`${tag} 未关联主线故事，也未标注 non_narrative`);
  if (!linked && c.storyType === 'non_narrative' && !(c.workId || (c.figureIds || []).length)) err(`${tag} 非叙事性成语缺典籍/人物关联`);
  if (linked && c.storyType === 'non_narrative') warn(`${tag} 同时有故事链接与 non_narrative 标记`);
  if (c.workId && !workBy.has(c.workId)) err(`${tag} workId 不存在：${c.workId}`);
  for (const fid of c.figureIds || []) if (!figureBy.has(fid)) err(`${tag} figureId 不存在：${fid}`);
  for (const r of c.relatedIdioms || []) if (!cyById.has(r.id)) err(`${tag} relatedIdioms 不存在：${r.id}`);
}

// 4) 关系反向检查
for (const t of trails) for (const st of t.steps || []) {
  const s = storyBy.get(st.slug);
  if (s && (!s.trail || s.trail.id !== t.id)) {
    // 故事可属于多条路线，暂不视为错误；提示即可
  }
}

// 输出摘要
const zoneCount = (list, z) => list.filter(x => x.zone === z).length;
const summary = {
  stories: Object.fromEntries(ZONES.map(z => [z, zoneCount(stories, z)])),
  events: Object.fromEntries(ZONES.map(z => [z, zoneCount(events, z)])),
  trails: Object.fromEntries(ZONES.map(z => [z, zoneCount(trails, z)])),
  figures: Object.fromEntries(ZONES.map(z => [z, zoneCount(figures, z)])),
  works: Object.fromEntries(ZONES.map(z => [z, zoneCount(works, z)])),
  mainlineStoriesWithChengyu: stories.filter(s => s.zone === 'mainline' && (s.chengyu || []).length).length,
  mainlineStoriesWithFigure: stories.filter(s => s.zone === 'mainline' && (s.figureIds || []).length).length,
  mainlineStoriesWithoutChengyuOrFigure: stories.filter(s => s.zone === 'mainline' && !(s.chengyu || []).length && !(s.figureIds || []).length).map(s => s.slug),
  publishedChengyu: chengyu.filter(c => (c.status || 'published') === 'published').length,
  publishedChengyuLinked: chengyu.filter(c => (c.status || 'published') === 'published' && mainlineWords.has(c.word)).length,
  mainlineEventMissingFigure: events.filter(e => e.zone === 'mainline' && !(e.figureIds || []).length).length,
  mainlineTrailMissingEvent: trails.filter(t => t.zone === 'mainline' && !(t.eventIds || []).length).length,
  genericStorySourceNotes: stories.filter(s => ['mainline', 'traditional'].includes(s.zone) && quoteGeneric.test(s.source?.note || '')).length,
  traditionalStorySummarySources: stories.filter(s => s.zone === 'traditional' && s.source?.quoteKind === 'summary').length,
  traditionalWorksDistinctGuides: new Set(works.filter(w => w.zone === 'traditional').map(w => JSON.stringify(w.readingGuide))).size,
  traditionalFigureGenericNotes: figures.filter(f => f.zone === 'traditional' && /^(相关史料|相关传说|相关戏曲史料|相关曲艺史料|相关川剧史料)。$/.test(f.sourceNote || '')).length,
};
console.log(JSON.stringify(summary, null, 2));
if (warnings.length) {
  console.log(`\n警告 ${warnings.length} 条：`);
  for (const w of warnings.slice(0, 40)) console.log('  - ' + w);
  if (warnings.length > 40) console.log(`  ... 其余 ${warnings.length - 40} 条`);
}
if (errors.length) {
  console.error(`\nFAIL：${errors.length} 个门禁错误`);
  for (const e of errors.slice(0, 80)) console.error('  - ' + e);
  if (errors.length > 80) console.error(`  ... 其余 ${errors.length - 80} 条`);
  process.exit(1);
}
console.log('\nCHECK OK：故事馆三轨、实体与公开成语门禁通过。');
