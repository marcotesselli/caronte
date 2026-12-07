# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning: [SemVer](https://semver.org/).

## [1.0.1] · 2026-12-07

Documentation only. The skill is unchanged.

### Added
- README (EN and IT): new "On Claude Code" section, explaining what Claude Code already covers (CLAUDE.md, automatic memory, `--resume`, compaction) and what Caronte adds on top.
- README (EN and IT): Usage step for Claude Code (new session in the same folder, or `/clear`).

## [1.0.0] · 2026-11-30

First stable release, after the final testing round: correct answers after cold resume A 14/14, B 15/15, C 15/15, verification OK in all three modes.

### Changed
- Verification script: checks header fields, same version in header and end marker, "derives from" consistent with the previous version. Recognises more credential patterns and never prints lines containing credentials. New `--chat` option flags colours, sizes, contrast ratios, links, file names and quotes from the chat missing in the handoff; new `--codice` option compares recomposed code with the sandbox file. Separate counts of live, archived and excluded items.
- SOSPENDO: one numbered question with at most 7 points by priority (contradictions, new questions, steps to confirm). New contradiction type: a stakeholder changing position, with the "waiting for" option. Classification rules for noise, duplicates and credentials placeholders. New observations brought as questions, never fixed silently. Fixed order of the delivery message; long handoffs split in parts in mode B. States for the Project instructions line: not yet, proposed, added, refused.
- RIPRENDO: declares source and version read, runs the script when possible, checks the chain in mode A too when search is available, ignores copies in `caronte_versioni/`, proceeds without search with state "current unless a newer version exists". Already imported non-Caronte documents are ignored.
- Formal or informal register kept as in the chat.
- Examples regenerated for all three modes.

### Not verified in real use
- Whether claude.ai chat search returns the whole handoff or an excerpt (covered: the skill asks for the backup file).
- Uploading the file from the iPhone app.
- Simultaneous suspends by several people in the same Project.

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
