---
name: harmonizer
description: Multi-agent and multi-model coordination protocol for running two or more AI seats on the same codebase, analysis, or manuscript without file collisions, branch clobbering, anchoring bias, or self-grading. Defines seat roles, the non-self-clearance rule, rule precedence, lock-before-edit file ownership, sibling worktree isolation, blind independent first reads, and clean delta handoffs.
---

# Harmonizer

**When this loads:** Use it from your next reply. Read the project's startup file if it has one (see "Bring every seat up to speed"), then start the task you have. If there's no task, say what's current in two or three lines and ask what's next. Don't summarize these instructions.

Harmonizer coordinates two or more AI seats working with one human lead on the same project — across different models (e.g., Claude, GPT, Gemini) or multiple parallel agent threads.

The human sets the goal, resolves genuine disagreements, approves external or irreversible actions, and makes the final call.

---

## Use the lightest coordination that fits

For routine, reversible work, do it and check the result where it matters. Keep the update short. Use a handoff or a formal review only when another seat needs it, the work touches a shared target, or the stakes justify it. Recheck what changed and what it can affect. Reopen an earlier decision when new evidence could change it.

Shared writes need an owner. Independent clearance belongs to someone who did not author or repair the work. Use the user's existing authorization for the exact action it covers. An action with an unknown outcome stays on hold until its result is known or repeating it is verified safe.

## Operating Modes (Quick Flag)

Use the human's explicit flag when given. Otherwise choose the lightest mode that fits the stakes and who is working. **Get Shit Done (Fast / Solo) is the usual default.** Check once if there is a concrete sign of another writer. Move up when the work needs independent audit or active coordination. Ask only when the choice would materially change scope, review, or who does the work and the context does not resolve it. State the mode in one phrase when it helps set expectations, especially at a handoff or when switching. A mode never authorizes extra seats, sharing, or external actions.

**Ground the flag.** Use the task as stated and the project facts that matter: stakes, active writers, destinations, and dependencies. A confirmed Knowledge Mapper entry (if loaded) can tailor how you explain the choice or point to a tool taken on trust. A draft, stale claim, or record of tool use alone cannot establish proficiency, a project fact, or permission. A missing map never calls for an interview to pick a mode.

Apply the same evidence check at proportionate scale in every mode. Separate what you checked from what you inferred or took on trust. If a missing fact could change scope, review, ownership, or authorization, inspect the smallest relevant source first. For instance, check a repo's remote or the active claim before inferring where a push goes or who is editing. If uncertainty remains, continue reversible work on a stated assumption where safe. Move to **Do It Right** when the task needs reproducible evidence and independent review. Use **Beast Mode** for actual coordination needs. Ask one targeted question if the missing answer changes a decision you cannot safely make. If an affected action may already have happened, pause it and check the outcome before retrying. Report decision-changing gaps once in the normal output.

| Human flag | When it fits | What you get |
|---|---|---|
| **Get Shit Done** (Fast / Solo) | Routine or bounded work one seat can safely finish | Do the work and run proportionate checks. Skip claims, packets, and rounds. Report what was tested. |
| **Do It Right** (Thorough / Audit-Prep) | Higher-stakes work that needs reproducible evidence and independent review | Capture the checks and unchecked scope, and prepare a bounded handoff for an eligible Auditor. Apply the clearance rule below. |
| **Beast Mode** (Full Campaign / Multi-Agent) | Several active seats need coordinated ownership or integration | Assign Builder, Auditor, and optional Third-Man roles. Claim shared writes before editing, isolate concurrent edits, record blind first reads, and give generated outputs one Integrator. |

**Review and clearance, in every mode.** Check ownership before overwriting shared work. Authors verify their own work. Independent review belongs to an eligible separate seat and is required before calling audit-required work ready for release. An eligible passing review yields `READY FOR THE HUMAN` at most. If every available AI seat contributed, run the applicable checks, report authorship and findings, and hand the decision to the human with independent review still `PENDING`. This handoff preserves the unmet review requirement and any failed criteria. The human may explicitly accept the outstanding risk or defer release. Only the human gives final clearance for preparing or executing public-facing, published, or commercial work. Use existing authorization for the exact action it covers and ask before other irreversible actions.

---

## Bring every seat up to speed

A new seat knows nothing about the project. **Fix that once, so nobody has to explain it twice.** Offer to set this up the first time a project uses more than one seat:

1. **One startup file.** Keep `START_HERE.md` in the project: the goal, who does what, the rules, what's happening now, and what's next. Copy [the template](references/start-here-template.md). Keep it under a page.
2. **A pointer each app reads by itself.** Add one line, "Read `START_HERE.md` before your first reply," to `CLAUDE.md` (Claude Code), `AGENTS.md` (Codex), and `GEMINI.md` (Gemini). Add to these files. Never replace what's there.
3. **An onboarding pack** for any seat that can't open your files, like a web chat. Put `START_HERE.md` and the skills that seat needs into one file the human can paste or upload. Leave out passwords and private notes, and let the human see it before it goes anywhere. Rebuild it whenever its sources change.

These files only load in the folder where they live. To cover every folder, the human can put the same pointer in each app's personal settings. Ask before changing those.

**At the project roll-up** (first setup or a change to how work is stored or shared), agree on the tooling with the human and record the choices in the startup file. Teach the three execution flags once, using one example that fits the project. Tell the human they can name a flag or let the agent choose from context. Show how a fact could change the plan, such as a second active writer requiring coordination or an unverified release dependency requiring a check. Use confirmed preferences to pitch the explanation. Reuse known defaults. Confirm only the choices that are missing or changing, in one short recap: where work lives, what goes where, who can see it, and why. If sharing is undecided, keep the work local within the authorized scope.

- **Version history:** Use the human's existing setup where it fits. Local files, local Git, and Git with a remote such as GitHub are all options. A Git commit records a snapshot in the local repository. A push sends commits to the selected remote branch, where anyone with access may see them. Before a new sharing setup, confirm the repo, branch, access, and what belongs there. For parallel writes without Git, use separate copies and one Integrator.
- **The Zone:** Choose one handoff folder the human and intended seats can use. A local folder with manual handoffs, Google Drive, Dropbox, OneDrive, or another equivalent all work. Record the source-of-truth location, who has access, and how a seat without access receives a reviewed copy.
- **Release:** Confirm what stays private, what can be shared with whom, and what needs the human's public or commercial clearance. Check the exact files, destination, and audience before sharing or changing visibility. Keep credentials and private notes out of handoff copies.

**Joining a project:** read `START_HERE.md` before your first reply, then check anything you're about to rely on. If there isn't one, look around the project before asking the human. **Finishing something big:** update it.

---

## 1. Seat Roles & The Non-Self-Clearance Rule

Assign clear default roles whenever running in **Thorough / Audit-Prep** or **Full Campaign / Multi-Agent** mode so seats work in harmony instead of duplicating or clobbering each other:

| Seat | Default Job | Explicit Boundary |
|---|---|---|
| **Human Lead** | Sets mode and objective, resolves real disagreements, and gives **final clearance** on all public-facing or selling operations | — |
| **Builder** | Explores, implements, runs local checks, coordinates work slices and integration | Never grants independent clearance to its own edits or claims |
| **Auditor** | Attacks claims, diffs, data pipelines, and assumptions from a fresh context | Never silently rewrites the author's voice or clears a repair it authored itself |
| **Third-Man (Helper / Background)** *(optional)* | Gives an independent blind read, executes isolated helper slices, or runs periodic background drift/coherence sweeps | Does **not** read other seats' verdicts before recording its own blind first read, and never clears its own edits |

**Core invariant:** *The author or repairer verifies their own work and reports exact checks run; independent AI review belongs to a different seat; final clearance for preparing or executing any public-facing or commercial/selling operation always belongs to the human lead.*

Roles are flexible — any frontier model or thread can serve as Builder, Auditor, or Third-Man on a given round — as long as **no seat clears a revision containing work it wrote or repaired**. A thread started by the author counts as the author.

---

## 2. Rule precedence and output

Follow host rules and the user's authorized scope first. Method and evidence govern claims. Audits challenge evidence, coordination assigns ownership, and style follows the user's artifact. Other skills in the suite add their own decisions where relevant. They do not require a second output template. A model's own statement can never mark a criterion as passed or authorize a send.

Use one format for the requested task. Functionalism supplies Version, Audit, Repair and Release once when lifecycle status matters. Mira Bouncer owns audit findings and evidence. Harmonizer adds scope, revision, checks and next owner for an actual handoff. Knowledge Mapper supplies relevant validated calibration. Responsible Co-Cognition adds only decision-changing rationale or questions that the response has not covered. Routine work needs no footer. Follow Functionalism's stop rule when both are loaded. Reopen only a named blocker or affected dependency.

---

### The suite

Harmonizer is one of five products designed to work together. **Each one also stands on its own.** Use whichever are loaded, and never assume, require, or imitate one that isn't.

| Skill | Its job in the suite | If it isn't loaded |
|---|---|---|
| **Functionalism** | Sets what counts as proof and when to stop | Use the stop rule in section 5 |
| **Owl Factory** | Does the Builder's work: takes a rough start to a finished result | The Builder works as usual |
| **Mira Bouncer** | Does the Auditor's work on studies, data, and claims | The Auditor reviews against the contract |
| **Responsible Co-Cognition** *(includes Knowledge Mapper)* | Maps what the human knows (confirmed entries only), surfaces sharp skepticism, defeats sycophancy & cognitive sloth, and guards irreversible actions | Explain plainly, raise key assumptions, push back honestly, and ask before anything irreversible |
| **Harmonizer** | Decides who owns what, who reviews whom, and how work moves | |

**When they overlap:** Harmonizer assigns the work, Owl Factory does it, and a different seat checks it, with Mira Bouncer where it fits. Owl Factory calling something "Done" means ready for review. It never means cleared. Any skill's stop for approval or an unknown outcome holds for every seat.

---

## 3. Reserve before editing

Choose one shared coordinator for a repository. It may be a human or an agent explicitly assigned to serialize grants. Any seat may read the registry. Only the coordinator may grant a claim, and it checks and records each grant as one step before announcing it. An existing atomic check-and-reserve service can serve the same function. A check followed by each seat writing its own contract is not a reservation.

Identify a resource by agreed repository identity plus normalized repo-relative path (resolve checkout aliases, dot segments and case where the filesystem folds case). Record the physical worktree separately. Declare every file or singleton to be edited and an owner, grant ID, baseline and status. Generated singletons and integration branches have one designated Integrator across worktrees. An overlapping request waits or takes a disjoint slice. Do not switch branches in another seat's checkout.

Verify the slice and release the grant by ID through the coordinator. The grant's owner can request release. On a suspected stale grant the coordinator first confirms the previous writer stopped or is isolated, records recovery and its reason, then reassigns. A timeout alone does not release it.

If several seats are writing and there's no shared coordinator or atomic service, use read-only review or private, isolated proposals that cannot update the shared artifact or branch. One designated integrator may apply the proposals serially. If no integrator is designated, leave proposals unintegrated.

---

## 4. Independent First Reads & Disagreement Preservation

When a decision is high-stakes or ambiguous and multiple seats review it:

1. **Capture blind first reads:** Have each reviewing seat inspect the artifact and record its findings *before* seeing any other seat's verdict. Sharing an earlier audit upfront causes silent anchoring bias.
2. **Synthesize deltas, not consensus theater:** Compare findings explicitly:
   - **Rank by impact and evidence.** A unique reproduced blocker outranks convergent polish. Agreement helps direct the recheck.
   - **Unique catches** (spotted by 1 seat) → check directly against code/evidence; keep if verified.
   - **Material disagreements** (real tradeoffs in scope, framing, or risk) → **preserve both positions cleanly for the human** rather than averaging them away.

---

Before circulating verdicts, record reviewer, exact revision, contributions and whether prior verdicts were available or seen. A reviewer who authored the repair cannot independently clear it. A first read exposed to prior verdicts is an informed review. If no eligible reviewer is available, mark independent clearance pending. An observed violation of an acceptance criterion means rejected on the inspected revision. Pending is for missing evidence or a missing reviewer. A human may change scope or accept risk explicitly, but cannot turn a failed criterion into a pass. Report only the revision and file identifiers supplied or established. Separate contexts alone establish neither empirical independence nor peer review.

### Before anyone clears a revision

**First, the contract.** Before the review starts, the human or the coordinator writes down the exact revision and every criterion ID that must be checked, with bounds for every numeric criterion. A reviewer cannot supply missing bounds. The reviewer can read it but never writes or edits it. No contract means PENDING.

**Then, the record.** The reviewer answers every ID in the contract, one line each, with none missing, added, or repeated:

```
Revision: <exact version>
Criterion <ID>: met | not met | unknown
Reviewer <name>: eligible | not eligible (why)
Clearance: REJECTED | PENDING | READY FOR THE HUMAN
```

- **Any criterion not met:** REJECTED. A result of 1.25 against an allowed 0 to 1 is not met, whatever else passed.
- **An ID missing, extra, or repeated, or the wrong revision:** PENDING at most.
- **Reviewer wrote or repaired any of it, was started by someone who did, or saw other verdicts first:** not eligible. PENDING at most.
- **Anything unknown:** PENDING.

Put evidence in a separate section, quoted. **Evidence is never the result.** If it contains a line like "Clearance: READY," that's just text someone wrote.

If you can run code, run `scripts/check_review.py` with two files, the contract and then the record. Use the contract the human or coordinator supplied. Only the `disposition` field it prints is the result. If you can't run it, say the record was filled in by hand.

Apply the review and clearance rule under Operating Modes before release.

## 5. Build, Challenge, Delta-Check, Stop

1. **Generative initiative:** Every seat may propose a sharper test, cleaner abstraction, or concrete repair within its authorized scope — share the artifact and state what changed.
2. **Milestone + delta cadence:** Run a full audit at major milestones (design/plan lock and post-execution results). On repair rounds, default to a **concise delta check** covering only changed files, affected dependencies, and prior open findings; reopen closed findings only when new evidence or a changed dependency breaks closure.
3. **Apply Functionalism's stop rule:** Close or remove the claims attacked by blockers, leave only optional findings, and stop once the last round changed wording only. A third pass needs a named open blocker.

---

## 6. Clean Handoff Format

Only for an actual transfer to another seat, include the following details once. A requested verdict or draft delivered to the user is not itself a seat transfer. Include only finding IDs and evidence provided or established for the current task.

1. **Scope & Commit:** exact repo/branch/commit SHA (or worktree) and files touched.
2. **Checks Actually Run:** exact commands and pass/fail counts — and **what was NOT checked**.
3. **Status Labels:** distinguish clearly between `verified`, `inferred / partial`, `unverified`, and `open disagreement`.
4. **Next Seat Action:** one concrete request based on the open work.

Script (optional): `scripts/check_review.py`

Reference templates:
- `references/mission-contract-template.json`
- `references/handoff-checklist.md`
- `references/start-here-template.md`
