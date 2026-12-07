// figma-annotate.js — OPTIONAL. Adds Dev Mode annotations for developer-facing details
// (exact shadow, gradient, corner smoothing, motion, optical offsets) on the layers themselves,
// where developers and their agents already look. Run only when the user asks for annotations.
// Before running, replace the placeholder on the `const LIST =` line with a JSON array like:
//   [{ "nodeId": "120:470", "label": "Shadow 0 8 24 0 #101828 @8% (effect/elevation-2)", "properties": ["effects"] }]
// "properties" is optional; valid examples: fills, strokes, effects, cornerRadius, itemSpacing, padding,
// fontSize, lineHeight, letterSpacing, opacity, width, height.
// Re-running replaces this skill's own annotations (prefixed "[handoff]") and keeps everyone else's.

const LIST = __ANNOTATIONS_JSON__;
const CATEGORY = 'Handoff detail';

let categoryId = null;
try {
  const cats = await figma.annotations.getAnnotationCategoriesAsync();
  let cat = cats.find(c => c.label === CATEGORY);
  if (!cat) cat = await figma.annotations.addAnnotationCategoryAsync({ label: CATEGORY, color: 'violet' });
  categoryId = cat.id;
} catch (err) { /* categories are optional */ }

const targets = await Promise.all(LIST.map(a => figma.getNodeByIdAsync(a.nodeId)));
const firstFound = targets.find(Boolean);
if (!firstFound) return { error: 'None of the nodes were found' };
let page = firstFound;
while (page.type !== 'PAGE') page = page.parent;
if (page.id !== figma.currentPage.id) await figma.setCurrentPageAsync(page);

const mutated = [], skipped = [];
for (let i = 0; i < LIST.length; i++) {
  const a = LIST[i], n = targets[i];
  if (!n || !('annotations' in n)) { skipped.push({ id: a.nodeId, reason: n ? 'not annotatable (' + n.type + ')' : 'not found' }); continue; }
  const keep = (n.annotations || []).filter(x => (x.labelMarkdown || x.label || '').indexOf('[handoff]') !== 0);
  const ann = { labelMarkdown: '[handoff] ' + a.label };
  if (categoryId) ann.categoryId = categoryId;
  if (a.properties && a.properties.length) ann.properties = a.properties.map(t => ({ type: t }));
  try {
    n.annotations = keep.concat([ann]);
    mutated.push(n.id);
  } catch (err) {
    try { delete ann.properties; n.annotations = keep.concat([ann]); mutated.push(n.id); }
    catch (err2) { skipped.push({ id: n.id, reason: String(err2) }); }
  }
}
return { mutatedNodeIds: mutated, skipped: skipped, categoryId: categoryId };
