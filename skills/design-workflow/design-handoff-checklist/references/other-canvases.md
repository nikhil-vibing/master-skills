# Other canvases and fallbacks

Use this when the design isn't in Figma or Pencil, when you only have a screenshot, or when you can't write to the file.

## Decision

| Situation | Evidence | Output |
|---|---|---|
| A canvas tool with an MCP that can read **and** write (some Penpot and Paper setups) | Read nodes and tokens with its read tools; screenshot | Build the panel with its write tools, following the layout spec in `references/pencil.md` §3 |
| Read-only access (view-only Figma seat, a viewer link, an MCP without write tools) | Audit as far as you can read | SVG panel + Markdown, delivered as files |
| Screenshot or exported PNG only | Visual review only | SVG panel + Markdown, clearly labelled visual-only |
| Framer, Sketch or a tool with no connector | Ask for a screenshot plus any exported tokens (JSON or CSS) | SVG panel + Markdown |

Check your tool list before assuming a connector is missing. If the user names a tool that has a connector in the directory but it isn't connected here, the connector-suggestion flow applies.

## Penpot and Paper

Both have had MCP servers that read the file and, depending on version, write to it.
- **Penpot** stores tokens natively and exposes boards and layers.
- **Paper** works with HTML/CSS-like layers.

Map their node properties onto the finding names in the `references/pencil.md` table and apply `references/checklist-rules.md` as usual. If you're unsure whether writes are supported, try the read path first, then ask once: "I can add the checklist as a panel in your file or give you an SVG to drop in. Which do you prefer?"

## Visual-only mode (screenshot only)

You can still produce a useful checklist, but be honest about what it covers:

- Put this in `meta`: "Visual review only. Token binding, text styles, component links and exact values not verifiable."
- **Allowed:** alignment, rhythm, inconsistent radii and shadows between similar elements, missing states (implied by the UI), contrast (only where colours are flat and readable; say "approx."), touch-target size (approx.), safe areas, content stress, composition and "feel" details that need specs.
- **Not allowed:** anything that needs the file. That includes raw vs token, detached instances, auto layout, layer names, exact hex values, and exact spacing.
- **Instead,** add one REVIEW item, `hygiene.file-access`: "Exact values, tokens and component links weren't checked." Fix: "Share the Figma or Pencil file to run the full audit."
- **Developer section:** list the fine details you can see (glass, gradients, shadows, overlaps), each with "exact value: read from the design file". Don't make up numbers.

## Delivering the fallback

```bash
python3 scripts/checklist_tool.py finalize checklist.json -o checklist.final.json
python3 scripts/checklist_tool.py svg checklist.final.json -o /mnt/user-data/outputs/handoff-checklist-<target>.svg
python3 scripts/checklist_tool.py md  checklist.final.json -o /mnt/user-data/outputs/handoff-checklist-<target>.md
```

Present both files. Tell the user, in one line, that the SVG drags straight onto a Figma, Penpot, Framer or Sketch canvas as an editable vector panel.

For a Trello card checklist, run `md --trello`. It prints one line per open item. Paste them into the "Add an item" box of a Trello checklist and Trello turns each line into its own item.
