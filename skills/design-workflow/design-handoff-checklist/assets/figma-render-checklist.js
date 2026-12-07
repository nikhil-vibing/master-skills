// figma-render-checklist.js — draws the finalized checklist as a panel beside the target.
// Run through the Figma MCP `use_figma` tool. Before running, replace the one placeholder
// on the `const DATA =` line below with the finalized checklist JSON (checklist_tool.py finalize).
// Never edits design layers, creates no styles/variables/components. Replaces an earlier
// panel for the same target (keeping its position) and returns all created node IDs.

const DATA = __CHECKLIST_JSON__;
const PREFIX = '🧾 Handoff Checklist';
const DATA_NAME = '_handoff-checklist-data';
const W = 600, PAD = 32, GAP = 120;
const CW = W - PAD * 2;                 // content width
const PILL_W = 64, ROW_GAP = 12;
const TEXT_W = CW - PILL_W - ROW_GAP;   // item text width
const made = [];

// ---------- target & page (one page switch max) ----------
const ids = (DATA.target && (DATA.target.nodeIds || [DATA.target.nodeId])) || [];
const firstNode = ids.length ? await figma.getNodeByIdAsync(ids[0]) : null;
if (!firstNode) return { error: 'Target not found: ' + ids[0] };
let page = firstNode;
while (page.type !== 'PAGE') page = page.parent;
if (page.id !== figma.currentPage.id) await figma.setCurrentPageAsync(page);

// ---------- fonts (discover, don't guess) ----------
const fonts = await figma.listAvailableFontsAsync();
const has = (fam, st) => fonts.some(f => f.fontName.family === fam && f.fontName.style === st);
const FAM = ['Inter', 'Roboto', 'Arial', 'Helvetica'].find(f => has(f, 'Regular'));
const pick = list => { for (const s of list) if (FAM && has(FAM, s)) return { family: FAM, style: s }; return FAM ? { family: FAM, style: 'Regular' } : fonts[0].fontName; };
const REG = pick(['Regular']);
const MED = pick(['Medium', 'Regular']);
const SEMI = pick(['Semi Bold', 'SemiBold', 'Bold', 'Medium']);
const BOLD = pick(['Bold', 'Semi Bold', 'SemiBold']);
await Promise.all([REG, MED, SEMI, BOLD].map(f => figma.loadFontAsync(f)));

// ---------- helpers ----------
const rgb = h => ({ r: parseInt(h.slice(1, 3), 16) / 255, g: parseInt(h.slice(3, 5), 16) / 255, b: parseInt(h.slice(5, 7), 16) / 255 });
const solid = h => [{ type: 'SOLID', color: rgb(h) }];
const STATUS = {
  fail: { label: 'FIX', fg: '#B42318', bg: '#FEE4E2' },
  warn: { label: 'REVIEW', fg: '#B54708', bg: '#FEF0C7' },
  pass: { label: 'OK', fg: '#067647', bg: '#DCFAE6' },
  todo: { label: 'VERIFY', fg: '#344054', bg: '#EAECF0' }
};
const OWNER_TITLE = { designer: 'DESIGNER — FIX BEFORE HANDOFF', developer: 'DEVELOPER — VERIFY IN BUILD', signoff: 'SIGN-OFF' };

function al(dir, parent, props) {
  const f = figma.createAutoLayout(dir);
  f.fills = [];
  if (props) f.set(props);
  if (parent) parent.appendChild(f);
  made.push(f.id);
  return f;
}
// Text recipe: append to auto-layout parent → HEIGHT autoresize → FIXED width via resize → characters.
function txt(parent, s, font, size, color, width) {
  const t = figma.createText();
  t.fontName = font;
  t.fontSize = size;
  t.lineHeight = { unit: 'PERCENT', value: 145 };
  t.fills = solid(color);
  parent.appendChild(t);
  if (width) {
    t.textAutoResize = 'HEIGHT';
    t.layoutSizingHorizontal = 'FIXED';
    t.resize(width, Math.max(t.height, 12));
  }
  t.characters = String(s);
  made.push(t.id);
  return t;
}
function chip(parent, label, fg, bg) {
  const c = al('HORIZONTAL', parent, { paddingTop: 4, paddingBottom: 4, paddingLeft: 10, paddingRight: 10, cornerRadius: 999 });
  c.fills = solid(bg);
  txt(c, label, SEMI, 12, fg);
  return c;
}
function links(parent, nodeIds, names) {
  const prefix = 'Go to: ';
  const sep = '  ·  ';
  const shown = nodeIds.slice(0, 6);
  const labels = shown.map((id, i) => (names && names[i]) ? String(names[i]).slice(0, 32) : 'layer ' + (i + 1));
  const more = nodeIds.length > 6 ? sep + '+' + (nodeIds.length - 6) + ' more' : '';
  const t = txt(parent, prefix + labels.join(sep) + more, MED, 12, '#175CD3', TEXT_W);
  let pos = prefix.length;
  labels.forEach((lab, i) => {
    try {
      t.setRangeHyperlink(pos, pos + lab.length, { type: 'NODE', value: shown[i] });
      t.setRangeTextDecoration(pos, pos + lab.length, 'UNDERLINE');
    } catch (err) { /* link is a nice-to-have */ }
    pos += lab.length + sep.length;
  });
  return t;
}

// ---------- find an earlier panel for this target ----------
const old = [];
for (const c of page.children) {
  if (c.name.indexOf(PREFIX) !== 0 || !('findAllWithCriteria' in c)) continue;
  const d = c.findAllWithCriteria({ types: ['TEXT'] }).find(t => t.name === DATA_NAME);
  if (!d) continue;
  try {
    const j = JSON.parse(d.characters);
    const tids = (j.target && (j.target.nodeIds || [j.target.nodeId])) || [];
    if (tids.indexOf(ids[0]) !== -1) old.push({ id: c.id, x: c.x, y: c.y });
  } catch (err) {}
}

// ---------- panel ----------
const panel = figma.createAutoLayout('VERTICAL');
made.push(panel.id);
panel.name = PREFIX + ' — ' + (DATA.target.name || 'design');
panel.resize(W, 200);                      // resize first, then sizing modes
panel.counterAxisSizingMode = 'FIXED';
panel.primaryAxisSizingMode = 'AUTO';
panel.set({ paddingTop: PAD, paddingBottom: PAD, paddingLeft: PAD, paddingRight: PAD, itemSpacing: 24, cornerRadius: 16 });
panel.fills = solid('#FFFFFF');
panel.strokes = solid('#D0D5DD');
panel.strokeWeight = 1;
panel.effects = [{ type: 'DROP_SHADOW', color: { r: 0.06, g: 0.09, b: 0.16, a: 0.08 }, offset: { x: 0, y: 8 }, radius: 24, spread: 0, visible: true, blendMode: 'NORMAL' }];

// header
const head = al('VERTICAL', panel, { itemSpacing: 6, name: 'Header' });
head.layoutSizingHorizontal = 'FILL';
const over = txt(head, 'HANDOFF CHECKLIST', SEMI, 11, '#667085', CW);
over.letterSpacing = { unit: 'PERCENT', value: 8 };
txt(head, DATA.title || DATA.target.name, BOLD, 22, '#101828', CW);
const metaBits = [DATA.target.platform, (DATA.target.widths || []).map(w => w + 'px').join(' / '), DATA.generatedAt, DATA.meta].filter(Boolean);
if (metaBits.length) txt(head, metaBits.join('  ·  '), REG, 13, '#475467', CW);

// summary chips
const s = DATA.summary || {};
const chips = al('HORIZONTAL', panel, { itemSpacing: 8, name: 'Summary' });
chips.layoutSizingHorizontal = 'FILL';
chips.layoutWrap = 'WRAP';
chips.counterAxisSpacing = 8;
chip(chips, 'Score ' + (s.score !== undefined ? s.score : '–') + '/100', '#101828', '#F2F4F7');
if (s.blockers) chip(chips, s.blockers + ' to fix', STATUS.fail.fg, STATUS.fail.bg);
if (s.warnings) chip(chips, s.warnings + ' to review', STATUS.warn.fg, STATUS.warn.bg);
if (s.passes) chip(chips, s.passes + ' OK', STATUS.pass.fg, STATUS.pass.bg);
if (s.toVerify) chip(chips, s.toVerify + ' for dev to verify', STATUS.todo.fg, STATUS.todo.bg);

// gate + delta callout
const callLines = [];
if (DATA.gate) callLines.push(DATA.gate);
if (DATA.delta && DATA.delta.hasPrevious) callLines.push('Since last run: ' + DATA.delta.fixed.length + ' fixed · ' + DATA.delta.new.length + ' new · ' + DATA.delta.stillOpen.length + ' still open');
if (callLines.length) {
  const call = al('VERTICAL', panel, { itemSpacing: 4, paddingTop: 12, paddingBottom: 12, paddingLeft: 14, paddingRight: 14, cornerRadius: 10, name: 'Gate' });
  call.fills = solid('#F5F8FF');
  call.layoutSizingHorizontal = 'FILL';
  callLines.forEach((line, i) => txt(call, line, i === 0 ? MED : REG, 13, '#1D2939', CW - 28));
}

// sections grouped by owner
const order = ['designer', 'developer', 'signoff'];
const sections = (DATA.sections || []).filter(sec => sec.items && sec.items.length)
  .sort((a, b) => order.indexOf(a.owner || 'designer') - order.indexOf(b.owner || 'designer'));
const perOwner = {};
sections.forEach(sec => { const o = sec.owner || 'designer'; perOwner[o] = (perOwner[o] || 0) + 1; });
let lastOwner = null;
for (const sec of sections) {
  const owner = sec.owner || 'designer';
  if (owner !== lastOwner) {
    const div = figma.createRectangle();
    panel.appendChild(div);
    div.resize(CW, 1);
    div.fills = solid('#EAECF0');
    div.layoutSizingHorizontal = 'FILL';
    made.push(div.id);
    const oh = txt(panel, OWNER_TITLE[owner] || owner.toUpperCase(), BOLD, 12, '#344054', CW);
    oh.letterSpacing = { unit: 'PERCENT', value: 6 };
    lastOwner = owner;
  }
  const box = al('VERTICAL', panel, { itemSpacing: 12, name: sec.title || sec.id });
  box.layoutSizingHorizontal = 'FILL';
  const c = { fail: 0, warn: 0, pass: 0, todo: 0 };
  sec.items.forEach(it => { if (c[it.status] !== undefined) c[it.status]++; });
  const countStr = [c.fail && c.fail + ' fix', c.warn && c.warn + ' review', c.pass && c.pass + ' ok', c.todo && c.todo + ' verify'].filter(Boolean).join(' · ');
  if (perOwner[owner] > 1) txt(box, (sec.title || sec.id) + (countStr ? '   ' + countStr : ''), SEMI, 15, '#101828', CW);
  for (const it of sec.items) {
    const st = STATUS[it.status] || STATUS.todo;
    const row = al('HORIZONTAL', box, { itemSpacing: ROW_GAP, name: it.key || 'item' });
    row.counterAxisAlignItems = 'MIN';
    const pill = al('HORIZONTAL', row, { cornerRadius: 6, name: 'status' });
    pill.resize(PILL_W, 22);
    pill.primaryAxisAlignItems = 'CENTER';
    pill.counterAxisAlignItems = 'CENTER';
    pill.fills = solid(st.bg);
    txt(pill, st.label, BOLD, 10, st.fg);
    const col = al('VERTICAL', row, { itemSpacing: 3, name: 'text' });
    txt(col, it.text, MED, 13, '#101828', TEXT_W);
    const sub = [it.detail, it.fix ? 'Fix: ' + it.fix : null].filter(Boolean).join('\n');
    if (sub) txt(col, sub, REG, 12, '#475467', TEXT_W);
    if (it.nodeIds && it.nodeIds.length) links(col, it.nodeIds, it.nodeNames);
  }
}

// footer
const footDiv = figma.createRectangle();
panel.appendChild(footDiv);
footDiv.resize(CW, 1);
footDiv.fills = solid('#EAECF0');
footDiv.layoutSizingHorizontal = 'FILL';
made.push(footDiv.id);
txt(panel, 'Generated by design-handoff-checklist · ' + (DATA.generatedAt || '') + '. Re-run after fixes to refresh. This panel never changes the design and is safe to delete.', REG, 11, '#98A2B3', CW);

// hidden machine-readable data for the next run
const allItems = [];
for (const sec of DATA.sections || []) for (const it of sec.items || []) allItems.push({ key: it.key, status: it.status });
const dataNode = txt(panel, JSON.stringify({ v: 1, target: { name: DATA.target.name, nodeIds: ids }, generatedAt: DATA.generatedAt, items: allItems }), REG, 8, '#98A2B3');
dataNode.name = DATA_NAME;
dataNode.visible = false;

// ---------- placement ----------
function topLevel(n) { let t = n; while (t.parent && t.parent.type !== 'PAGE') t = t.parent; return t; }
let bounds = null;
const targets = await Promise.all(ids.map(id => figma.getNodeByIdAsync(id)));
for (const n of targets) {
  if (!n) continue;
  const t = topLevel(n);
  const b = { x: t.x, y: t.y, r: t.x + t.width, btm: t.y + t.height };
  bounds = bounds ? { x: Math.min(bounds.x, b.x), y: Math.min(bounds.y, b.y), r: Math.max(bounds.r, b.r), btm: Math.max(bounds.btm, b.btm) } : b;
}
const oldIds = old.map(o => o.id);
const H = panel.height;
const others = page.children.filter(c => c.id !== panel.id && oldIds.indexOf(c.id) === -1);
const hits = (X, Y) => others.some(c => X < c.x + c.width && X + W > c.x && Y < c.y + c.height && Y + H > c.y);
let x, y;
if (old.length) { x = old[0].x; y = old[0].y; }
else {
  x = bounds.r + GAP; y = bounds.y;
  if (hits(x, y)) {
    if (!hits(bounds.x, bounds.btm + GAP)) { x = bounds.x; y = bounds.btm + GAP; }
    else { x = Math.max.apply(null, others.map(c => c.x + c.width)) + GAP; y = bounds.y; }
  }
}
panel.x = Math.round(x);
panel.y = Math.round(y);
for (const o of old) { const n = await figma.getNodeByIdAsync(o.id); if (n) n.remove(); }
try { figma.viewport.scrollAndZoomIntoView([panel]); } catch (err) {}

// ---------- verify ----------
const collapsed = panel.findAllWithCriteria({ types: ['TEXT'] }).filter(t => t.visible !== false && t.width < 4).map(t => t.id);
await panel.screenshot();
return {
  panelId: panel.id,
  createdNodeIds: made,
  removedPanelIds: oldIds,
  position: { x: panel.x, y: panel.y, w: panel.width, h: Math.round(panel.height) },
  items: allItems.length,
  font: FAM || REG.family,
  collapsedTextIds: collapsed
};
