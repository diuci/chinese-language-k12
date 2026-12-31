#!/usr/bin/env node
// 为故事馆真源标注三轨分区：mainline（中国历史主线）/ traditional（中华传统文化）/ world（世界通识）。
// 规则可重复运行；已有 zone/subzone 会被重算覆盖，其他字段原样保留。
// 用法：node tools/classify-gushi-zones.mjs [--check]
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SRC = path.join(ROOT, 'gushi');
const CHECK = process.argv.includes('--check');

const ZONES = ['mainline', 'traditional', 'world'];
const ZONE_LABEL = { mainline: '中国历史主线', traditional: '中华传统文化', world: '世界通识' };

const MAINLINE_CHINA = new Set([
  'zheng-chenggong-taiwan', 'wang-xizhi-lanting', 'liu-gongquan-calligraphy', 'zhang-xu-cursive',
  'dayan-tower', 'xuanzang-translation-bureau', 'pei-xi', 'zu-chongzhi-pi', 'sanxingdui',
  'dunhuang-library-cave', 'palace-museum',
]);

// 中国现代科技、工程、体育与科考：放世界通识下的 modern_china 子区，避免混进传统文化。
const WORLD_MODERN_CHINA = new Set([
  'zhu-kezhen-phenology', 'nan-rendong-fast', 'mao-yisheng-bridge', 'li-siguang-geology',
  'tong-dizhou-fish', 'hua-luogeng-math', 'chen-jingrun-goldbach', 'tao-xingzhi-xiaozhuang',
  'xu-haifeng-gold', 'china-women-volleyball', 'liu-xiang-hurdles', 'everest-qomolangma',
  'carbon-neutral-forest', 'jiaolong-submersible', 'shanghai-metro', 'china-antarctic-stations',
  'qinghai-tibet-railway', 'yangshan-port', 'three-gorges-dam', 'typhoon-monitoring',
  'rain-gauge-history',
]);

// 现代生活、安全、法律与公共常识：归世界通识下的 modern_life 子区。
const WORLD_MODERN_LIFE = new Set([
  'locksmith-law', 'smart-lock', 'fishing-moratorium', 'drinking-water-safety',
  'sealed-grain', 'pumped-storage', 'influencer-disclosure', 'ad-literacy',
  'fermentation-safety', 'elevator-safety', 'escalator-safety', 'wheelchair-access',
  'assistive-etiquette', 'sleep-hygiene', 'balanced-plate', 'burn-first-aid',
  'acne-care', 'income-tax', 'reclaimed-water-reuse', 'crop-rotation', 'bubble-tea',
]);

// 中国现当代文化名家与儿童文学：保留在传统文化轨的 modern_culture 子区。
const TRADITIONAL_MODERN_CULTURE = new Set([
  'qi-baishi-shrimp', 'mei-lanfang-opera', 'erhu-abing', 'yanfu-xindaya',
  'ye-shengtao-scarecrow', 'bing-xin-letters', 'zhang-tianyi-gourd',
  'hong-xuntao-magical-brush', 'ren-rongrong-kids', 'chen-bochui-children',
]);

function hasAny(text, words) {
  return words.some(w => text.includes(w));
}

function traditionalSubzone(slug, title) {
  if (TRADITIONAL_MODERN_CULTURE.has(slug)) return 'modern_culture';
  const t = title;
  if (hasAny(t, ['书院', '藏书', '天一阁', '文渊阁', '碑林', '文房', '篆刻', '宣纸', '墨', '造纸', '活字', '雕版', '装帧', '古籍', '经典', '国学', '围棋', '七巧板', '华容道', '农历', '节气', '漏刻', '指南针', '火药', '水运仪象台', '记里鼓车', '走马灯', '榫卯'])) return 'academy_and_craft';
  if (hasAny(t, ['瓷', '绣', '雕', '漆', '风筝', '剪纸', '年画', '皮影', '泥人', '景泰蓝', '紫砂', '丝绸', '豆腐', '饺子', '筷子', '酱油', '茶', '旗袍', '汉服', '银饰', '店招', '招幌', '金砖', '古锁', '纺', '染'])) return 'folk_craft_and_custom';
  if (hasAny(t, ['戏', '剧', '曲', '琴', '琵琶', '二胡', '古筝', '笛', '唢呐', '编钟', '画', '书法', '楷书', '狂草', '文房', '诗', '乐', '舞', '印'])) return 'arts_and_music';
  if (hasAny(t, ['园', '塔', '寺', '窟', '桥', '城', '宫', '陵', '民居', '土楼', '碉楼', '窑洞', '吊脚楼', '四合院', '蒙古包', '长城', '运河', '塘', '渠', '水利', '井', '关', '遗址'])) return 'architecture_and_heritage';
  if (hasAny(t, ['山', '河', '湖', '江', '海', '峰', '沙漠', '草原', '湿地', '梯田', '天池', '峡谷', '泉', '瀑布', '喀斯特', '黑土', '黄土', '天坑', '盲鱼'])) return 'geography_and_nature';
  if (hasAny(t, ['节', '端午', '中秋', '春节', '清明', '重阳', '元宵'])) return 'festivals_and_folklore';
  return 'culture_and_heritage';
}

function worldSubzone(title) {
  const t = title;
  if (hasAny(t, ['安全', '垃圾', '急救', '食品', '税', '广告', '法律', '锁', '电梯', '扶梯', '无障碍', '睡眠', '餐盘', '青春痘', '支付', '信用', '理财', '银行', '股票', '预算', '中水', '禁渔', '粮', '水', '储粮', '抽水蓄能'])) return 'modern_life';
  if (hasAny(t, ['原子', '分子', '细胞', '基因', '物理', '化学', '数学', '天文', '航天', '卫星', '地球', '磁', '极光', '电', '力', '发动机', '飞行', '航空', '人工智能', '神经网络', '机器学习', '深度学习', '大模型', '计算', '网络', '机器', '光', '声', '海洋', '气候', '能源', '农业', '作物', '土', '种植', '植物', '动物', '身体', '菌', '病', '药', '医', '传感', '摄影', '机翼', '喷气', '直升机', '客舱', '温室', '面粉', '竹子', '轮作', '颜', '靛蓝', '发酵', '酱油'])) return 'science_and_technology';
  if (hasAny(t, ['史诗', '哲学', '文学', '诗', '戏剧', '电影', '音乐', '绘画', '雕塑', '建筑', '艺术', '体育', '奥运', '神话', '宗教', '节日', '服饰', '饮食', '文字', '语言'])) return 'culture_and_arts';
  if (hasAny(t, ['古', '王朝', '帝国', '战争', '革命', '法典', '金字塔', '罗马', '希腊', '埃及', '印度', '欧洲', '美洲', '中世纪', '文艺复兴', '大航海', '独立', '宣言', '文明', '城邦', '骑士', '国王', '皇帝', '条约', '航线', '新大陆', '工业革命'])) return 'world_history';
  return 'general_knowledge';
}

function classifyStory(s) {
  const title = s.title || '';
  const era = s.era || '';
  if (era === '世界' || era === '现代信息' || era === '澳大利亚' || era === '亚洲') {
    return { zone: 'world', subzone: worldSubzone(title) };
  }
  if (era === '中国') {
    if (MAINLINE_CHINA.has(s.slug)) {
      return { zone: 'mainline', subzone: s.chengyu && s.chengyu.length ? 'chengyu_history' : 'history_story' };
    }
    if (WORLD_MODERN_CHINA.has(s.slug)) return { zone: 'world', subzone: 'modern_china' };
    if (WORLD_MODERN_LIFE.has(s.slug)) return { zone: 'world', subzone: 'modern_life' };
    return { zone: 'traditional', subzone: traditionalSubzone(s.slug, title) };
  }
  // 其余细分朝代均属于中国历史主线。
  let subzone = 'history_story';
  if (s.chengyu && s.chengyu.length) subzone = 'chengyu_history';
  else if (s.kind === '神话传说' || s.kind === '诸子寓言' || s.kind === '古典小说改编' || s.kind === '笔记小说') subzone = 'classical_literature';
  return { zone: 'mainline', subzone };
}

function classifyEvent(e) {
  const title = e.title || '';
  const era = e.era || '';
  if (era === '中国') {
    return { zone: 'traditional', subzone: traditionalSubzone(e.id, title) };
  }
  if (era === '世界' || era === '现代' || era === '地球物理' || era === '汉至世界') {
    return { zone: 'world', subzone: worldSubzone(title) };
  }
  return { zone: 'mainline', subzone: e.timelineKind === 'reading' ? 'reading_topic' : 'history_event' };
}

function read(name) {
  return JSON.parse(fs.readFileSync(path.join(SRC, name), 'utf8'));
}

function write(name, obj) {
  fs.writeFileSync(path.join(SRC, name), JSON.stringify(obj, null, 1) + '\n', 'utf8');
}

const stories = read('stories.json');
const events = read('events.json');
const trails = read('trails.json');
const figures = read('figures.json');
const works = read('works.json');

const storyBySlug = new Map(stories.items.map(s => [s.slug, s]));
const originals = new Map();
for (const s of stories.items) originals.set('story:' + s.slug, { zone: s.zone, subzone: s.subzone });

for (const s of stories.items) {
  const z = classifyStory(s);
  s.zone = z.zone;
  s.subzone = z.subzone;
}
for (const e of events.items) {
  const z = classifyEvent(e);
  e.zone = z.zone;
  e.subzone = z.subzone;
}

// 路线按站点多数归区；跨区路线保留 crossZone 标记。
for (const tr of trails.items) {
  const counts = { mainline: 0, traditional: 0, world: 0 };
  for (const st of tr.steps || []) {
    const s = storyBySlug.get(st.slug);
    if (s) counts[s.zone] = (counts[s.zone] || 0) + 1;
  }
  const order = ZONES.slice().sort((a, b) => counts[b] - counts[a]);
  let zone = order[0] === 'mainline' ? 'mainline' : order[0];
  if (counts[order[0]] === counts[order[1]]) {
    // 平票时，带“世界/全球/国际/奥林匹克”的路线归世界通识，其余仍按第一条站点。
    if (/世界|全球|国际|奥林匹克|奥运/.test(tr.title || '')) zone = 'world';
  }
  tr.zone = zone;
  tr.crossZone = Object.values(counts).filter(n => n > 0).length > 1;
}

// 人物与典籍按关联内容投票归主区；多区关联另存 zones。
function voteZone(slugs) {
  const counts = { mainline: 0, traditional: 0, world: 0 };
  for (const slug of slugs) {
    const s = storyBySlug.get(slug);
    if (s) counts[s.zone] = (counts[s.zone] || 0) + 1;
  }
  const zones = ZONES.filter(z => counts[z] > 0);
  let primary = 'world';
  if (counts.mainline > 0) primary = 'mainline';
  else if (counts.traditional > 0) primary = 'traditional';
  return { zone: primary, zones };
}
for (const f of figures.items) {
  const slugs = new Set();
  for (const s of stories.items) if ((s.figureIds || []).includes(f.id)) slugs.add(s.slug);
  const v = voteZone([...slugs]);
  f.zone = v.zone;
  f.zones = v.zones;
}
for (const w of works.items) {
  const slugs = new Set();
  for (const s of stories.items) {
    if ((s.workIds || []).includes(w.id) || (s.source && s.source.bookId === w.id)) slugs.add(s.slug);
  }
  const v = voteZone([...slugs]);
  w.zone = v.zone;
  w.zones = v.zones;
}

function countsByZone(items) {
  const out = {};
  for (const it of items) out[it.zone] = (out[it.zone] || 0) + 1;
  return out;
}

const summary = {
  stories: countsByZone(stories.items),
  storySubzones: Object.entries(stories.items.reduce((m, s) => { m[s.subzone] = (m[s.subzone] || 0) + 1; return m; }, {})).sort((a, b) => b[1] - a[1]),
  events: countsByZone(events.items),
  trails: countsByZone(trails.items),
  crossZoneTrails: trails.items.filter(t => t.crossZone).length,
  figures: countsByZone(figures.items),
  works: countsByZone(works.items),
};

if (CHECK) {
  console.log(JSON.stringify(summary, null, 2));
  process.exit(0);
}

write('stories.json', stories);
write('events.json', events);
write('trails.json', trails);
write('figures.json', figures);
write('works.json', works);
console.log(JSON.stringify(summary, null, 2));
