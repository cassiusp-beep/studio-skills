# studio-skills

<p align="center"><img src="assets/approach_tap_collect_3up.gif" width="744" alt="Three looping views of SEEDS side by side: the icon wave that draws you in, a phone tapping the centre hex, and cell 39's drawer sliding out with a seed tile"><br><sub><b>Approach</b> · <b>Tap</b> · <b>Collect</b></sub></p>

Claude Code skills learned while designing **SEEDS**, a high-fidelity design proposal from the *Design for Nature* studio at UC Berkeley (Dec 2026): a seed vending machine meant to speed up how we put nature first. You tap your phone on a mirrored hex dish, a cell slides out with a tile of native wildflower seeds, and an app guides you to sow it and watch the campus bloom.

The work ran in Rhino (through rhinomcp) with Python scripts, a review gate of AI critics, 3D-printed models and a portfolio booklet. Every skill here comes from something that actually went wrong. We logged 52 mistakes, each with the rule it added. Each skill's "Common mistakes" section names the real failure it prevents.

## Install
```bash
./install.sh            # symlinks each skill into ~/.claude/skills (it won't replace an existing real folder)
python3 tools/validate.py   # checks frontmatter, names, descriptions, size
```

## The skills

**Working with a designer**
| Skill | Use when |
|---|---|
| asking-design-questions | Asking for form, material or placement choices, or a new adjective arrives |
| scoping-a-request | A request could cover several assets, or before a batch |
| delivering-portfolio-assets | Making images for a portfolio, booklet or poster |
| running-the-design-review-gate | Before anything visual is shown |
| verifying-claims-before-stating | Stating a fit, size, version, "done", or what an image shows |
| logging-mistakes-as-rules | After any mistake or correction |

**Design**
| Skill | Use when |
|---|---|
| designing-form-from-references | Modelling or changing form, or "this doesn't look good" |
| making-process-diagrams | A workflow or "how we worked" visual |
| compositing-renders-into-photos | In-situ shots in real photos |

**Tools and pipelines**
| Skill | Use when |
|---|---|
| rhino-mcp-rendering | Rendering or scripting Rhino 8 over MCP (hangs, autosave, HDRI, mirrors) |
| rhino-hidden-line-drawings | Line drawings, sections, half render, half drawing |
| exploding-an-axonometric-in-rhino | Exploded or axonometric breakdowns |
| rendering-html-to-transparent-png | Diagrams and type as transparent PNGs (headless Chrome) |
| labelling-technical-images | Callouts and leaders (`label_lib.py`) |
| extracting-video-keyframes | The best frames from a video or GIF |
| exporting-figma-ui-screens | Key app screens from a Figma file |
| assembling-a-portfolio-booklet | A rebuildable handoff folder |
| fabricating-3d-printed-parts | STL/3MF handover (load path, stability, budget) |
| capping-python-memory-on-mac | Heavy mesh or array jobs on a laptop |
| versioning-design-files | Writing outputs, re-running generators, committing binaries |

## Testing status
These skills are written from **observed failures** (the evidence lives in each skill's "Common mistakes" section). They have passed the structural validator. They have **not** yet been tested by fresh-agent pressure runs. `docs/pressure-scenarios.md` lists the scenarios to run (one per discipline skill) before you call them bulletproof.

## Sources
Distilled from the SEEDS project's mistake log, session log and decision log. Tool code (`label_lib.py`, `post_lines_example.py`) comes from the project's scripts.

## Licence
MIT. Use them, adapt them, and send improvements back.

## The team
<p align="center"><img src="assets/team.jpg" width="640" alt="The SEEDS team at the final review, holding the seed tile, the scale figure and the printed scale model"><br><sub>Team CXP (Cassius, Xiaofan and Penny) at the Design for Nature final review, UC Berkeley MDes, with the printed seed tile, scale figure and 1:7.5 model.</sub></p>
