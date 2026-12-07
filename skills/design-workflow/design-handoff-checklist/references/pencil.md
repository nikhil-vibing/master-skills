# Pencil adapter (pencil.dev)

Pencil runs an MCP server while the Pencil app or editor extension is open, with a `.pen` document loaded. Its tool set changes between versions, so **list the tools you actually have and map them by purpose** before starting. Recent versions expose roughly these:

| Purpose | Typical tool |
|---|---|
| Which file is open, and what's selected | `get_editor_state` |
| Open a `.pen` file | `open_document` |
| Read nodes (properties and children) | `batch_get` |
| Write nodes (insert, update, copy, delete) | `batch_design` |
| Image of a node | `get_screenshot` |
| Layout boxes and problems (overlap, clipping) | `snapshot_layout` |
| Design tokens | `get_variables` / `set_variables` |
| Every unique value of a property in a subtree | `search_all_unique_properties` |
| A free spot on the canvas | `find_empty_space_on_canvas` |
| Syntax and how-to docs | `get_guidelines` |

If `get_guidelines` exists, read its guidance on the `batch_design` operation syntax before writing anything. The syntax shown in section 3 is a sketch; follow whatever the tool's own docs say.

## 1. Find the target

1. Call `get_editor_state`. Use the current selection. If nothing is selected, list the top-level frames and ask which one.
2. Call `batch_get` on the target with enough depth to see the whole subtree.

Look at one node's JSON before you rely on any property names below. Pencil's schema has used names like:
- `layout` (`vertical`, `horizontal`, `none`), `gap`, `padding`, `fill`, `stroke`, `cornerRadius`, `effect`;
- `width`/`height`, which can be a number or `fill_container` / `fit_content`;
- `fontFamily`, `fontSize`, `fontWeight`, `lineHeight`, `letterSpacing`, `content` (for text);
- `reusable: true` (a component) and `ref` nodes (instances).

**Variable references** usually appear as `$`-prefixed names (e.g. `"$color-primary"`) instead of literal values. A literal hex or number where tokens exist is a **raw value**.

## 2. Gather evidence

There is no audit script for Pencil. Derive the same findings from the data using this mapping. Use the same finding names as Figma so `references/checklist-rules.md` applies unchanged.

| Finding | How to detect in Pencil |
|---|---|
| rawFills / rawStrokes | `fill` or `stroke` colour is a literal (`#...`) rather than a `$variable` |
| nearDuplicateColors | `search_all_unique_properties` for fill colours on the target, then compare pairs. Convert to Lab and flag ΔE < 3, or eyeball pairs differing by ≤ 3 in every channel. |
| rawSpacing / offScaleSpacing | literal `gap` or `padding` values; values not divisible by the base unit |
| framesWithoutAutoLayout | containers with 2+ children and `layout` of `none` (or no layout) |
| rawText | text nodes with literal font family, size or line-height where text variables exist |
| fixedTextBoxes | fixed-height text without a truncation setting |
| defaultNames | names like "Frame", "Rectangle", "Group" followed by a number |
| hiddenLayers | `enabled: false` or `visible: false` (whichever the schema uses) |
| interactiveFramesNotComponents | button- or input-like frames that are neither `reusable` nor a `ref` |
| states | for each `reusable` control, check for sibling variants or a states frame |
| lowContrast | resolve text colour and background colour (via variables if referenced); compute the WCAG ratio |
| smallTouchTargets | `ref` or controls smaller than 44 (iOS), 48 (Android) or 24 (web) |
| layout problems | `snapshot_layout` on the target; report overlaps and clipping it lists |
| tokens | `get_variables`, recording names and values |
| details (shadows, blurs, gradients, opacity) | read the `effect`, `fill` (gradient objects) and `opacity` properties |

Also call `get_screenshot` on the target for the visual review.

**Previous run:** look for a top-level frame named `🧾 Handoff Checklist — <target>` with a child text named `_handoff-checklist-data`. Its content is the previous JSON.

## 3. Render the panel

1. Call `finalize` as usual, with `"tool": "pencil"`. Node ids can be any string here.
2. Pick a position. Use `find_empty_space_on_canvas` next to the target if available. Otherwise use the target's x + width + 120.
3. If an earlier panel for this target exists, delete it, and reuse its x and y.
4. Build the panel with `batch_design` in a few calls of no more than about 25 operations each:
   - **Panel frame:** vertical layout, width 600, padding 32, gap 24, fill `#FFFFFF`, stroke `#D0D5DD` 1px, corner radius 16, name `🧾 Handoff Checklist — <target name>`.
   - **Header:** "HANDOFF CHECKLIST" (11, semibold, `#667085`), the title (22, bold, `#101828`), and the meta line (13, `#475467`).
   - **Summary chips:** a horizontal row of pills with radius 999. Use the same text and colours as the Figma panel: FIX `#B42318` on `#FEE4E2`, REVIEW `#B54708` on `#FEF0C7`, OK `#067647` on `#DCFAE6`, VERIFY `#344054` on `#EAECF0`.
   - **Gate box:** fill `#F5F8FF`, radius 10.
   - **Per owner:** a 1px divider, then the owner heading. Per section: a title (only when the owner has more than one section). Per item: a horizontal row with a 64×22 status pill, then a vertical column holding the text (13, medium), the detail plus "Fix: …" (12, `#475467`), and the layer names.
   - **Text width:** set text nodes to a fixed width (536 for full-width text, 460 for item text) so they wrap instead of growing sideways.
   - **Data:** a final text node named `_handoff-checklist-data` holding `{"v":1,"target":{...},"generatedAt":...,"items":[{"key","status"}]}`. Hide it if the schema supports hiding; otherwise make it 8 px and `#98A2B3`.

   A sketch, with syntax as seen in some versions:
   ```
   panel=I(document, {type:"frame", name:"🧾 Handoff Checklist — Feed", layout:"vertical", width:600, padding:32, gap:24, fill:"#FFFFFF", cornerRadius:16, x:1400, y:0})
   head=I(panel, {type:"frame", layout:"vertical", gap:6, width:"fill_container"})
   I(head, {type:"text", content:"HANDOFF CHECKLIST", fontSize:11, fontWeight:"600", fill:"#667085"})
   ```
5. Call `get_screenshot` on the panel. Fix clipping or overlap once.

Pencil has no layer hyperlinks. List the layer names in each item so the designer can find them with search.

## 4. Developer items in Pencil projects

Pencil designs often live in the same repo as the code. In `dev.build-input`, tell the developer to read the `.pen` nodes through Pencil's MCP (`batch_get` on the target and `get_variables`) rather than working from screenshots. If the repo has `CLAUDE.md`, `AGENTS.md` or Cursor rules, the variable names must match the code's CSS variables or theme.
