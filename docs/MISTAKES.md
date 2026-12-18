# Mistakes made while writing these skills

## 2026-12-16: one description broke the format (Claude)
- **What happened:** running-the-design-review-gate opened its description with "Use before showing…". The skill format needs descriptions to start with "Use when", so that discovery matches on the trigger.
- **Caught by:** tools/validate.py, on the first run.
- **Rule:** run `python3 tools/validate.py` after every skill edit. It exits 1 on any failure.

## 2026-12-16: the source log had a duplicate entry (Claude)
- **What happened:** while mining the project's mistake log, I found one of my own entries written twice. That inflated the mistake count on a portfolio visual by one (fixed: it now shows 52).
- **Fix:** removed the exact duplicate and rebuilt the visual.
- **Rule:** after appending to a log, grep the new heading and expect a count of 1.

## 2026-12-16: skills not pressure-tested (open)
- **What happened:** the writing-skills method calls for baseline and with-skill subagent runs for each skill. These skills are built from logged real failures, which serve as the baseline evidence, but no fresh-agent runs were done in this session.
- **Rule:** run docs/pressure-scenarios.md before calling any discipline skill bulletproof. Log the results here.

## 2026-12-18: replaced a README image under the same file name (Claude)
- **What happened:** I swapped the single GIF for a side-by-side version but kept `approach_tap_collect.gif`. GitHub's image proxy and the browser kept showing the old GIF, so the user saw no change ("I dont see that?").
- **Fix:** renamed the file to `approach_tap_collect_3up.gif`.
- **Rule:** when replacing an image that someone has already viewed on the web (a README, a hosted page), give it a new file name. Caches key on the URL. Added to versioning-design-files.
