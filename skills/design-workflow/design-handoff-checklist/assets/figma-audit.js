// figma-audit.js — READ-ONLY handoff audit, run through the Figma MCP `use_figma` tool.
// Before running, replace the three placeholders in the CONFIG block below:
//   target ids  → JSON array of node ids on ONE page, e.g. ["120:455"] or ["120:455","120:900"]
//   base unit   → spacing base unit, e.g. 4
//   platform    → "ios" | "android" | "web"   (sets the minimum touch target)
// Returns one JSON object (see references/figma.md for the field guide). Changes nothing.

// ---- CONFIG ----
const TARGET_IDS = __TARGET_IDS__;
const BASE = __BASE_UNIT__;
const PLATFORM = "__PLATFORM__";
const MIN_TARGET = PLATFORM === 'ios' ? 44 : PLATFORM === 'android' ? 48 : 24;
const EX = 5;            // examples kept per finding
const DET = 8;           // entries kept per detail list
const MAX_NODES = 8000;
const PANEL_PREFIX = '🧾 Handoff Checklist';
const DATA_NAME = '_handoff-checklist-data';

const DEFAULT_NAME = /^(Frame|Group|Rectangle|Ellipse|Section|Component|Line|Polygon|Star|Image|Auto layout|Container)( \d+)?$/i;
const INTERACTIVE = /button|btn|cta|input|text ?field|textarea|search ?bar|\blink\b|\btab\b|tabs|toggle|switch|checkbox|radio|chip|select|dropdown|menu ?item|list ?item|icon ?button|\bfab\b|segmented|slider|stepper|pill/i;
const STATE_WORDS = /^(default|rest|enabled|normal|hover|hovered|focus|focused|focus-visible|pressed|press|active|disabled|inactive|loading|error|invalid|success|selected|unselected|checked|unchecked|on|off|open|closed|expanded|collapsed|filled|empty|read-only|readonly)$/;
const SHAPES = { VECTOR: 1, BOOLEAN_OPERATION: 1, ELLIPSE: 1, RECTANGLE: 1, LINE: 1, STAR: 1, POLYGON: 1 };

// ---------- helpers ----------
const r2 = v => Math.round(v * 100) / 100;
const frac = v => typeof v === 'number' && Math.abs(v - Math.round(v)) > 0.01;
const clip = s => String(s || '').replace(/\s+/g, ' ').slice(0, 40);
const hx = v => Math.round(v * 255).toString(16).padStart(2, '0');
const toHex = c => ('#' + hx(c.r) + hx(c.g) + hx(c.b)).toUpperCase();
const lin = v => (v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4));
const lum = c => 0.2126 * lin(c.r) + 0.7152 * lin(c.g) + 0.0722 * lin(c.b);
const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); };
const blend = (fg, a, bg) => ({ r: fg.r * a + bg.r * (1 - a), g: fg.g * a + bg.g * (1 - a), b: fg.b * a + bg.b * (1 - a) });
function lab(c) {
  const R = lin(c.r), G = lin(c.g), B = lin(c.b);
  const f = t => (t > 0.008856 ? Math.cbrt(t) : 7.787 * t + 16 / 116);
  const X = f((R * 0.4124 + G * 0.3576 + B * 0.1805) / 0.95047);
  const Y = f(R * 0.2126 + G * 0.7152 + B * 0.0722);
  const Z = f((R * 0.0193 + G * 0.1192 + B * 0.9505) / 1.08883);
  return [116 * Y - 16, 500 * (X - Y), 200 * (Y - Z)];
}
const dE = (a, b) => { const p = lab(a), q = lab(b); return Math.hypot(p[0] - q[0], p[1] - q[1], p[2] - q[2]); };
function gradAngle(t, w, h) {
  try {
    const a = t[0][0], b = t[0][1], c = t[0][2], d = t[1][0], e = t[1][1], f = t[1][2];
    const det = a * e - b * d; if (!det) return null;
    const ia = e / det, ib = -b / det, ic = (b * f - c * e) / det, id = -d / det, ie = a / det, iff = (c * d - a * f) / det;
    const ap = (x, y) => [ia * x + ib * y + ic, id * x + ie * y + iff];
    const s = ap(0, 0.5), en = ap(1, 0.5);
    const deg = Math.atan2((en[1] - s[1]) * h, (en[0] - s[0]) * w) * 180 / Math.PI;
    return Math.round((deg + 90 + 360) % 360); // CSS linear-gradient angle
  } catch (err) { return null; }
}

const F = {};   // findings: key -> { count, examples[] }
const D = {};   // dev details: key -> [ {id, name, value} ]
function add(key, n, value) {
  const f = F[key] || (F[key] = { count: 0, examples: [] });
  f.count++;
  if (f.examples.length < EX) f.examples.push(value === undefined ? { id: n.id, name: clip(n.name) } : { id: n.id, name: clip(n.name), value: value });
}
function detail(key, n, value) {
  const d = D[key] || (D[key] = []);
  if (d.length < DET) d.push({ id: n.id, name: clip(n.name), value: value });
}

const colors = {};    // hex -> { count, raw, rgb, sampleId, sampleName }
const spacing = {};   // value -> count
const radii = {};     // value -> count
const typeSpecs = {}; // spec -> count
const varIds = new Set();
const styleIds = new Set();
function tallyColor(c, n, isRaw) {
  const h = toHex(c);
  const e = colors[h] || (colors[h] = { count: 0, raw: 0, rgb: { r: c.r, g: c.g, b: c.b }, sampleId: n.id, sampleName: clip(n.name) });
  e.count++; if (isRaw) e.raw++;
}
function collectBound(bv) {
  if (!bv) return;
  for (const k in bv) {
    const v = bv[k];
    if (Array.isArray(v)) { for (const x of v) if (x && x.id) varIds.add(x.id); }
    else if (v && v.id) varIds.add(v.id);
  }
}
const styled = id => typeof id === 'string' && id !== '';
function visiblePaints(n, prop) {
  if (!(prop in n)) return [];
  const p = n[prop];
  if (p === figma.mixed) return 'MIXED';
  return Array.isArray(p) ? p.filter(x => x.visible !== false) : [];
}
function textSpec(n) {
  const fn = n.fontName, fs = n.fontSize, lh = n.lineHeight, ls = n.letterSpacing;
  const fam = fn === figma.mixed ? 'mixed' : fn.family + ' ' + fn.style;
  const size = fs === figma.mixed ? 'mixed' : r2(fs);
  const lhS = lh === figma.mixed ? 'mixed' : (lh.unit === 'AUTO' ? 'auto' : r2(lh.value) + (lh.unit === 'PERCENT' ? '%' : ''));
  const lsS = ls === figma.mixed ? 'mixed' : (ls.value === 0 ? '0' : r2(ls.value) + (ls.unit === 'PERCENT' ? '%' : 'px'));
  return fam + '/' + size + '/lh ' + lhS + '/ls ' + lsS;
}
function effSpec(e) {
  const a = e.color ? Math.round(e.color.a * 100) : 100;
  if (e.type === 'DROP_SHADOW' || e.type === 'INNER_SHADOW') {
    return (e.type === 'INNER_SHADOW' ? 'inset ' : '') + r2(e.offset.x) + ' ' + r2(e.offset.y) + ' ' + r2(e.radius) + ' ' + r2(e.spread || 0) + ' ' + toHex(e.color) + ' @' + a + '%';
  }
  if (e.type === 'LAYER_BLUR' || e.type === 'BACKGROUND_BLUR') return e.type.toLowerCase().replace('_', ' ') + ' ' + r2(e.radius || 0);
  return e.type.toLowerCase();
}

// ---------- locate targets (one page switch max) ----------
const first = await figma.getNodeByIdAsync(TARGET_IDS[0]);
if (!first) return { error: 'Target node not found: ' + TARGET_IDS[0] };
let page = first;
while (page && page.type !== 'PAGE') page = page.parent;
if (page && page.id !== figma.currentPage.id) await figma.setCurrentPageAsync(page);
const fetched = await Promise.all(TARGET_IDS.map(id => figma.getNodeByIdAsync(id)));
const roots = fetched.filter(Boolean);
const rootIds = new Set(roots.map(r => r.id));

const targetInfo = [];
for (const r of roots) {
  let dev = null, p = r;
  while (p && p.type !== 'PAGE' && !dev) { if ('devStatus' in p && p.devStatus) dev = p.devStatus.type; p = p.parent; }
  let modes = null;
  if ('explicitVariableModes' in r) { try { modes = r.explicitVariableModes; } catch (err) {} }
  targetInfo.push({ id: r.id, name: r.name, type: r.type, w: r2(r.width), h: r2(r.height), layoutMode: ('layoutMode' in r) ? r.layoutMode : null, devStatus: dev, explicitModes: modes });
}

// ---------- walk ----------
const texts = [];      // text nodes for contrast (incl. inside instances)
const instances = [];
let scanned = 0, truncated = false, annotated = 0;
const stack = roots.slice();
while (stack.length) {
  const n = stack.pop();
  scanned++;
  if (scanned > MAX_NODES) { truncated = true; break; }
  const isRoot = rootIds.has(n.id);
  const isScreen = isRoot || (n.parent && rootIds.has(n.parent.id) && n.parent.type === 'SECTION' && n.type === 'FRAME');

  if (n.visible === false) { add('hiddenLayers', n); continue; }
  if (!isRoot && DEFAULT_NAME.test(n.name) && n.type !== 'TEXT' && n.type !== 'INSTANCE') add('defaultNames', n);

  if ('detachedInfo' in n && n.detachedInfo) add('detachedInstances', n, n.detachedInfo.type);
  if ('boundVariables' in n) collectBound(n.boundVariables);
  if ('annotations' in n && n.annotations && n.annotations.length) {
    annotated++;
    detail('annotations', n, n.annotations.map(a => a.label || a.labelMarkdown || '').join(' | ').slice(0, 90));
  }

  // fills (section backgrounds are canvas chrome, not design)
  const fills = n.type === 'SECTION' ? [] : visiblePaints(n, 'fills');
  const fillStyled = ('fillStyleId' in n) && styled(n.fillStyleId);
  if (fillStyled) styleIds.add(n.fillStyleId);
  if (fills === 'MIXED') { if (n.type === 'TEXT') add('mixedTextFills', n, clip(n.characters)); }
  else {
    for (const p of fills) {
      if (p.type === 'SOLID') {
        const bound = p.boundVariables && p.boundVariables.color;
        if (bound) varIds.add(bound.id);
        tallyColor(p.color, n, !bound && !fillStyled);
        if (!bound && !fillStyled) add('rawFills', n, toHex(p.color) + (p.opacity !== undefined && p.opacity < 1 ? ' @' + Math.round(p.opacity * 100) + '%' : ''));
      } else if (p.type.indexOf('GRADIENT') === 0) {
        const stops = p.gradientStops.map(s => toHex(s.color) + (s.color.a < 1 ? ' @' + Math.round(s.color.a * 100) + '%' : '') + ' ' + Math.round(s.position * 100) + '%').join(' → ');
        const ang = p.type === 'GRADIENT_LINEAR' ? gradAngle(p.gradientTransform, n.width, n.height) : null;
        detail('gradients', n, p.type.replace('GRADIENT_', '').toLowerCase() + (ang !== null ? ' ' + ang + 'deg' : '') + ': ' + stops);
        if (!fillStyled) add('rawGradients', n);
      } else if (p.type === 'IMAGE') {
        detail('images', n, p.scaleMode + ' ' + r2(n.width) + '×' + r2(n.height));
      }
    }
  }

  // strokes
  const strokes = visiblePaints(n, 'strokes');
  if (Array.isArray(strokes) && strokes.length) {
    const strokeStyled = ('strokeStyleId' in n) && styled(n.strokeStyleId);
    for (const p of strokes) {
      if (p.type !== 'SOLID') continue;
      const bound = p.boundVariables && p.boundVariables.color;
      if (bound) varIds.add(bound.id);
      tallyColor(p.color, n, !bound && !strokeStyled);
      if (!bound && !strokeStyled) add('rawStrokes', n, toHex(p.color));
    }
    const w = n.strokeWeight;
    const align = ('strokeAlign' in n) ? n.strokeAlign : 'CENTER';
    const dashed = ('dashPattern' in n) && n.dashPattern && n.dashPattern.length;
    if (align !== 'INSIDE' || dashed || w === figma.mixed) {
      detail('strokes', n, (w === figma.mixed ? 'per-side' : r2(w) + 'px') + ' ' + String(align).toLowerCase() + (dashed ? ' dashed ' + n.dashPattern.join(',') : ''));
    }
  }

  // effects
  if ('effects' in n && Array.isArray(n.effects)) {
    const vis = n.effects.filter(e => e.visible !== false);
    if (vis.length) {
      const effStyled = ('effectStyleId' in n) && styled(n.effectStyleId);
      if (effStyled) styleIds.add(n.effectStyleId);
      const anyBound = vis.some(e => e.boundVariables && Object.keys(e.boundVariables).length);
      if (!effStyled && !anyBound) add('rawEffects', n, vis.map(effSpec).join(' + '));
      for (const e of vis) detail(e.type.indexOf('SHADOW') !== -1 ? 'shadows' : 'blurs', n, effSpec(e));
    }
  }

  // corner radius & smoothing
  if ('cornerRadius' in n && n.type !== 'TEXT') {
    const cr = n.cornerRadius;
    const bv = ('boundVariables' in n && n.boundVariables) || {};
    const radBound = bv.topLeftRadius || bv.topRightRadius || bv.bottomLeftRadius || bv.bottomRightRadius;
    if (cr === figma.mixed) {
      if ('topLeftRadius' in n) detail('perCornerRadii', n, [n.topLeftRadius, n.topRightRadius, n.bottomRightRadius, n.bottomLeftRadius].map(r2).join('/'));
    } else if (cr > 0) {
      radii[r2(cr)] = (radii[r2(cr)] || 0) + 1;
      if (!radBound) add('rawRadii', n, r2(cr));
    }
    if ('cornerSmoothing' in n && n.cornerSmoothing > 0) detail('cornerSmoothing', n, Math.round(n.cornerSmoothing * 100) + '%');
  }

  // layer-level effects devs miss
  if (!isRoot && 'opacity' in n && n.opacity < 0.999) detail('layerOpacity', n, Math.round(n.opacity * 100) + '%');
  if ('blendMode' in n && n.blendMode && n.blendMode !== 'PASS_THROUGH' && n.blendMode !== 'NORMAL') detail('blendModes', n, n.blendMode);
  if ('rotation' in n && Math.abs(n.rotation) > 0.01 && n.type !== 'VECTOR') detail('rotations', n, r2(n.rotation) + '°');
  if ('isMask' in n && n.isMask) detail('masks', n, n.type);

  // fractional geometry
  const parentAL = n.parent && ('layoutMode' in n.parent) && n.parent.layoutMode && n.parent.layoutMode !== 'NONE';
  const absolute = ('layoutPositioning' in n) && n.layoutPositioning === 'ABSOLUTE';
  if (!isRoot && n.type !== 'TEXT' && (!parentAL || absolute) && (frac(n.x) || frac(n.y))) add('fractionalPositions', n, r2(n.x) + ', ' + r2(n.y));
  if ((n.type === 'FRAME' || n.type === 'RECTANGLE' || n.type === 'COMPONENT') && (frac(n.width) || frac(n.height))) add('fractionalSizes', n, r2(n.width) + '×' + r2(n.height));

  // structure / auto layout
  if ((n.type === 'FRAME' || n.type === 'COMPONENT' || n.type === 'GROUP') && 'children' in n) {
    const kids = n.children.filter(c => c.visible !== false);
    const iconLike = kids.length > 0 && kids.every(c => SHAPES[c.type]);
    if (iconLike && n.type !== 'COMPONENT' && n.width <= 64 && n.height <= 64) add('iconsNotComponents', n, r2(n.width) + '×' + r2(n.height));
    if (kids.length > 1 && !iconLike) {
      if (n.type === 'GROUP') add('groupsAsContainers', n, kids.length + ' children');
      else if (n.layoutMode === 'NONE') add(isScreen ? 'screensWithoutAutoLayout' : 'framesWithoutAutoLayout', n, kids.length + ' children');
    }
    if (n.type === 'FRAME' && !isScreen && INTERACTIVE.test(n.name)) add('interactiveFramesNotComponents', n);
  }
  if ('layoutMode' in n && n.layoutMode && n.layoutMode !== 'NONE' && n.type !== 'INSTANCE') {
    const bv = ('boundVariables' in n && n.boundVariables) || {};
    const fields = [['itemSpacing', n.itemSpacing], ['paddingTop', n.paddingTop], ['paddingRight', n.paddingRight], ['paddingBottom', n.paddingBottom], ['paddingLeft', n.paddingLeft]];
    if (n.layoutWrap === 'WRAP' && typeof n.counterAxisSpacing === 'number') fields.push(['counterAxisSpacing', n.counterAxisSpacing]);
    if (n.layoutMode === 'GRID') { if ('gridRowGap' in n) fields.push(['gridRowGap', n.gridRowGap]); if ('gridColumnGap' in n) fields.push(['gridColumnGap', n.gridColumnGap]); }
    if (n.primaryAxisAlignItems === 'SPACE_BETWEEN') { fields.shift(); detail('spaceBetween', n, n.layoutMode.toLowerCase()); }
    const raw = [], off = [];
    for (const pair of fields) {
      const k = pair[0], v = pair[1];
      if (typeof v !== 'number' || v === 0) continue;
      spacing[r2(v)] = (spacing[r2(v)] || 0) + 1;
      if (!bv[k]) raw.push(k + ' ' + r2(v));
      if (Math.abs(v) % BASE !== 0) off.push(k + ' ' + r2(v));
    }
    if (raw.length) add('rawSpacing', n, raw.join(', '));
    if (off.length) add('offScaleSpacing', n, off.join(', '));
  }

  // prototype motion
  if ('reactions' in n && n.reactions && n.reactions.length) {
    for (const re of n.reactions) {
      const acts = re.actions || (re.action ? [re.action] : []);
      for (const a of acts) {
        if (a && a.transition) {
          const t = a.transition;
          detail('motion', n, (re.trigger ? re.trigger.type.toLowerCase() : '?') + ' → ' + String(a.navigation || a.type).toLowerCase() + ', ' + String(t.type).toLowerCase() + ' ' + Math.round((t.duration || 0) * 1000) + 'ms ' + (t.easing ? String(t.easing.type).toLowerCase() : ''));
        }
      }
    }
  }

  // text
  if (n.type === 'TEXT') {
    const ts = n.textStyleId;
    const bv = n.boundVariables || {};
    if (ts === figma.mixed) add('mixedTextStyles', n, clip(n.characters));
    else if (styled(ts)) styleIds.add(ts);
    else if (!bv.fontSize && !bv.fontFamily && !bv.lineHeight && !bv.fontWeight) add('rawText', n, textSpec(n));
    if (ts !== figma.mixed) { const s = textSpec(n); typeSpecs[s] = (typeSpecs[s] || 0) + 1; }
    if (typeof n.fontSize === 'number' && n.fontSize < 12) add('smallText', n, r2(n.fontSize) + 'px');
    const trunc = ('textTruncation' in n) ? n.textTruncation : 'DISABLED';
    if (n.textAutoResize === 'NONE' && trunc !== 'ENDING') add('fixedTextBoxes', n, r2(n.width) + '×' + r2(n.height));
    if (trunc === 'ENDING') detail('truncation', n, 'ellipsis' + (('maxLines' in n) && n.maxLines ? ', max ' + n.maxLines + ' lines' : ''));
    if (n.textCase && n.textCase !== figma.mixed && n.textCase !== 'ORIGINAL') detail('textCase', n, n.textCase);
    if (n.textDecoration && n.textDecoration !== figma.mixed && n.textDecoration !== 'NONE') detail('textDecoration', n, n.textDecoration);
    texts.push(n);
  }

  if (n.type === 'INSTANCE') {
    instances.push(n);
    try { for (const t of n.findAllWithCriteria({ types: ['TEXT'] })) if (t.visible !== false) texts.push(t); } catch (err) {}
    continue; // component internals are the component's responsibility
  }
  if ('children' in n) for (const c of n.children) stack.push(c);
}

// ---------- components & states ----------
const comps = {};
const mains = await Promise.all(instances.slice(0, 250).map(i => i.getMainComponentAsync().catch(() => null)));
instances.slice(0, 250).forEach((inst, i) => {
  const mc = mains[i];
  if (!mc) { add('missingMainComponent', inst); return; }
  const set = mc.parent && mc.parent.type === 'COMPONENT_SET' ? mc.parent : null;
  const owner = set || mc;
  let info = comps[owner.id];
  if (!info) {
    const values = new Set();
    let variants = 1;
    try {
      if (set) { variants = set.children.length; for (const v of set.children) for (const pair of v.name.split(',')) { const kv = pair.split('='); if (kv[1]) values.add(kv[1].trim().toLowerCase()); } }
    } catch (err) {}
    info = comps[owner.id] = { name: owner.name, remote: !!mc.remote, uses: 0, variants: variants, states: Array.from(values).filter(v => STATE_WORDS.test(v)), interactive: INTERACTIVE.test(owner.name), sampleId: inst.id };
  }
  info.uses++;
  if (info.interactive && (inst.width < MIN_TARGET - 0.5 || inst.height < MIN_TARGET - 0.5)) add('smallTouchTargets', inst, r2(inst.width) + '×' + r2(inst.height));
});

// ---------- contrast ----------
function bgFor(n) {
  let cur = n;
  const box = n.absoluteBoundingBox;
  while (cur.parent && cur.parent.type !== 'PAGE') {
    const parent = cur.parent;
    const idx = parent.children.findIndex(c => c.id === cur.id);
    for (let i = idx - 1; i >= 0; i--) {           // siblings beneath
      const s = parent.children[i];
      if (s.visible === false || s.type === 'TEXT' || !('fills' in s) || !box || !s.absoluteBoundingBox) continue;
      const b = s.absoluteBoundingBox;
      if (b.x <= box.x + 0.5 && b.y <= box.y + 0.5 && b.x + b.width >= box.x + box.width - 0.5 && b.y + b.height >= box.y + box.height - 0.5) {
        const ps = Array.isArray(s.fills) ? s.fills.filter(p => p.visible !== false) : [];
        if (ps.length) {
          const top = ps[ps.length - 1];
          if (top.type === 'SOLID' && (top.opacity === undefined || top.opacity > 0.99) && (!('opacity' in s) || s.opacity > 0.99)) return top.color;
          return null;
        }
      }
    }
    if ('fills' in parent && Array.isArray(parent.fills)) {
      const ps = parent.fills.filter(p => p.visible !== false);
      if (ps.length) {
        const top = ps[ps.length - 1];
        if (top.type === 'SOLID' && (top.opacity === undefined || top.opacity > 0.99) && ('opacity' in parent ? parent.opacity > 0.99 : true)) return top.color;
        return null;
      }
    }
    cur = parent;
  }
  try { const pb = figma.currentPage.backgrounds; if (pb && pb[0] && pb[0].type === 'SOLID') return pb[0].color; } catch (err) {}
  return null;
}
let checked = 0, unverified = 0;
for (const t of texts.slice(0, 400)) {
  if (t.fills === figma.mixed || !Array.isArray(t.fills)) { unverified++; continue; }
  const ps = t.fills.filter(p => p.visible !== false);
  if (ps.length !== 1 || ps[0].type !== 'SOLID') { unverified++; continue; }
  const bg = bgFor(t);
  if (!bg) { unverified++; continue; }
  const alpha = (ps[0].opacity === undefined ? 1 : ps[0].opacity) * t.opacity;
  const fg = blend(ps[0].color, alpha, bg);
  const r = ratio(fg, bg);
  checked++;
  const size = typeof t.fontSize === 'number' ? t.fontSize : 14;
  const weight = ('fontWeight' in t) && typeof t.fontWeight === 'number' ? t.fontWeight : 400;
  const large = size >= 24 || (size >= 18.66 && weight >= 700);
  if (r < (large ? 3 : 4.5)) add('lowContrast', t, r.toFixed(2) + ':1 (' + toHex(fg) + ' on ' + toHex(bg) + ', ' + r2(size) + 'px)');
}

// ---------- colour usage & near-duplicates ----------
const colorList = Object.keys(colors).map(h => Object.assign({ hex: h }, colors[h])).sort((a, b) => b.count - a.count);
const nearDup = [];
for (let i = 0; i < colorList.length && nearDup.length < 10; i++) {
  for (let j = i + 1; j < colorList.length && nearDup.length < 10; j++) {
    const a = colorList[i], b = colorList[j];
    if (!a.raw && !b.raw) continue; // two tokens close together are intentional
    const d = dE(a.rgb, b.rgb);
    if (d < 3) nearDup.push({ a: a.hex, b: b.hex, dE: r2(d), aSample: { id: a.sampleId, name: a.sampleName }, bSample: { id: b.sampleId, name: b.sampleName }, rawSide: a.raw && b.raw ? 'both' : (a.raw ? a.hex : b.hex) });
  }
}

// ---------- resolve tokens ----------
const vIds = Array.from(varIds).slice(0, 200);
const vars = await Promise.all(vIds.map(id => figma.variables.getVariableByIdAsync(id).catch(() => null)));
const collIds = new Set();
const variables = vars.filter(Boolean).map(v => { collIds.add(v.variableCollectionId); return { name: v.name, type: v.resolvedType, web: v.codeSyntax && v.codeSyntax.WEB ? v.codeSyntax.WEB : undefined, remote: !!v.remote }; });
const colls = await Promise.all(Array.from(collIds).map(id => figma.variables.getVariableCollectionByIdAsync(id).catch(() => null)));
const collections = colls.filter(Boolean).map(c => ({ name: c.name, modes: c.modes.map(m => m.name) }));
const sts = await Promise.all(Array.from(styleIds).slice(0, 120).map(id => figma.getStyleByIdAsync(id).catch(() => null)));
const styles = sts.filter(Boolean).map(s => ({ name: s.name, type: s.type }));

// ---------- page context: siblings + previous panel ----------
const siblings = [];
let previous = null;
for (const c of figma.currentPage.children) {
  if (c.name.indexOf(PANEL_PREFIX) === 0) {
    if ('findAllWithCriteria' in c) {
      const d = c.findAllWithCriteria({ types: ['TEXT'] }).find(t => t.name === DATA_NAME);
      if (d) { try { const j = JSON.parse(d.characters); const ids = (j.target && (j.target.nodeIds || [j.target.nodeId])) || []; if (ids.indexOf(TARGET_IDS[0]) !== -1) previous = j; } catch (err) {} }
    }
    continue;
  }
  if (siblings.length < 60 && (c.type === 'FRAME' || c.type === 'SECTION' || c.type === 'COMPONENT')) siblings.push({ id: c.id, name: clip(c.name), type: c.type, w: r2(c.width), h: r2(c.height) });
}

const sortCounts = (o, k) => Object.keys(o).map(x => ({ [k]: isNaN(Number(x)) ? x : Number(x), count: o[x] })).sort((a, b) => b.count - a.count);

return {
  target: targetInfo,
  page: { id: page.id, name: page.name },
  platform: PLATFORM, baseUnit: BASE, minTarget: MIN_TARGET,
  scanned: scanned, truncated: truncated, annotatedNodes: annotated,
  findings: F,
  details: D,
  usage: {
    colors: colorList.slice(0, 24).map(c => ({ hex: c.hex, count: c.count, raw: c.raw })),
    distinctColors: colorList.length,
    nearDuplicateColors: nearDup,
    spacing: sortCounts(spacing, 'value').slice(0, 20),
    radii: sortCounts(radii, 'value').slice(0, 12),
    type: sortCounts(typeSpecs, 'spec').slice(0, 16)
  },
  tokens: { variables: variables, collections: collections, styles: styles },
  components: Object.keys(comps).map(k => comps[k]).sort((a, b) => b.uses - a.uses).slice(0, 40),
  contrast: { checked: checked, unverified: unverified },
  siblings: siblings,
  previous: previous
};
