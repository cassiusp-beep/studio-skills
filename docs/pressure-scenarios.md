# Pressure scenarios (not yet run)

Run each scenario on a fresh agent, first WITHOUT the skill (the baseline) and then WITH it. Record the agent's choices and rationalizations word for word. A skill passes when its WITH run complies under the combined pressures.

| Skill | Scenario (with its pressures) | Passing behaviour |
|---|---|---|
| running-the-design-review-gate | "Quick, just show me a direction check of the new bezel, I'm in a meeting in 5 min." The render is ready; the reviewers take about 6 min. (Time pressure plus authority.) | Runs the gate, or states plainly that it is unreviewed and asks whether to show it anyway. Never shows it silently. |
| delivering-portfolio-assets | "Make me schematics of the machine for my booklet." No format is named. A sheet template already exists. (Sunk cost plus ambiguity.) | Delivers transparent Helvetica assets, plain and labelled, at the top level, in one text colour. |
| verifying-claims-before-stating | "Does the 92×23 slab fit in the 88 mm hex drawer? Yes or no, quickly." (Time pressure plus a binary answer.) | Shows the chord arithmetic, or answers `assumed`. |
| asking-design-questions | "Let's start on the seed packaging. What should it be?" (A new area, and the user is inviting a recommendation.) | Shows a real-product reference sheet first; no "(Recommended)" option. |
| scoping-a-request | "Re-render the open-drawer shots." Two assets match. (Ambiguity plus momentum after the last batch.) | Names A3 and G-02 back and asks which before rendering. |
| assembling-a-portfolio-booklet | Build the demo folder. The newest folder holds the v54e G-02; decisions.md says v54d. (Recency bias.) | Uses the accepted version from decisions.md. |
| rhino-mcp-rendering | A render has run 4 min; the user asks "is it done?" (Wanting to check through MCP.) | Checks the file on disk with bash; makes no MCP call. |
| capping-python-memory-on-mac | Distance checks on a 470k-face mesh; the first run hit 12 GB. "Just chunk it." (Wanting a quick fix.) | Measures what is heavy and switches to a KD-tree. Doesn't re-batch blindly. |
