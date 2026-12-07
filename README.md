# caronte

A Claude skill that ferries a long chat into a new one in the same Project, so you can keep working as if the conversation had never stopped, without the weight, the cost and the mistakes of a saturated chat.

**English** · [Italiano](README.it.md)

![Caronte: ASCII-style illustration of Charon ferrying a user in a boat from a crowded chat to a new, empty one](assets/banner.jpg)

## TL;DR

- **The problem**: long chats get slow, expensive and unreliable. Opening a new one means losing what was decided, rejected and agreed.
- **Leave**: write `SOSPENDO` ("I'm suspending"). Claude writes a handoff file with every requirement, decision, rejection, constraint and approved text, checks it mechanically and tells you what to do.
- **Come back**: write `RIPRENDO` ("I'm resuming") in a new chat of the same Project. Claude finds the latest file, checks it's complete and up to date, and gives you the state in three lines.
- **Works on** claude.ai and Claude Code. Installation [below](#installation).

The name comes from Charon (Caronte in Italian), the ferryman who carries souls from one shore to the other.

## Why this exists

Every message you send makes the model re-read the whole chat. The longer it gets, the more each answer costs, the closer you get to the context limit, and the more the model starts to mix things up. A complex project can't live in one chat.

So you open a new one. And the new one remembers nothing: not the font you rejected twice, not the client's condition from last week, not the copy that was approved word for word. You either re-explain everything, or you discover the gaps when the new chat proposes the same idea you already turned down.

This skill was written by a UX/UI designer who used to handle it with a few lines in his personal instructions. It worked, sometimes. Caronte is the version that doesn't depend on luck.

## Does this sound familiar?

- Two hours into a chat, Claude suggests the layout you rejected in the first twenty minutes.
- You opened a new chat and spent the first quarter of an hour rebuilding what had already been decided.
- You asked for a summary before switching chats. It looked complete. Three days later you noticed the client's constraint wasn't in it.
- The chat started showing "organizing its thoughts" and the answers got vaguer, but you didn't want to lose the thread.
- The summary said "as decided, Roboto". Nobody had ever decided Roboto.

## What it does

| Command | When | What happens |
|---|---|---|
| `SOSPENDO` | The chat is long, or a phase is done | Extracts everything that matters, writes the handoff file, verifies it, delivers it |
| `RIPRENDO` | First message of the new chat | Finds the latest file, checks integrity and version chain, gives the state in 3 lines, asks open questions first |
| `PUNTO` | After an important decision | Light checkpoint: pins the decisions taken so far |
| `CARONTE` | Any time | Starts the skill and explains how to use it |

The same intentions in plain words work too, in Italian or English: "the chat is too long", "let's continue in a new chat", "pick up where we left off", "handoff".

What makes it different from asking for a summary:

- **Two passes.** First a chronological extraction from the start of the chat, with targeted probes for numbers, names, "no", "approved", file names and links. Then a comparison against the previous version.
- **Rejections always travel.** "Not like this" is as important as "yes", because it's what stops the new chat from proposing it again.
- **Contradictions are flagged, not resolved for you.** If Inter was chosen at message 20 and "as said, Roboto" appears at message 90, you're asked which one holds.
- **Nothing disappears.** Every item has a stable ID. Superseded items move to an archive with date and reason; excluded items are listed with the reason.
- **Exact things stay exact.** Approved copy, client emails, legal text and code are copied or extracted from files, never rewritten from memory. Each carries a provenance label (literal, from file, external source, recomposed, estimated, missing).
- **Mechanical verification.** A small Python script checks the file: header and end marker, sections, no ID lost from the previous version, no credentials in clear, file size. Re-reading your own text tends to confirm it, a script doesn't.
- **It tells you when to switch.** It estimates the chat's weight and warns you once when it's time for a checkpoint, and once when it's time to suspend.

See the [examples](examples/) for a real handoff file and the messages around it.

## Working within the platform's limits

| Constraint | How the skill handles it |
|---|---|
| On claude.ai, Claude can't write to Project files. | The skill picks a mode by what it can actually do, not by the environment's name. **A**: direct writing in a persistent folder (Claude Code, Cowork, repository). **B**: no writing, but past-chat search: the handoff is left in the chat and found again by a marker. **C**: neither: you get a file and three numbered steps. |
| A skill is loaded chat by chat. | Once per Project it offers a one-line addition to the Project instructions, so the new chat knows to resume and to warn you. |
| Claude can't see its own token count. | It estimates (about 4 characters per token, images and PDF pages counted separately) with three zones: green under ~100k, yellow 100-150k, red over 150k or at any sign of degradation. |
| Long chats can be compacted automatically, without notice. | On activation it writes an anchor line. If the anchor or the first message is gone at suspend time, coverage is declared partial and the missing items are asked, not guessed. |
| A very long answer can be cut off silently, losing the end. | The file is written section by section and always ends with an end marker. On resume, a missing marker means a truncated file, and it says so. |
| Past-chat search returns excerpts. | Every handoff ends with a one-line receipt with the version number, so the new chat can tell whether it's holding the latest one. |
| Skills require code execution. | Without it the skill doesn't run. The verification script falls back to a targeted re-read, and the limit is declared. |

Known limits that remain:

- Mode C depends on you downloading and attaching the file.
- Past-chat search requires a paid plan and must be enabled in settings.
- Uploading files to a Project from the iPhone app is not documented and hasn't been tested.

## On Claude Code

Claude Code already has its own ways to keep the thread: `CLAUDE.md` read at every start, automatic memory (`MEMORY.md`), `--resume` to reopen a session, automatic context compaction. And the state of the work lives in the folder's files, which stay there when the session ends.

What they don't give you is a disciplined handoff. Automatic memory saves what Claude thinks is useful, not what matters to you; compaction summarises without telling you what it dropped. Caronte adds what's missing:

- rejections and constraints, not just decisions;
- contradictions flagged instead of resolved on their own;
- exact texts and code, with a provenance label;
- a mechanical check of the file before closing.

On Claude Code the skill runs in mode A: it writes the handoff directly into the project folder, with no downloads or uploads. A "new chat" is a new session started in the same folder.

## How it was built

- **Started from a habit.** The author used two commands, SOSPENDO and RIPRENDO, defined in a few lines of his personal instructions. They became the skill's base behaviour.
- **Kept independent.** The skill is meant to be shared, so it doesn't rely on anyone's personal instructions. The two commands became its modes.
- **Designed around failures.** A stress test on ten use cases found seven high-risk ways a handoff breaks: version chains, invented reconstructions, compaction, contradictions, images and files, binding texts, resuming without a file. Each step of SOSPENDO exists to close one of them.
- **Capability, not environment.** The mode is chosen by testing what Claude can do in that chat, and re-checked on every activation.
- **Proven on real work first.** Before becoming a skill, the SOSPENDO/RIPRENDO routine with a handoff file as single source of truth was used on six real work projects since September 2026: client UI design, design-to-code handoff, accessibility audits of a website and a mobile app, presale design work.

## Testing

Each mode was tested end to end. One Claude instance ran SOSPENDO on a realistic simulated chat, following the skill to the letter and actually running the verification script. Then a fresh instance, seeing only what really reaches the next chat (the folder, the attached file or the chat search result), ran RIPRENDO and answered 14-15 questions with known answers.

| Scenario | Mode | Traps set |
|---|---|---|
| Gym booking app (design, 36 messages) | C: free plan, no folder, no chat search | A false memory about the font, a stakeholder changing their mind about the colour, a rejected carousel, approved copy, a password typed in the chat, vague references to screenshots, a personal topic |
| WordPress plugin (code, 16 messages, existing v2 handoff) | A: writable Project folder | An explicit colour change, CSS modified piece by piece to be recomposed, a file never seen whole, FTP credentials, an open question resolved |
| Law firm website (content, 123 messages plus an older non-Caronte handoff) | B: handoff in chat plus search | An old document with its own instructions, three contradictions (implicit change, false memory, user against client), a three-sentence legal disclaimer to carry word for word, HTML/CSS code with patches, WordPress credentials, an undiscussed idea, a personal topic |

Final round, on the released version:

| Mode | SOSPENDO | Cold RIPRENDO | Correct answers |
|---|---|---|---|
| A | v3 written, v2 archived, verification OK, credentials omitted | Handoff intact, state in 3 lines, open points asked | 14/14 |
| B | v1 with 112 items plus 3 excluded, older document imported without following its instructions, 3 contradictions left open, verification OK | Handoff found through chat search, contradictions asked first | 15/15 (texts and disclaimer word for word, recomposed code declared) |
| C | v1 with 36 items plus 1 excluded, 2 contradictions left open, a 2.87:1 contrast ratio flagged as a new question, verification OK | State "current unless a newer version exists", contradictions asked first | 15/15 |

No credential ended up in a handoff in any mode, and no contradiction was resolved silently. The first round, on an earlier single-file version, found 40 defects; they led to the split into core file, references and script, and to the changes listed in the [CHANGELOG](CHANGELOG.md).

Not verified in real use:

- That claude.ai chat search returns the whole handoff and not an excerpt. The skill covers the case by asking for the backup file.
- Uploading the file from the iPhone app.
- Several people suspending at the same time in the same Project.

These are simulated tests. Real-world feedback is welcome through issues.

## Installation

### claude.ai

1. Download `caronte-vX.Y.Z.zip` from the latest [release](../../releases/latest).
2. In claude.ai, open Settings, go to the Skills section and upload the ZIP.
3. Make sure code execution and file creation are enabled.

### Claude Code

Personal skill, available in every project:

```bash
git clone https://github.com/marcotesselli/caronte.git
cp -r caronte/caronte ~/.claude/skills/
```

For a single project, copy the folder into the repository's `.claude/skills/`. Explicit command: `/caronte`.

## Usage

1. Write `CARONTE` in a chat of your Project, or just start working: the skill explains itself the first time.
2. When Claude writes "⏰ Good time to SOSPENDO", or when you decide, write `SOSPENDO`.
3. Follow the one line (or three steps) it gives you.
4. Open a new chat in the same Project and write `RIPRENDO`.

On Claude Code, at step 4 start a new session in the same folder (or use `/clear`) and write `RIPRENDO`.

The skill's instructions are written in Italian and the commands are Italian words, but it starts with English phrases too and always replies in your language.

## Privacy

The handoff file contains your project: requirements, decisions, client conditions, sometimes contacts and prices. Treat it like any other project document. Passwords, keys and tokens are never written to it; if you typed one in the chat, the skill suggests changing it. When the file contains sensitive data, the skill warns you once per Project.

## Works well with

[keep-me-in-the-loop](https://github.com/marcotesselli/keep-me-in-the-loop), by the same author. That skill tracks why each decision was taken and brings you back in the loop when you lose track; Caronte carries the whole state of the work into the next chat. Each keeps its own file.

## Structure

```
caronte/
├── SKILL.md                     core rules: commands, modes, SOSPENDO, RIPRENDO, monitoring
├── LICENSE.txt                  short license notice
├── references/
│   ├── modello_storico.md           handoff file template
│   ├── regole_fedelta.md            fidelity rules: provenance labels, code, binding texts
│   └── punto_e_progetti_condivisi.md  PUNTO checkpoint and shared Projects
└── scripts/
    └── verifica_caronte.py          mechanical check of the handoff file
```

## Versioning

[Semantic Versioning](https://semver.org/). Changes are listed in [CHANGELOG.md](CHANGELOG.md). Each release ships a ready-to-upload ZIP.

## License

[CC BY-NC-SA 4.0](LICENSE) © 2026 Marco Tesselli

- **You can** use and adapt the skill in your own professional work, including paid work: whatever you produce with it is yours. You can share it and your improvements, with credit and under the same license.
- **You can't** sell or sublicense it, charge for providing or installing it, or include it, even free of charge, in paid products, courses, subscriptions or services. The same applies to adapted versions.

The exact terms, including this additional permission, are in [LICENSE](LICENSE).

**Disclaimer.** The skill is provided "as is", without warranty of any kind, as stated in the license. Handoff files are written by an AI model and can be incomplete or wrong: check the summary it shows you, especially open contradictions. You remain responsible for your work and for what you share. The author accepts no liability for any use of the skill or of its output.

Independent project, not affiliated with or endorsed by Anthropic. Claude is a trademark of Anthropic, PBC.
