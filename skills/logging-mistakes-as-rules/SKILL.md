---
name: logging-mistakes-as-rules
description: Use when you or another agent made a mistake on a project (wrong file shipped, wrong assumption, missed instruction, broken rule, wasted render or print), or when the user corrects you.
---

# Logging mistakes as rules

## Overview
Own the mistake in the first line of your next message, in one sentence. Name the harm, fix it, and log it with a **rule** that would have prevented it. Logged rules are how the next session (or the next model) doesn't repeat it.

## Recipe
1. **First line:** "I used the rejected G-02 in the booklet." One sentence, no grovelling.
2. **Fix it,** and verify the fix (`cmp`, a render, a measurement).
3. **Append to `docs/MISTAKES.md`** (newest entries go where the file says):
   ```
   ## YYYY-MM-DD: <short title> (<agent>)
   - **What happened:** the wrong thing, with the evidence
   - **Harm:** time, material, a decision made on bad info, trust
   - **Rule:** a check that is concrete, testable and placed where it fires
   ```
4. **Promote repeated rules** into the project's AGENTS or CLAUDE file, or into a skill.
5. **Save it to memory** when it's about how the person wants to work (a preference), not about the code.

## What makes a good rule
| Weak | Strong |
|---|---|
| "Be careful with versions" | "Check decisions.md for the asset's accepted version; the newest folder is not it." |
| "Watch memory" | "Never `closest_point` on > 50k faces; use a KD-tree. Measure with `/usr/bin/time -l`." |
| "Check the fit" | "Every 'it fits' gets the arithmetic in the same message, or the label `assumed`." |

## Rules about the log itself
- Never delete or soften someone else's entry. Fix exact duplicates you made.
- Keep one heading format; counts and visuals depend on it.
- Read the log at the start of every session.
