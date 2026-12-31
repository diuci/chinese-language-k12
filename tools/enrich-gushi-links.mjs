#!/usr/bin/env node
// 故事馆 M1-M3 互链补强：事件—人物（仅人工核定的明确关联）、事件—路线双向互链。
// 用法：node tools/enrich-gushi-links.mjs
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
const SRC = path.join(ROOT, 'gushi');
const read = name => JSON.parse(fs.readFileSync(path.join(SRC, name), 'utf8'));
const write = (name, obj) => fs.writeFileSync(path.join(SRC, name), JSON.stringify(obj, null, 1) + '\n', 'utf8');

const events = read('events.json');
const trails = read('trails.json');
const figures = read('figures.json');

// 只收事件正文明确点出、且人物档案确实存在的关联；不做模糊姓名匹配。
const EVENT_FIGURES = {
  'event-mima': ['figure-caesar'],
  'event-zaozhi': ['figure-cai-lun', 'figure-bi-sheng', 'figure-wang-zhen'],
  'event-jinhua': ['figure-darwin'],
  'event-gaoceng': ['figure-elys-otis'],
  'event-dici': ['figure-shen-kuo'],
  'event-hangkong': ['figure-wright-brothers'],
  'event-dizhenhuoshan': ['figure-zhang-heng'],
  'event-biancheng': ['figure-turing'],
  'event-kexuefangfa': ['figure-galileo'],
  'event-guangxue': ['figure-newton', 'figure-euclid'],
  'event-shengyxue': ['figure-galileo', 'figure-zenghouyi'],
  'event-rexue': ['figure-watt'],
  'event-dianci': ['figure-franklin', 'figure-faraday'],
  'event-liangzi': ['figure-einstein'],
  'event-xiangdui': ['figure-newton', 'figure-einstein'],
  'event-tianwengc': ['figure-galileo', 'figure-chang-e'],
  'event-hangtian': ['figure-gagarin', 'figure-chang-e'],
  'event-hangkong2': ['figure-wright-brothers'],
  'event-zhiwu2': ['figure-darwin'],
  'event-dongwuxw': ['figure-darwin', 'figure-fabre'],
  'event-gonggongws': ['figure-john-snow'],
  'event-gongminf': ['figure-hammurabi'],
  'event-fanyi': ['figure-yan-fu'],
  'event-renlei': ['figure-darwin'],
  'event-moon2': ['figure-chang-e'],
  'event-americancrops': ['figure-columbus'],
  'event-papermaking': ['figure-cai-lun'],
  'event-silkroad2': ['figure-zhang-qian'],
  'event-ageexploration': ['figure-columbus', 'figure-magellan'],
  'event-computinghistory': ['figure-turing'],
  'event-zhongguo-gucheng': ['figure-zhang-zeduan'],
  'event-shijie-jianzhu-2': ['figure-li-chun', 'figure-michelangelo'],
  'event-shijie-shijian': ['figure-su-song'],
};

const figIds = new Set(figures.items.map(f => f.id));
let addedFigures = 0;
for (const ev of events.items) {
  const add = (EVENT_FIGURES[ev.id] || []).filter(id => figIds.has(id));
  if (!add.length) continue;
  const cur = Array.isArray(ev.figureIds) ? ev.figureIds : [];
  for (const id of add) if (!cur.includes(id)) { cur.push(id); addedFigures++; }
  ev.figureIds = cur;
}

const evBySlug = new Map();
for (const ev of events.items) for (const slug of ev.storySlugs || []) {
  if (!evBySlug.has(slug)) evBySlug.set(slug, []);
  evBySlug.get(slug).push(ev);
}
const trailBySlug = new Map();
for (const tr of trails.items) for (const st of tr.steps || []) {
  if (!trailBySlug.has(st.slug)) trailBySlug.set(st.slug, []);
  trailBySlug.get(st.slug).push(tr);
}

let eventTrailLinks = 0, trailEventLinks = 0;
for (const ev of events.items) {
  const slugs = new Set(ev.storySlugs || []);
  const scored = [];
  for (const tr of trails.items) {
    const hit = (tr.steps || []).filter(st => slugs.has(st.slug)).length;
    if (hit >= 2 && hit / (tr.steps || []).length >= 0.5) scored.push([hit, tr]);
  }
  scored.sort((a, b) => b[0] - a[0] || a[1].id.localeCompare(b[1].id));
  ev.trailIds = scored.slice(0, 3).map(x => x[1].id);
  eventTrailLinks += ev.trailIds.length;
}
for (const tr of trails.items) {
  const slugs = new Set((tr.steps || []).map(st => st.slug));
  const scored = [];
  for (const ev of events.items) {
    const hit = (ev.storySlugs || []).filter(s => slugs.has(s)).length;
    if (hit >= 2 && hit / (tr.steps || []).length >= 0.5) scored.push([hit, ev]);
  }
  scored.sort((a, b) => b[0] - a[0] || a[1].id.localeCompare(b[1].id));
  tr.eventIds = scored.slice(0, 3).map(x => x[1].id);
  trailEventLinks += tr.eventIds.length;
}

write('events.json', events);
write('trails.json', trails);
console.log(JSON.stringify({ addedEventFigureLinks: addedFigures, eventTrailLinks, trailEventLinks }, null, 2));
