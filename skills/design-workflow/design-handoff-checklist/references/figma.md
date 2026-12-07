# Figma adapter

This covers the call sequence, placeholders, audit field guide, gotchas and limits for the remote or desktop Figma MCP server. Tool names may carry a prefix in your environment (e.g. `mcp__Figma__use_figma`). Match them by name.

## Contents
1. Before you start
2. Call sequence
3. Injecting placeholders
4. Audit output field guide
5. Errors and gotchas
6. Limits

---

## 1. Before you start

**Load Figma's own guidance before the first `use_figma` call.** Figma's MCP server requires it.

1. Load `figma-use`. If the `/figma-use` skill is available, use it. Otherwise read `skill://figma/figma-use/SKILL.md` with `get_figma_skill`.
2. Because the panel is a visible canvas change, Figma's server also requires `figma-generate-design`. Read `skill://figma/figma-generate-design/SKILL.md` the same way.
3. Pass the names you loaded in `skillNames` on each `use_figma` call:
   - for the read-only audit: `figma-use`;
   - for the render call: `figma-use,figma-generate-design`.

   If you loaded them as MCP resources, prefix each name with `resource:`, e.g. `resource:figma-use`.

The panel deliberately uses its own neutral styling and does **not** pull in the file's design system. It is a note layer, not product UI, so it must never add components, styles or variables to the file.

**Parse the link.**

| Link | fileKey | nodeId |
|---|---|---|
| `figma.com/design/<fileKey>/<name>?node-id=120-455` | `<fileKey>` | `120:455` (`-` becomes `:`) |
| `.../design/<fileKey>/branch/<branchKey>/...` | `<branchKey>` | as above |

`/board/` (FigJam) and `/slides/` files are out of scope. Tell the user the skill audits design files.

**No `node-id` in the link?** Call `get_metadata(fileKey)` with no nodeId. It lists the pages and shows "Currently selected nodes" if the user has a selection.
- Use the selection if it matches what the user described.
- Otherwise call `get_metadata(fileKey, pageId)` to list the top-level frames and ask which one(s) to check.

## 2. Call sequence

These are typically 5–7 calls. The independent reads (2b and 2c) can go in parallel.

**2a. Audit (read-only).** Read `assets/figma-audit.js`, substitute the three placeholders (section 3), and run:

```
use_figma(fileKey, code=<script>, description="Read-only handoff audit of <frame name>", skillNames="figma-use")
```

All target ids must be on **one page**. If the user picked frames on several pages, run one audit per page, in parallel, and merge the results.

**2b. Token values.** Call `get_variable_defs(fileKey, nodeId)` for the main target. It returns `name → value` for the variables and styles the selection uses. Combine it with `tokens.variables` from the audit to:
- write the developer `dev.colours` and `dev.type` items, and
- suggest the "closest token" in FIX items.

**2c. Screenshot.** Call `get_screenshot(fileKey, nodeId, maxDimension=1600)` for mobile frames, or `2048` for desktop.
- It returns a short-lived URL. If your environment can't download it (sandboxed shell, blocked host), call it again with `enableBase64Response: true`.
- For very tall pages, screenshot the important sections separately rather than shrinking the whole page until the text is unreadable.

**2d. Visual review, then write the checklist** following `references/checklist-rules.md`, then run `finalize`.
- If the audit returned `previous`, save it as `prev.json` and pass `--prev prev.json`.
- Set `"tool": "figma"`, and fill `target.fileKey` and `target.url` so the sign-off link item can use them.

**2e. Render.** Read `assets/figma-render-checklist.js`, put the finalized JSON in place of the placeholder (section 3), and run:

```
use_figma(fileKey, code=<script>, description="Draw handoff checklist panel next to <frame name>", skillNames="figma-use,figma-generate-design")
```

The script returns `panelId`, `createdNodeIds`, `position`, `collapsedTextIds` and an inline screenshot of the panel. Then:
- If `collapsedTextIds` isn't empty, or the screenshot shows clipped or overlapping text, fix just those nodes in **one** targeted `use_figma` call.
- If the panel is too tall to read in the inline screenshot, call `get_screenshot(fileKey, panelId, maxDimension=2048)` once.

**2f. Optional annotations.** Only if the user asks. Build the list from the developer items that point at specific layers, substitute it into `assets/figma-annotate.js`, and run it with `skillNames="figma-use,figma-generate-design"`.

**Link to give the user:** `https://www.figma.com/design/<fileKey>/?node-id=<panelId with ':' → '-'>`.

## 3. Injecting placeholders

Do the substitution in code, not by retyping the script. Replace each placeholder on its assignment line:

```python
code = open('assets/figma-audit.js').read()
code = (code.replace('__TARGET_IDS__', json.dumps(["120:455"]))
            .replace('__BASE_UNIT__', '4')
            .replace('__PLATFORM__', 'ios'))          # inside quotes already

render = open('assets/figma-render-checklist.js').read()
render = render.replace('__CHECKLIST_JSON__', open('/home/claude/checklist.final.json').read())

annot = open('assets/figma-annotate.js').read()
annot = annot.replace('__ANNOTATIONS_JSON__', json.dumps(annotation_list, ensure_ascii=False))
```

Then pass the resulting string as `code`. Keep in mind:
- `use_figma` accepts at most **50,000 characters** of code. The audit script is about 24k and the renderer about 13k plus your JSON. If you get close to the limit, shorten long `detail` strings. Don't drop items.
- The scripts are self-contained, top-level-`await` bodies. Don't wrap them in a function, and don't add `figma.closePlugin()`.

## 4. Audit output field guide

| Field | Meaning |
|---|---|
| `target[]` | `id`, `name`, `type`, `w`, `h`, `layoutMode`, `devStatus` (`READY_FOR_DEV`, `COMPLETED` or null; inherited from a parent section), `explicitModes`. |
| `platform`, `baseUnit`, `minTarget` | Echo of the settings you passed. |
| `scanned`, `truncated` | Layers walked. `truncated: true` means more than 8,000 layers; split the run. |
| `findings.<key>` | `{count, examples:[{id, name, value}]}`. Problems the designer should fix. Keys: `rawFills`, `rawStrokes`, `rawGradients`, `rawEffects`, `rawRadii`, `rawSpacing`, `offScaleSpacing`, `fractionalPositions`, `fractionalSizes`, `framesWithoutAutoLayout`, `screensWithoutAutoLayout`, `groupsAsContainers`, `rawText`, `mixedTextStyles`, `mixedTextFills`, `smallText`, `fixedTextBoxes`, `defaultNames`, `hiddenLayers`, `detachedInstances`, `interactiveFramesNotComponents`, `iconsNotComponents`, `missingMainComponent`, `smallTouchTargets`, `lowContrast`. |
| `details.<key>` | `[{id, name, value}]`. Fine details for the developer section. Keys: `gradients`, `shadows`, `blurs`, `strokes` (non-inside or dashed only), `perCornerRadii`, `cornerSmoothing`, `layerOpacity`, `blendModes`, `rotations`, `masks`, `spaceBetween`, `truncation`, `textCase`, `textDecoration`, `images` (scaleMode + size), `motion`, `annotations` (existing notes). |
| `usage` | `colors` (hex, count, raw count), `distinctColors`, `nearDuplicateColors` (pairs with ΔE < 3 where at least one side is raw), `spacing`, `radii`, `type` (spec strings with counts). |
| `tokens` | The `variables` (name, type, WEB code syntax), `collections` (with mode names) and `styles` this target uses. Values come from `get_variable_defs`. |
| `components[]` | Per component used: `name`, `uses`, `variants`, `states` (variant values that look like states), `interactive` (name looks like a control), `sampleId`. |
| `contrast` | `checked` and `unverified` counts. Text over images or gradients can't be computed. |
| `siblings[]` | Top-level frames and sections on the page (name, size). Use them to spot state frames ("– empty", "– loading") and breakpoints. |
| `previous` | Data from an earlier panel for this target: `{items:[{key, status}]}`, or null. |

Things the audit can't know (component intent, composition, content stress, safe areas) come from the visual review.

## 5. Errors and gotchas

**On any `use_figma` error, check `safeToRetryWithoutCanvasRead`.**
- If it's `true`, fix the cause and retry.
- If it's `false`, read the canvas first. A half-built panel may exist: look for a page child whose name starts with `🧾 Handoff Checklist` and remove it before retrying.

| Error | Cause and fix |
|---|---|
| `Target node not found` | The node id is wrong, or the link points at a branch. Re-check the link; use the branchKey as the fileKey. |
| `Cannot write to node with unloaded font` | The renderer couldn't load fonts. It discovers fonts via `listAvailableFontsAsync`, so this usually means the file has no Inter, Roboto or Arial. Retry. The script falls back to the first available family. |
| `FILL can only be set on children of auto-layout frames` | Something was edited out of order. Re-run the unmodified renderer. |
| Panel overlaps another frame | Placement checks page-level frames only. Move it with a one-line `use_figma`: set `x` and `y` on `panelId`. |
| `no such property` | The renderer and audit guard their property access, so this means you edited a script. Narrow by `node.type` or use an `'prop' in node` check. |

**Never** call `figma.notify`, `figma.currentPage = …`, `setPluginData` or `loadAllPagesAsync`. They aren't supported in `use_figma`.

## 6. Limits

**Seats and rate limits** (Figma docs, as of October 2026):

| Seat | Calls allowed |
|---|---|
| Dev or Full, Professional plan | 200/day, 10/min |
| Dev or Full, Organization plan | 200/day, 15/min |
| Dev or Full, Enterprise plan | 600/day, 20/min |
| View or Collab | about 6/month in total |

A run is about 6 calls, so warn View or Collab users before starting.

**Write access** is needed for the panel. With view-only access, run the audit and screenshot steps, then deliver the SVG and Markdown fallback (`references/other-canvases.md`).

**Library components:** remote main components can be read, but their variants may be partially hidden. If `components[].variants` is 1 for a component that is obviously a library control, say "states not verifiable (library component)" instead of FIX.
