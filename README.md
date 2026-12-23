# Wave 2 — Create · Learn · Work

40 free, MIT-licensed, anonymised single-file web apps. Each app is one
self-contained HTML file: no build step, no CDN, no account, no tracking.
Open `index.html` for the searchable catalogue, or open any file in `apps/`
directly from disk (`file://`) — everything works offline.

## How to use

1. Download this folder (or a single app file).
2. Open `index.html` in any modern browser and click an app.
3. Your data is stored in that browser's `localStorage` (one key per app).
   Use **Export JSON** inside each app to back up or move data; **Import**
   restores it. Clearing browser data erases local data — export first.

Every app is responsive (phone-first), keyboard accessible (visible focus,
labels, skip link, 44px touch targets), and includes sample data so the core
flow can be tried immediately.

## Optional online features (off by default, click-to-run)

Only two apps can touch the network, only when you press their lookup
button, and each degrades gracefully offline:

- **GeoAtlas** — Wikipedia API (free, no key, CORS via
  `origin=*`).
- **ReadingShelf** — Open Library search (free, no key; please keep it to
  occasional searches, ~1 request/second polite use).

Open-Meteo was evaluated and deliberately **not** bundled: its free tier is
non-commercial only, which would restrict reuse of this MIT pack. REST
Countries was skipped in favour of a built-in offline dataset.

## The 40 apps

| # | App | Category | What it does |
|---|-----|----------|--------------|
| 1 | [Inkwell Studio](apps/01-inkwell-studio.html) | Create · Writing | A novel-writing studio: chapters, daily word goals, readability and dialogue balance, chapter by chapter. |
| 2 | [ScriptForge](apps/02-scriptforge.html) | Create · Screenwriting | Write in plain text, get a formatted screenplay: scene headings, dialogue blocks, page and runtime estimates. |
| 3 | [Poetry Lab](apps/03-poetry-lab.html) | Create · Poetry | A prosody workbench: syllable counts per line, rhyme scheme detection, meter feel and form templates. |
| 4 | [PhotoForge Local](apps/04-photoforge-local.html) | Create · Photo | Edit photos entirely on your device: filters, crop ratios, rotate, resize and PNG export — nothing is uploaded. |
| 5 | [PaletteWorks](apps/05-paletteworks.html) | Create · Colour | Build colour palettes with harmony rules, WCAG contrast checks and one-click CSS / Tailwind-style exports. |
| 6 | [TypeScale](apps/06-typescale.html) | Create · Typography | Design a fluid type system: modular scale, clamp() CSS, line-height rhythm and live specimen preview. |
| 7 | [Storyboard Pro](apps/07-storyboard-pro.html) | Create · Video | Plan a video shot by shot: framing, camera moves, dialogue, durations and a printable board with total runtime. |
| 8 | [SlideSmith](apps/08-slidesmith.html) | Create · Presentation | Build a clean slide deck in the browser: layouts, speaker notes, rehearsal timer and a standalone HTML export. |
| 9 | [MindMap Atlas](apps/09-mindmap-atlas.html) | Create · Thinking | Grow ideas as a real tree: add branches, auto-layout SVG map, outline view and Markdown export. |
| 10 | [DiagramDesk](apps/10-diagramdesk.html) | Create · Diagrams | Flowcharts and process diagrams from a tiny text language, rendered as clean SVG with auto-layout. |
| 11 | [MusicTheory Lab](apps/11-musictheory-lab.html) | Create · Music | Hear and see scales, chords and progressions: a playable piano, transposition and Roman-numeral analysis. |
| 12 | [BeatGrid](apps/12-beatgrid.html) | Create · Music | A 16-step drum machine in the browser: synthesised kick, snare, hats and bass, swing, presets and pattern export. |
| 13 | [PixelSprite](apps/13-pixelsprite.html) | Create · Pixel Art | Draw sprites and icons pixel by pixel: palette, fill, mirror mode, animation frames and PNG/SVG export at any scale. |
| 14 | [LogoSketch](apps/14-logosketch.html) | Create · Branding | Sketch logo concepts fast: geometric marks, wordmarks, colourways and small-size tests — export clean SVG. |
| 15 | [ComicStrip](apps/15-comicstrip.html) | Create · Comics | Make a 3–6 panel comic: scenes, characters, speech bubbles and captions, ready to print or share as an image. |
| 16 | [RecallDeck SRS](apps/16-recalldeck-srs.html) | Learn · Memory | Flashcards with a real spaced-repetition engine (SM-2): due queue, grading, retention stats and deck import. |
| 17 | [QuizArena](apps/17-quizarena.html) | Learn · Quiz | Build and run quizzes: question bank, timed mode, instant explanations, score history and shareable quiz files. |
| 18 | [LinguaPath](apps/18-linguapath.html) | Learn · Languages | Learn phrases that stick: themed phrasebooks (FR/ES/DE/IT), listen with speech synthesis, and drill with mini-quizzes. |
| 19 | [MathLab](apps/19-mathlab.html) | Learn · Mathematics | Plot functions, solve equations step by step, and practise arithmetic with generated drills that adapt to you. |
| 20 | [GeometryStudio](apps/20-geometrystudio.html) | Learn · Geometry | See geometry move: shape explorer with live area/perimeter, triangle solver and Pythagoras visual proof. |
| 21 | [ChemBalance](apps/21-chembalance.html) | Learn · Chemistry | Molar masses, a mini periodic table and an equation balancer that shows its working — all offline. |
| 22 | [PhysicsPlayground](apps/22-physics-playground.html) | Learn · Physics | Launch projectiles, swing pendulums and drop objects — interactive simulations with the maths shown beside them. |
| 23 | [BioCell Explorer](apps/23-biocell-explorer.html) | Learn · Biology | Explore the cell interactively: labelled diagram, organelle cards, plant vs animal comparison and a self-test. |
| 24 | [GeoAtlas](apps/24-geoatlas.html) | Learn · Geography | Master world geography offline: country explorer, capital quiz, flag-colour clues and region challenges. |
| 25 | [HistoryTimeline](apps/25-historytimeline.html) | Learn · History | Build and study timelines: place events, see eras at a glance, and test yourself with ordering challenges. |
| 26 | [ReadingShelf](apps/26-readingshelf.html) | Learn · Reading | Your reading life in one shelf: track books, pages and pace, rate and review, and find your next read. |
| 27 | [ResearchNotes](apps/27-researchnotes.html) | Learn · Research | Collect sources, take structured notes and generate clean citations (APA, MLA, Chicago) without an account. |
| 28 | [Exam Revision Planner](apps/28-exam-revision-planner.html) | Learn · Study | Turn an exam date into a realistic revision plan: spaced sessions, Pomodoro focus timer and progress tracking. |
| 29 | [ExamSim](apps/29-examsim.html) | Learn · Exams | Rehearse under real conditions: timed sections, negative marking options, answer review and grade boundaries. |
| 30 | [CodePlayground](apps/30-codeplayground.html) | Learn · Code | Write HTML/CSS/JS and see it run instantly in a sandboxed preview — with console capture and starter projects. |
| 31 | [RegexLab](apps/31-regexlab.html) | Work · Developer | Test regular expressions with live match highlighting, capture groups, replacement preview and a cheat sheet. |
| 32 | [JsonStudio](apps/32-jsonstudio.html) | Work · Developer | Format, validate, explore and query JSON: tree view, path queries, statistics and diff between two documents. |
| 33 | [ResumeForge](apps/33-resumeforge.html) | Work · Career | Build a clean, ATS-friendly CV: structured sections, keyword check against a job ad, and print-perfect layout. |
| 34 | [InvoiceDesk](apps/34-invoicedesk.html) | Work · Finance | Professional invoices in minutes: line items, VAT, discounts, numbering, due dates and a print-ready document. |
| 35 | [ClientCRM Local](apps/35-clientcrm-local.html) | Work · Sales | A private CRM on your device: pipeline stages, follow-up reminders, deal values and conversion stats — no cloud. |
| 36 | [StockRoom Pro](apps/36-stockroom-pro.html) | Work · Inventory | Know what you have: SKUs, stock levels, low-stock alerts, valuation and a movement log — fully offline. |
| 37 | [MeetingRoom](apps/37-meetingroom.html) | Work · Meetings | Meetings that end with decisions: timed agenda, live notes, action items with owners, and clean minutes export. |
| 38 | [TimeLedger](apps/38-timeledger.html) | Work · Time | Track billable time by project: one-tap timer, manual entries, weekly totals and invoice-ready summaries. |
| 39 | [AccessCheck](apps/39-accesscheck.html) | Work · Accessibility | Audit any HTML for accessibility basics: headings, alt text, labels, contrast pairs and keyboard traps — locally. |
| 40 | [SeoLocal](apps/40-seolocal.html) | Work · SEO | Optimise a page before publishing: title/meta checks, keyword density, heading structure and a Google-style preview. |

## Honest limits

These are local-first tools, not cloud services: no sync, no accounts, no
multi-user collaboration, no payments. Per app:

- **Inkwell Studio** — Readability scores are English-oriented heuristics, not literary judgement. No cloud sync or co-editing: export JSON/Markdown to back up.
- **ScriptForge** — A pragmatic formatter, not industry Final Draft: no revision colours, production scheduling or .fdx interchange.
- **Poetry Lab** — Syllable counting is a heuristic (English/French approximations); elisions and silent letters can fool it. Treat counts as a guide.
- **PhotoForge Local** — Canvas editing, not RAW development: no layers, masks or non-destructive history beyond reset. Very large images are downscaled for speed.
- **PaletteWorks** — Contrast maths follows WCAG 2.x relative luminance; it does not judge taste or colour-vision simulation beyond ratios.
- **TypeScale** — Uses system font stacks so it works offline; webfont loading and optical sizing remain your production choice.
- **Storyboard Pro** — Planning tool only: it does not shoot, edit or render video, and frame sketches are described, not drawn.
- **SlideSmith** — Deliberately minimal design system (no animations/transitions library); export is HTML, not .pptx.
- **MindMap Atlas** — Tree structure only (one parent per idea) — for free-form graphs use DiagramDesk. Layout is automatic, not hand-dragged.
- **DiagramDesk** — Layered auto-layout, not freehand drawing; very wide graphs may need shorter labels. No UML sequence diagrams.
- **MusicTheory Lab** — Synthesised piano tone, not a sampled instrument; notation is note names, not engraved sheet music.
- **BeatGrid** — A groove sketchpad, not a DAW: no audio recording, mixing or song arrangement. Timing uses WebAudio scheduling.
- **PixelSprite** — Pixel editor, not a full animation suite: no layers or tweening; frames are hand-drawn.
- **LogoSketch** — A concept sketcher, not a trademark search or final brand identity; check distinctiveness before commercial use.
- **ComicStrip** — Simple flat figures and scenes by design; it is a storytelling strip maker, not an illustration suite.
- **RecallDeck SRS** — Single-device SRS (no sync); SM-2 is proven but simpler than FSRS — intervals are honest, not magic.
- **QuizArena** — Self-marked learning tool — answers live in the file, so it is not a secure exam system.
- **LinguaPath** — Phrasebook learning, not fluency: pronunciation quality depends on your device's voices; grammar is light-touch.
- **MathLab** — A learning calculator: expressions use a safe mini-parser (no arbitrary code), symbolic algebra is limited to the solvers shown.
- **GeometryStudio** — Euclidean plane geometry only; drawings are schematic, not CAD-precision.
- **ChemBalance** — 36-element subset and school-level balancing; no redox half-equations, isotopes or safety data — not a lab reference.
- **PhysicsPlayground** — Idealised physics: no air resistance or friction unless stated — great for intuition, not engineering.
- **BioCell Explorer** — School-level cell biology; diagrams are schematic and organelle list is the classic teaching set.
- **GeoAtlas** — Curated 40-country teaching set with rounded population bands — not a live statistical database. Wikipedia lookup needs internet and is optional.
- **HistoryTimeline** — Starter dates are standard textbook milestones; always cross-check contested dates with sources.
- **ReadingShelf** — Open Library is optional and online-only (free, no key; please keep searches occasional). Everything else works offline; covers are typographic, not fetched images.
- **ResearchNotes** — Citation formatting follows the common patterns of each style; always verify against your institution's guide for edge cases.
- **Exam Revision Planner** — A planner, not a tutor: it schedules your topics, it does not teach them. Keep sessions honest — tick only what you did.
- **ExamSim** — Practice conditions only — questions ship with the file, so scores measure rehearsal, not secure assessment.
- **CodePlayground** — Browser JavaScript only (no Node/packages); the sandbox blocks storage/network from preview code by design.
- **RegexLab** — JavaScript regex flavour; catastrophic-backtracking patterns can hang the tab — test on small text first.
- **JsonStudio** — JSON only (no YAML/XML); very large files (>5 MB) may feel slow in the tree view.
- **ResumeForge** — ATS check is keyword-based guidance, not a guarantee; design stays deliberately clean for parsers.
- **InvoiceDesk** — Local bookkeeping aid, not accounting software: check your country's invoice legal mentions and keep official records.
- **ClientCRM Local** — Single-user local CRM: no email integration, automation or team sharing — export JSON to back up.
- **StockRoom Pro** — Single-location stockroom; no barcode scanning or multi-warehouse sync.
- **MeetingRoom** — Facilitation aid for one device; no video, recording or shared live editing.
- **TimeLedger** — Personal time tracking; no team timesheets, approvals or payroll.
- **AccessCheck** — Static checks catch common issues only — they cannot replace keyboard/screen-reader testing with real users.
- **SeoLocal** — On-page guidance only — rankings depend on far more (links, intent, competition). No tracking or crawling.

## Development

Apps are generated from original modules in `tools/` (shared shell +
one distinct business-logic module per app):

```bash
python3 tools/build.py   # regenerate apps/, index.html, manifest.json, README.md
node tools/test.mjs      # logic/structure/offline tests (1083 checks)
node tools/test-dom.mjs  # DOM smoke: render + action + persistence, 40/40
```

## Licence

MIT. Use, copy, modify and redistribute freely, including commercially
(the optional third-party APIs keep their own terms, noted above).
