---
name: making-process-diagrams
description: Use when asked to make a workflow, process, pipeline or "how we worked" visual for a designer's portfolio, especially one describing human and AI collaboration, or when a process folder is "all text" and needs to be visual.
---

# Making process diagrams

## Overview
A process diagram in a portfolio is the **designer's** story. Write it in their voice ("I set the brief", "I decide"), with the AI as tools inside their loop. Every step shows a **real artifact** from the project, not an icon.

## Recipe
1. **Steps as cards**, each with a real thumbnail, a number, a 2 to 4 word title and one sentence. Six steps is plenty.
2. **The designer's steps are emphasised** (heavier border or tint). The AI steps are plain.
3. **Loops are drawn**, not described. A dashed return arrow with a short caption: "If I send it back, the change goes into the numbers and the loop runs again."
4. **Real data, read at build time:** code snippets come from the real params file, and counts come from the logs by regex. Nothing is typed in.
5. **Pipelines (GIFs, renders)** show frames from the **accepted** versions, with times, captions and a short First → Current history with thumbnails and dates.
6. **Plain words.** No "seamless", "leveraging" or "robust". Say how something is made in one concrete sentence.
7. **Deliver as transparent assets** (delivering-portfolio-assets): Helvetica, one text colour.

## Review findings to pre-empt
- A faint loop arrow, so the loop doesn't read.
- Dead space in boxes, and grids that don't line up between rows.
- Version rows judged on a dark background (check on white).
- A step without a picture.
- Third-person "the designer" in the designer's own portfolio.
- Version numbering that confuses (explain that the "v03" folder is a render batch, not a third design).

## Common mistakes (all happened)
- The first draft was all text and diagrams with no thumbnails. design-critic: "should be first person, with thumbnails, AI as tools".
- The GIF info was outdated (old packet frames) until it was rebuilt from the decision log's accepted versions.
