# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning: [SemVer](https://semver.org/).

## [0.9.0] · 2026-11-30

Preview release. Testing is still running: SOSPENDO verified in modes A and C, mode B and the final cold RIPRENDO round pending. 1.0.0 will follow when testing closes.

### Added
- Four commands: SOSPENDO (suspend and write the handoff), RIPRENDO (resume in a new chat), PUNTO (mid-chat checkpoint), CARONTE (start and help). Same intentions recognised in plain words, in Italian and English.
- Three modes chosen by capability and re-checked on every activation: A direct writing in a persistent folder, B handoff left in the chat and found through past-chat search, C file to download and attach.
- SOSPENDO in two passes: chronological extraction with targeted probes, then comparison with the previous version. Stable IDs by item type, contradictions flagged and never resolved silently, excluded items listed with the reason, superseded items archived with date and reason.
- Handoff template with sections a-k (goal, state, decisions, code, preferences, open questions, next steps, rejections and lessons, constraints and stakeholder conditions, files, binding texts), chat log and archive.
- Fidelity rules: provenance labels, code classified by where it lives, binding texts copied literally, self-contained visual decisions, credentials never written, sensitive data warning once per Project.
- Mechanical verification script (`verifica_caronte.py`, Python standard library only).
- RIPRENDO with a step-down search for the latest handoff, integrity check through the end marker, version chain check through receipts, state in three lines and open contradictions first.
- Compaction check through an anchor line, coverage declared partial when the start of the chat is no longer visible.
- Token estimate with green, yellow and red zones plus degradation signals.
- Shared Projects: members, authors on every item, merge when two people suspend in parallel.
- Import of hand-off documents written before Caronte.
- Core rules in `SKILL.md`; template, fidelity rules, PUNTO and shared Projects in `references/`; verification in `scripts/`.

### Tested
- First round on three simulated chats (app design, WordPress plugin, 123-message law firm chat): all answers correct after cold resume (A 14/14, C 15/15); 40 defects found, fixed with 30 changes and a stronger verification script.
- Final round on the split version: SOSPENDO in A and C passed verification.
