# Wave 2 — Test report

Re-run 2026-12-23 during the master audit (this file was missing; added then).

```bash
node tools/test.mjs      # 1084 passed, 0 failed
node tools/test-dom.mjs  # DOM smoke: 40/40 apps passed, 0 failed
```

Per app, `tools/test.mjs` checks structure, accessibility markers, offline
purity (only whitelisted optional-API hosts), anonymisation, inline-JS
syntax, the app's real business-logic test (`Core.test`) and a persistence
round-trip. `tools/test-dom.mjs` loads each app against a minimal DOM stub,
runs its initial render, then simulates Export + Reset and verifies
localStorage persistence.

Note: app 28 was renamed from "StudyPlanner" to **Exam Revision Planner**
(`apps/28-exam-revision-planner.html`) during the master audit to remove a
normalised name duplicate with wave 1's "Study Planner"; ResearchNotes'
unimplemented Wikipedia-lookup claim was removed at the same time. Counts
above are after those fixes.

Not verified: real-phone human testing; optional APIs (GeoAtlas/Wikipedia,
ReadingShelf/Open Library) were not called live.
