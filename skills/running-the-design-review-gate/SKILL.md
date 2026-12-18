---
name: running-the-design-review-gate
description: Use when about to show any render, capture, diagram, labelled image or visual document to a designer, including "quick direction checks", and when deciding whether a version counts as reviewed.
---

# Running the design review gate

## Overview
Nothing visual reaches the designer unreviewed. Three independent reviewers run **one after another**, then you make **one** fix pass, then you show it. The builder never reviews its own work.

**The letter of this rule is its spirit.** "It's only a direction check" is still visual.

## Recipe
1. **Capture with real materials**, not white clay, at the size the designer will see it.
2. **List the open findings from the last round.** Mark each one fixed (with the check) or carried open.
3. **Run three reviewers in sequence, as separate agents:**
   - `good-quality`: craft, finish, contrast, clipping.
   - `antislop`: generic or default choices, false or inflated text, jargon.
   - `design-critic`: form against the references, story, hierarchy.

   Give each one the image paths, the brief, the references and what changed. Don't give them your opinion.
4. **Fix pass, once.** Fix the craft bug and keep the requested feature. Never delete a feature the designer asked for to settle a craft complaint.
5. **Look at it yourself** on a light background, at full size.
6. **Show it.** Name what the reviewers found and what was fixed, in one line.

## A version is "reviewed" only when
all three verdicts are logged (LOG or HANDOFF quotes each one). One missing means not reviewed.

## When the gate is not needed
- Pure copies of already-approved images, with nothing added: say so.
- A rename, move or re-export at the same pixels.

## Don't over-polish
Small details (a shadow, flower density, a label nudge) get one fix pass. Then show them. The designer judges taste faster than a fourth review round.

## Red flags
| Thought | Reality |
|---|---|
| "Run the reviewers in parallel to save time" | Run them in sequence. Later passes see earlier fixes. |
| "design-critic passed, good enough" | All three, or it isn't reviewed. |
| "The reviewer is wrong, that's real geometry" | Probe the model before you dismiss a finding. |
| "Remove the gradient so the overlap goes away" | Fix the overlap and keep the gradient. |
| "Name it front_reflection, the reflection is coming" | Name renders after what they show. |

## Common mistakes (all happened)
- A version was called "complete and reviewed" without antislop. antislop then failed it on the core concept.
- Three versions were built on top of known open findings.
- A requested gradient was dropped for four rounds to dodge an overlap complaint.
- Reviewers' notes about black corner squares were waved off as "real slots". They were overlapping solids.
