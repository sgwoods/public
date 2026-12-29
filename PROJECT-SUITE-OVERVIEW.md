# Project Suite Overview

Updated: `2026-12-29`

Repo-owned portfolio coordination: 17 active summaries, comprising seven public software/publication projects, seven archives, and three private projects with approved public metadata only. Windigo is the Costa Rica rental portal, separate from Financial Planner and Woods Financial Dashboard. Public commit charts and approved working-history volume are independent lenses, never summed. Private work reports contain dates/counts only; unclassified commits are not coding hours, quality or releases. Factual release/status fields remain project-owned, while priorities and these narrative judgments require deliberate review. See PORTFOLIO-AUDIT-2026-12-26.md for verified changes, reporting coverage and next work.

This overview tracks the current repo coordination state in this checkout.
Per-project manifests remain the factual status layer; this overview is the portfolio judgment layer.

Current branch snapshot: `main`

## What This Page Is For

- Keep one durable portfolio-level mental model in the repo instead of in chat only.
- Separate factual project status from portfolio judgment, so the manifest exports can stay factual while priority and time-energy-value tradeoffs can change faster.
- Make reprioritization explicit by editing one small source file and rerendering the public and repo-readable overview surfaces.

## Update Workflow

- Update the owning project manifest or archive manifest first when factual project status changes.
- Edit this file when priority_now, likely_current_work, next_step, quality_note, or drift_note changes materially.
- Run `python3 tools/refresh_public_coordination.py` to validate the suite notes and rerender the repo overview plus homepage from the current manifests.
- Use `python3 tools/refresh_public_coordination.py --check` when you want a no-write drift check for the generated coordination surfaces.

## Time-Energy-Value Rules

- Protect already-public software and reference surfaces before starting wide new research lanes.
- Prefer publish-refresh work when local archive or documentation progress already exists but the public surface is behind; that is often the best time-energy-value move.
- Use small seeding passes for scaffolded archives instead of broad redesigns.
- Treat this overview as the place to reprioritize, and the per-project manifests as the place to state factual current status.

## Current Priority Lanes

- **Protect public surfaces** (4): Keep already-public software, docs, and dashboards trustworthy before expanding scope.
- **Publish local progress** (0): High-value, usually lower-energy work where repo docs or manifests are already ahead of the public surface.
- **Steady advance** (9): Important ongoing work that benefits from regular small batches rather than a one-off push.
- **Seed and clarify** (1): Early-stage areas where a small baseline is more valuable than broad exploration.
- **Private tracking** (3): Keep only a high-level public summary while the underlying work remains private.

## Web Entry Point

### Reference Pages

- [Repository content inventory](CONTENT-INVENTORY.md): Text, recordings, transcripts, file provenance and machine-readable source discovery across the full versioned repository.
- [Content requests and decisions](CONTENT-REQUEST-TRIAGE.md): Reviewed source gaps, ranked maintenance batches, evidence-backed resolutions and decisions needed from Steven.
- [Project suite overview](project-suite-overview.html): Portfolio map, public/private surface guide, and reprioritization layer across the full project suite.
- [Profile](steven-woods-profile.html): Compact executive profile with current links to LinkedIn, Inovia, and the open archive projects.
- [Academic ancestry](academic.html): Direct advisor lineage with links to the Mathematics Genealogy Project.
- [Patents and publications](patents-publications.html): Selected books, patents, and academic publications.

### Recovered Legacy Archives

- [Old Research Archive Recovery](Spectra/Html/index-spectra.html): Recovered entry point for the historical Spectra research site, including preserved publication, course, bibliography, reserve, and raw research-artifact archives.

### Active Project Cards

| Project | Surface Class | Visibility | Priority | Current Manifest State |
| --- | --- | --- | --- | --- |
| [Aurora Galactica](aurora-galactica.html) | Standalone repo export | Public | Protect public surfaces | 1.4.2; 1.4.2 is user-approved for production from accepted beta5, after final production gates. The deployed lane build-info.json is the authority for current identity. Expert consistency remains limited. |
| [Star Swarm](star-swarm.html) | Standalone repo / hosted build import | Public | Protect public surfaces | Build a916b29; Playable formation shooter and promptable content system; canonical architecture and roadmap remain in the source repository. |
| [Windigo Portfolio Portal](confidential-project.html) | Private project summary | Private code and data / approved public summary | Private tracking | Private development; release not verified; Reviewable property operations and reconciliation |
| [Financial Planner v0 (archived)](financial-planner.html) | Private project summary | Private code and data / approved public summary | Private tracking | v0 abandoned; private read-only archive; Woods Financial Dashboard |
| [Woods Financial Dashboard](woods-financial-dashboard.html) | Private project summary | Private code and data / approved public summary | Private tracking | Continuing project; Financial Planner v0 archived; Unified financial information, source records and explicit planning assumptions |
| [AI Dystopia Quotes](ai-dystopia-quotes.html) | Standalone repo export | Public | Steady advance | Active curation + publishing; Growing the approved canon and widening discovery |
| [AI Briefing](ai-briefing.html) | Standalone repo export | Public code and publication / private operations | Protect public surfaces | v0.2.91-beta · edition 2026-12-27 + deep dive; Beta: aggressive fact checking before email and audio, wider source coverage; podcast listing after four green weeks. |
| [Drive Auditor](drive-auditor.html) | Standalone repo export | Public code / private use on the owner's Mac | Steady advance | 0.1.027 · in use, still being built; Cleaning up public links, old addresses and other people's files in bulk, without losing access to anything by accident. |
| [PhD renovation project](phd-renovation.html) | Standalone repo export | Public | Steady advance | 1.0.0; Intake triage |
| [Masters of Mathematics renovation project](mmath-renovation.html) | Standalone repo export | Public | Protect public surfaces | 1.0.0-rc.1; Portability hardening and disciplined post-RC continuation |
| [Steven Woods Public Record Project](https://sgwoods.github.io/public/steven-woods-research.html) | Shared-public archive subproject | Public | Steady advance | Active research archive; Text-first recovery, private Riddick transcription, and verified media attribution |
| [Steven at Google Canada Archive](https://sgwoods.github.io/public/google-canada-research.html) | Shared-public archive subproject | Public | Steady advance | Seeded era archive; Expanded baseline with original-provenance interview coverage and first-party transition context |
| [Steven at Inovia Archive](https://sgwoods.github.io/public/inovia-research.html) | Shared-public archive subproject | Public | Steady advance | Seeded era archive; First-source baseline, continuity-safe restartability, and the next round of current-role and ecosystem capture |
| [Canberra / CSIRO / Knights Archive](https://sgwoods.github.io/public/canberra-research.html) | Shared-public archive subproject | Public | Seed and clarify | Scaffolded research project; CSIRO references, Knights records, and Australian local context |
| [SEI Pittsburgh Archive](https://sgwoods.github.io/public/sei-pittsburgh-research.html) | Shared-public archive subproject | Public | Steady advance | Seeded era archive; Expanded baseline with two additional SEI papers and a localized AOL bridge |
| [Quack.com Archive Project](https://sgwoods.github.io/public/quack-com.html) | Shared-public bridge archive | Public | Steady advance | Active research archive; Targeted follow-up on AOL by Phone, investor outcomes, first-party capture gaps, and preserved press |
| [Kinitos / NeoEdge Networks Archive](https://sgwoods.github.io/public/kinitos-neoedge.html) | Shared-public bridge archive | Public | Steady advance | Active research archive; Approved-source preservation floor completed; all twenty-four approved sources now have local copies, and the next pass can shift to deferred-source and corroboration follow-up |

## Project Records

### Aurora Galactica

- Surface class: Standalone repo export
- Visibility: Public
- Priority now: Protect public surfaces
- Time-energy-value: energy medium; value high; horizon short
- Current manifest state: Current release: 1.4.2. Current focus: 1.4.2 is user-approved for production from accepted beta5, after final production gates. The deployed lane build-info.json is the authority for current identity. Expert consistency remains limited.. Snapshot source date: October 24, 2026.
- Likely current work: Production and development remain separate release lanes. December 26 verification found the production build matches the exported release, while public development includes later input/HUD, formation qualification and release-contract work.
- Next step: On the owning machine, qualify the narrow-screen controls/accessibility and human-versus-automated movement contract. Reconcile the stale active-work note separately. Publish only after the source release gates; newer branch activity alone is not promotion.
- Quality: This is the strongest product-style public surface in the suite, so small inconsistencies are disproportionately expensive.
- Coordination note: Keep Aurora and Star Swarm histories, work reports and release authority separate. Approved working-volume reporting does not change production facts.
- Drift note: December 26 audit verified production/export agreement and a later source branch. Exact version and source identity are rendered from the manifest above rather than duplicated in this manual narrative.
- Public links: [Project page](aurora-galactica.html), [Dashboard](https://sgwoods.github.io/Aurora-Galactica/release-dashboard.html), [Live experience](https://sgwoods.github.io/Aurora-Galactica/), [Repository](https://github.com/sgwoods/Codex-Test1), [Open beta build](https://sgwoods.github.io/Aurora-Galactica/beta/), [Open project guide](https://sgwoods.github.io/Aurora-Galactica/project-guide.html), [Open Platinum guide](https://sgwoods.github.io/Aurora-Galactica/platinum-guide.html)

### Star Swarm

- Surface class: Standalone repo / hosted build import
- Visibility: Public
- Priority now: Protect public surfaces
- Time-energy-value: energy medium; value high; horizon short
- Current manifest state: Published build: Build a916b29. Project direction: Playable formation shooter and promptable content system; canonical architecture and roadmap remain in the source repository.. Snapshot source date: December 27, 2026.
- Likely current work: Independent game/content-platform development using Claude and Firstmate, entirely separate from Aurora. Source-owned architecture describes the tested variants, simulation, pack/editing, forge and replay tools; the hub imports the deployed build identity.
- Next step: The milestone-documentation PR merged and deployed on December 26, and Milestone 3 is recorded as complete. Next, land the licence and provenance fix for the public build, then run the footage-to-pack derivation experiment for the second Aurora claim. Do not treat unmerged work as shipped features.
- Quality: State documentation is checked by tests, and deployment is gated by CI. This audit verified build identity and CI, not exhaustive gameplay quality.
- Coordination note: Firstmate is development tooling, not a separate portfolio work series. Measure only Star Swarm's own history. Source architecture and roadmap remain authoritative; this hub does not duplicate a changing feature checklist.
- Drift note: December 26 audit verified a clean deployed build matching public main and a successful deployment/notification run. A rebuilt bundle can have a newer build time without a newer source commit.
- Public links: [Project page](star-swarm.html), [Dashboard](https://github.com/sgwoods/star-swarm/actions/workflows/ci.yml), [Live experience](https://sgwoods.github.io/star-swarm/), [Repository](https://github.com/sgwoods/star-swarm), [Canonical architecture](https://github.com/sgwoods/star-swarm/blob/main/docs/ARCHITECTURE.md), [Roadmap](https://github.com/sgwoods/star-swarm/blob/main/docs/ROADMAP.md), [Deployed build identity](https://sgwoods.github.io/star-swarm/build.json)

### Windigo Portfolio Portal

- Surface class: Private project summary
- Visibility: Private code and data / approved public summary
- Priority now: Private tracking
- Time-energy-value: energy medium; value high; horizon ongoing
- Current manifest state: Public status: Private development; release not verified. Scope: Reviewable property operations and reconciliation. Visibility: Private code and data; approved summary only; Metadata checked: December 29, 2026 at 3:48 PM; Metadata freshness: Recorded metadata check; not a live repository check; Report basis: Owner-approved export; Default-branch commit date: April 6, 2026 at 10:39 AM; Release: Not verified; no release claimed; Reported default-branch activity: 0 commits; December 2, 2026 at 12:00 AM to December 29, 2026 at 3:48 PM; Activity scope: Fixed window; includes merges and all file types; excludes other branches and local edits.
- Likely current work: Owner-facing reconciliation, evidence review, and property operations. These are scope observations, not a verified release or current runtime assessment.
- Next step: Maintain owner-approved aggregate status/work reporting on the private owner machine, then verify the active runtime and any release privately. Keep property operations separate from personal finance.
- Quality: Public boundary is explicit. Application correctness and deployment were not tested in this metadata review.
- Coordination note: Private code, records, addresses and deployment details remain excluded. Only the existing approved summary and aggregate counts/dates may cross the owner-side reporting boundary.
- Drift note: The previous October default-branch-only zero was a fixed historical window, not inactivity. Use the newly measured report's exact window and scope; local uncommitted work is separate and no release is inferred.
- Public links: [Project page](confidential-project.html)

### Financial Planner v0 (archived)

- Surface class: Private project summary
- Visibility: Private code and data / approved public summary
- Priority now: Private tracking
- Time-energy-value: energy medium; value high; horizon ongoing
- Current manifest state: Project status: v0 abandoned; private read-only archive. Successor: Woods Financial Dashboard. Visibility: Private code and data; approved summary only; Metadata checked: December 29, 2026 at 3:48 PM; Metadata freshness: Recorded metadata check; not a live repository check; Report basis: Owner-approved export; Default-branch commit date: December 29, 2026 at 2:43 PM; Release: Not verified; no release claimed; Reported default-branch activity: 2 commits; December 2, 2026 at 12:00 AM to December 29, 2026 at 3:48 PM; Activity scope: Fixed window; includes merges and all file types; excludes other branches and local edits.
- Likely current work: Historical reference only. Financial Planner v0 is abandoned and privately archived; continuing financial work belongs in Woods Financial Dashboard.
- Next step: Retain the archived historical record and direct future financial updates to Woods Financial Dashboard. Keep financial evidence private.
- Quality: High-level documentation describes structured planning and auditability. This hub review did not validate calculations or financial advice.
- Coordination note: Archived predecessor of Woods Financial Dashboard. Preserve distinct historical reporting identities; Windigo remains a separate property-operations application.
- Drift note: The October fixed-window count is historical, not a current work metric. Read the report's measured dates and scope; commit volume is not code-only work, hours, financial-data freshness or deployment.
- Public links: [Project page](financial-planner.html)

### Woods Financial Dashboard

- Surface class: Private project summary
- Visibility: Private code and data / approved public summary
- Priority now: Private tracking
- Time-energy-value: energy medium; value high; horizon ongoing
- Current manifest state: Project status: Continuing project; Financial Planner v0 archived. Scope: Unified financial information, source records and explicit planning assumptions. Visibility: Private code and data; approved summary only; Metadata checked: December 29, 2026 at 3:50 PM; Metadata freshness: Recorded metadata check; not a live repository check; Report basis: Owner-approved export; Default-branch commit date: December 29, 2026 at 3:22 PM; Release: Not verified; no release claimed; Reported default-branch activity: 166 commits; December 2, 2026 at 12:00 AM to December 29, 2026 at 3:50 PM; Activity scope: Fixed window; includes merges and all file types; excludes other branches and local edits.
- Likely current work: Continuing unified financial workspace after incorporation of useful Financial Planner records and features. Detailed financial review stays private.
- Next step: Maintain the owner-side metadata and daily-volume reporting, while the source owner privately validates reconciliation, recovery, current runtime and any release. Preserve unrelated local work; no public release is inferred.
- Quality: This is a distinct personal-finance dashboard, not the rental portal. The hub has not validated its calculations or current data.
- Coordination note: Successor to archived Financial Planner v0. Windigo remains separate; private records and source details stay outside this public hub.
- Drift note: The October default-branch date and zero-count window were stale metadata, not an absence of recent work. Refresh from a real private measurement and display all-branch volume separately from local uncommitted changes.
- Public links: [Project page](woods-financial-dashboard.html)

### AI Dystopia Quotes

- Surface class: Standalone repo export
- Visibility: Public
- Priority now: Steady advance
- Time-energy-value: energy low; value medium-high; horizon short
- Current manifest state: Current stage: Active curation + publishing. Current focus: Growing the approved canon and widening discovery. Snapshot source date: October 3, 2026.
- Evidence status: Approved corpus: 32 entries.
- Likely current work: Public main a0e7cc8 (October 4) adds cached artwork, work links, and editorial updates. The hub still represents the approved October 3 export from 3cbaf56; one source commit is ahead of the public export.
- Next step: Have the owning project review the outstanding editorial/work-link/artwork commit and its publication rights, then export the complete approved bundle if accepted. Do not advance only the manifest.
- Quality: The public page already reads cleanly and feels complete enough to trust; the main question is breadth and selection quality.
- Coordination note: Source metadata reconciled. Measure future curation value by approved additions rather than scan count.
- Drift note: December 26 public check still finds one source commit beyond the approved export. This is a review signal; approval and full publication, including asset rights, remain with the source owner.
- Public links: [Project page](ai-dystopia-quotes.html), [Repository](https://github.com/sgwoods/sci-fi-ai-dystopian-project), [Open approved JSON](data/ai-dystopia-quotes.approved.json), [Open project manifest](data/projects/ai-dystopia-quotes.json)

### AI Briefing

- Surface class: Standalone repo export
- Visibility: Public code and publication / private operations
- Priority now: Protect public surfaces
- Time-energy-value: energy medium; value high; horizon short
- Current manifest state: Current release: v0.2.91-beta · edition 2026-12-27 + deep dive. Current focus: Beta: aggressive fact checking before email and audio, wider source coverage; podcast listing after four green weeks.. Snapshot source date: December 25, 2026.
- Likely current work: Daily beta briefing, newsletter and podcast publication, aggressive fact-checking, quality tracking and bounded reader feedback. Exact release/edition/source facts are rendered from the owner-maintained manifest, not copied into this manual narrative.
- Next step: Maintain the existing release export and reviewed working-volume report as separate interfaces. Reconcile roadmap labels against shipped releases and measure sustained quality before podcast-listing or audience expansion.
- Quality: December 26 release, public tag, status page and hub identity agreed. Editorial correctness, delivery and audio quality require source quality-gate evidence; a matching export is not proof of those outcomes.
- Coordination note: Keep operational, subscriber and editorial data private. The public code mirror and private working history have different scopes and must not be summed. No release promotion follows a work-volume update.
- Drift note: The release exporter is operating. The October working-activity baseline had become stale because public refreshes cannot read private working history; only an approved owner-side aggregate report can refresh that lens.
- Public links: [Project page](ai-briefing.html), [Live experience](https://sgwoods.github.io/ai-briefing/), [Repository](https://github.com/sgwoods/news-pipeline), [Read AI Briefing](https://sgwoods.github.io/ai-briefing/), [Public code](https://github.com/sgwoods/news-pipeline), [Podcast feed](https://sgwoods.github.io/ai-briefing/podcast.xml), [Hub export handoff](AI-BRIEFING-EXPORT.md)

### Drive Auditor

- Surface class: Standalone repo export
- Visibility: Public code / private use on the owner's Mac
- Priority now: Steady advance
- Time-energy-value: energy medium; value high; horizon short
- Current manifest state: Current version: 0.1.027 · in use, still being built. Current focus: Cleaning up public links, old addresses and other people's files in bulk, without losing access to anything by accident.. Snapshot source date: December 29, 2026.
- Likely current work: Fixing Google Drive sharing with the tool while its next actions are built. The exact version and commit come from the project's own manifest.
- Next step: Add own copies of files other people own and a private checklist for closing old accounts, then matching everything inside a folder to the folder's sharing.
- Quality: Changes to Drive are tested against a stand-in for Google, never a real account. A matching export shows which code was published, not that every change has been proven on real files.
- Coordination note: Drive contents, file names, people and audit results are private and never belong in either repository. The project writes only drive-auditor.html and data/projects/drive-auditor.json here.
- Drift note: The project exports its status by hand after an approved update, so main can be ahead of this listing.
- Public links: [Project page](drive-auditor.html), [Repository](https://github.com/sgwoods/drive-auditor), [Public code](https://github.com/sgwoods/drive-auditor), [Privacy and safety](https://github.com/sgwoods/drive-auditor/blob/main/docs/PRIVACY-AND-SAFETY.md), [Roadmap](https://github.com/sgwoods/drive-auditor/blob/main/docs/ROADMAP.md)

### PhD renovation project

- Surface class: Standalone repo export
- Visibility: Public
- Priority now: Steady advance
- Time-energy-value: energy medium; value high; horizon medium
- Current manifest state: Current build line: 1.0.0. Current focus: Intake triage. Snapshot source date: October 3, 2026.
- Likely current work: Exporter metadata now uses the source commit and real export time. A new --status-only mode refreshes public status without rebuilding thesis artifacts; the release remains 1.0.0.
- Next step: Review the three pre-existing remote migration/reporting documentation commits separately, then continue intake triage.
- Quality: One of the most mature documentation and validation surfaces in the suite.
- Coordination note: Metadata fix published; the remote documentation branch remains a separate integration task.
- Drift note: Public metadata now represents clean source f5eea43. Artifact dates remain independent. The older local checkout was not altered.
- Public links: [Project page](phd-renovation.html), [Dashboard](https://sgwoods.github.io/public/phd-renovation-dashboard.html), [Repository](https://github.com/sgwoods/phd-renovation), [Open handbook](phd-renovation-handbook.html), [Open thesis PDF](phd-renovation-thesis.pdf), [Open roadmap](https://github.com/sgwoods/phd-renovation/blob/main/RENOVATION.md)

### Masters of Mathematics renovation project

- Surface class: Standalone repo export
- Visibility: Public
- Priority now: Protect public surfaces
- Time-energy-value: energy medium; value high; horizon short-medium
- Current manifest state: Current release: 1.0.0-rc.1. Current focus: Portability hardening and disciplined post-RC continuation. Snapshot source date: October 3, 2026.
- Likely current work: Exporter provenance and public runner-link reconciliation completed October 3. The exported release remains 1.0.0-rc.1.
- Next step: Continue bounded portability or benchmark work; use the updated exporter for subsequent factual status changes.
- Quality: Strong research-restoration presentation with clear public framing; still benefits from discipline more than expansion.
- Coordination note: Small publication gap closed; defer broader benchmark expansion until deliberately prioritized.
- Drift note: Public status now identifies source commit 408c933 and the live runner URL. The runner responded HTTP 200 during this pass; experiment execution was not tested.
- Public links: [Project page](mmath-renovation.html), [Dashboard](https://sgwoods.github.io/public/mmath-renovation-release-dashboard.html), [Live experience](https://abtweak-experiments-ui.vercel.app), [Repository](https://github.com/sgwoods/mmath-renovation), [Open remote experiments guide](mmath-renovation-remote-experiments.html), [Open thesis PDF](mmath-thesis.pdf), [Open roadmap](https://github.com/sgwoods/mmath-renovation/blob/main/docs/project-goal-roadmap.md)

### Steven Woods Public Record Project

- Surface class: Shared-public archive subproject
- Visibility: Public
- Priority now: Steady advance
- Time-energy-value: energy medium; value high; horizon medium
- Current manifest state: Current phase: Active research archive. Current focus: Text-first recovery, private Riddick transcription, and verified media attribution. Snapshot source date: October 27, 2026.
- Evidence status: Evidence baseline: 22 approved / 0 deferred / 0 rejected (22 total).
- Likely current work: Person-centric continuity work, baseline identity tightening, profile preservation, and keeping the source-manifest and review-ledger split deliberate.
- Next step: Review the existing private Riddick draft before producing any attributed derivative; do not duplicate transcription. Resolve source identity/edition gaps and triage current-profile review signals. LinkedIn exports and unreviewed text remain private.
- Quality: Clear role boundaries and continuity surfaces; 21 of 22 approved records now have local artifacts. New Inovia and bio.link copies are explicit public-browser transcriptions, not original page dumps.
- Coordination note: Use this as the canonical person-centric layer, not a dumping ground for company-depth material.
- Drift note: The committed archive fingerprint still matches; that is not evidence of fresh external checks or complete multimedia. Public metadata records an unreviewed private draft and source-access/identity gaps without exposing private text.
- Public links: [Project page](https://sgwoods.github.io/public/steven-woods-research.html), [Open one-page CV](steven-woods-cv.pdf), [Open work plan](steven-woods-research/WORK-PLAN.md), [Open review ledger](steven-woods-research/research/media-sources-review.md), [Open preservation register](ARCHIVE-PRESERVATION.md)

### Steven at Google Canada Archive

- Surface class: Shared-public archive subproject
- Visibility: Public
- Priority now: Steady advance
- Time-energy-value: energy low-medium; value high; horizon short
- Current manifest state: Current phase: Seeded era archive. Current focus: Expanded baseline with original-provenance interview coverage and first-party transition context. Snapshot source date: May 11, 2026.
- Evidence status: Evidence baseline: 9 approved / 0 deferred / 0 rejected (9 total).
- Likely current work: Now that the seeded baseline is public, deepen interview, media, and transition coverage in small, high-signal batches.
- Next step: Add one more interview or ecosystem source batch, then tighten the public summary only if the center of gravity changes materially.
- Quality: Now has a seeded, continuity-safe public baseline with room for deeper source density.
- Coordination note: Good candidate for steady, source-batch progress rather than another structural pass.
- Drift note: October 3 provenance repair records the archive's actual committed content and a fingerprint that excludes its own manifest. Dates retain the source history; this repair does not claim new research or completeness.
- Public links: [Project page](https://sgwoods.github.io/public/google-canada-research.html), [Open working repository](google-canada-research/), [Open work plan](google-canada-research/WORK-PLAN.md), [Open recovery audit](google-canada-research/PROJECT-STATE-AND-RECOVERY-2026-05-11.md)

### Steven at Inovia Archive

- Surface class: Shared-public archive subproject
- Visibility: Public
- Priority now: Steady advance
- Time-energy-value: energy low; value medium-high; horizon short
- Current manifest state: Current phase: Seeded era archive. Current focus: First-source baseline, continuity-safe restartability, and the next round of current-role and ecosystem capture. Snapshot source date: May 11, 2026.
- Evidence status: Evidence baseline: 3 approved / 0 deferred / 0 rejected (3 total).
- Likely current work: Seeded-baseline maintenance plus current-role, team-profile, and ecosystem appearance capture.
- Next step: Localize the current team profile and add one more public-appearance or ecosystem source batch.
- Quality: The continuity structure is in place; the main gap now is source depth rather than project setup.
- Coordination note: Best advanced through small, explicit source batches.
- Drift note: October 3 provenance repair records the archive's actual committed content and a fingerprint that excludes its own manifest. Dates retain the source history; this repair does not claim new research or completeness.
- Public links: [Project page](https://sgwoods.github.io/public/inovia-research.html), [Open working repository](inovia-research/), [Open work plan](inovia-research/WORK-PLAN.md), [Open recovery audit](inovia-research/PROJECT-STATE-AND-RECOVERY-2026-05-11.md)

### Canberra / CSIRO / Knights Archive

- Surface class: Shared-public archive subproject
- Visibility: Public
- Priority now: Seed and clarify
- Time-energy-value: energy medium; value medium; horizon short
- Current manifest state: Current phase: Scaffolded research project. Current focus: CSIRO references, Knights records, and Australian local context. Snapshot source date: March 24, 2026.
- Evidence status: Evidence baseline: no formal source records yet.
- Likely current work: Still mostly a scaffold, with the core value in establishing a first honest source baseline rather than broad research.
- Next step: Seed the first CSIRO, Canberra Knights, and local-context sources so the archive has a real evidence floor.
- Quality: Clear structure exists, but there is not yet enough source depth to treat it as active archive work in the same way as the stronger projects.
- Coordination note: Good candidate for a small, bounded seeding pass rather than a big research campaign.
- Drift note: October 3 provenance repair records the archive's actual committed content and a fingerprint that excludes its own manifest. Dates retain the source history; this repair does not claim new research or completeness.
- Public links: [Project page](https://sgwoods.github.io/public/canberra-research.html), [Open working repository](canberra-research/), [Open seed leads](canberra-research/research/seed-leads.md)

### SEI Pittsburgh Archive

- Surface class: Shared-public archive subproject
- Visibility: Public
- Priority now: Steady advance
- Time-energy-value: energy low-medium; value high; horizon short
- Current manifest state: Current phase: Seeded era archive. Current focus: Expanded baseline with two additional SEI papers and a localized AOL bridge. Snapshot source date: May 11, 2026.
- Evidence status: Evidence baseline: 12 approved / 0 deferred / 0 rejected (12 total).
- Likely current work: Seeded-baseline maintenance plus additional staff, paper, and startup-transition context around the SEI-to-Quack bridge.
- Next step: Add one more staff or transition-context batch, then refresh the summary only when the bridge story materially improves.
- Quality: Strong continuity and evidence progress, with a published baseline that now supports steady deepening.
- Coordination note: Good steady research lane now that the scaffold phase is over.
- Drift note: October 3 provenance repair records the archive's actual committed content and a fingerprint that excludes its own manifest. Dates retain the source history; this repair does not claim new research or completeness.
- Public links: [Project page](https://sgwoods.github.io/public/sei-pittsburgh-research.html), [Open working repository](sei-pittsburgh-research/), [Open work plan](sei-pittsburgh-research/WORK-PLAN.md), [Open recovery audit](sei-pittsburgh-research/PROJECT-STATE-AND-RECOVERY-2026-05-11.md)

### Quack.com Archive Project

- Surface class: Shared-public bridge archive
- Visibility: Public
- Priority now: Steady advance
- Time-energy-value: energy medium-high; value high; horizon medium
- Current manifest state: Current phase: Active research archive. Current focus: Targeted follow-up on AOL by Phone, investor outcomes, first-party capture gaps, and preserved press. Snapshot source date: October 26, 2026.
- Evidence status: Evidence baseline: 6 approved / 14 deferred / 0 rejected (20 total).
- Likely current work: Preservation and source-completeness work around AOL by Phone, investor outcomes, first-party capture gaps, and stronger preserved press.
- Next step: Keep working campaign-by-campaign, preserving fragile or first-party evidence before widening the editorial surface.
- Quality: All 6 approved records now have local content captures, with 8 local paths across all 20 records; 14 deferred leads still need evidence work. The approved-copy page metric is calculated rather than hard-coded.
- Coordination note: Treat the bridge record as compatibility, not as a second canonical home.
- Drift note: October 26 preserved both approved patent pages and the Jeromy Carriere Waterloo profile, retaining original dates and approval labels. Source commits identify committed archive content, not a new historical discovery or complete image/PDF preservation.
- Public links: [Project page](https://sgwoods.github.io/public/quack-com.html), [Open working repository](quack/), [Open work plan](quack/WORK-PLAN.md), [Open run report](quack/research/run-report.md)

### Kinitos / NeoEdge Networks Archive

- Surface class: Shared-public bridge archive
- Visibility: Public
- Priority now: Steady advance
- Time-energy-value: energy medium-high; value high; horizon medium
- Current manifest state: Current phase: Active research archive. Current focus: Approved-source preservation floor completed; all twenty-four approved sources now have local copies, and the next pass can shift to deferred-source and corroboration follow-up. Snapshot source date: October 3, 2026.
- Evidence status: Evidence baseline: 24 approved / 8 deferred / 0 rejected (32 total).
- Likely current work: The preservation branch has been integrated in 993055e after reviewing its derivatives and removing private log filenames from the public lead note. All 24 approved records have existing local artifacts.
- Next step: Resume deferred-source and public-corroboration research in bounded batches; raw private logs remain outside the repository.
- Quality: One of the strongest deep archives in the suite after Steven and Quack, with clear continuity discipline.
- Coordination note: Publication backlog closed; pursue source depth next, rather than repeating preservation setup.
- Drift note: October 3 provenance repair records the archive's actual committed content and a fingerprint that excludes its own manifest. Dates retain the source history; this repair does not claim new research or completeness.
- Public links: [Project page](https://sgwoods.github.io/public/kinitos-neoedge.html), [Open working repository](kinitos-neoedge/), [Open work plan](kinitos-neoedge/WORK-PLAN.md), [Open recovery audit](kinitos-neoedge/PROJECT-STATE-AND-RECOVERY-2026-05-03.md)
