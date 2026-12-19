---
name: soul-repo-init
description: "Use when the user asks to read, initialize, audit, or restore an agent soul/backup repository (SOUL.md, memories, skills, sync/restore scripts), or says 读 soul, init soul, 灵魂仓库, or agent 备份仓. Skip for editing a single persona line the user dictates verbatim."
license: MIT
metadata:
  version: "1.0.0"
  author: w1nterdec
---

# Soul repo init

Read and initialize an agent's soul/backup repository: locate it, map its structure read-only, diagnose what the SOUL is missing, and prepare an upgrade draft — without reading personal archives, inventing a persona, or overwriting the remote unasked.

## When to use this

- The user points at a soul repo (e.g. a `*-soul` backup repo) and asks to read it, init it, check whether the agent is still alive, or prepare a restore/migration.
- A second agent (executor, companion, backup) keeps its identity, memories, and skills in a versioned repo and the copies have drifted.
- Skip this when the user dictates exact persona wording — just apply it.

## Inputs and outputs

- Input: repo location if known (owner/name, local path, or "find it"), the agent's role, and the user's authorization scope.
- Output: an INIT report (structure, last-sync state, diagnosed gaps), a SOUL upgrade draft kept separate from the live SOUL, and a confirmation checklist. Nothing is pushed to the remote until the user approves the draft.

## Step 1: Locate the repo

- Search the user's GitHub account for soul/backup names and check the local workspace for an existing clone before assuming either.
- Note visibility (soul repos are usually private), default branch, and whether a local copy exists. If neither exists, stop and report — do not create a soul repo unasked; creating one is the user's call.
- Record the last commit date and message. In a backup repo this is a health signal: daily auto-backup that stopped days ago, or a "final sync before releasing the server" message, means the agent's runtime state is unconfirmed — say so plainly instead of assuming it is running.

## Step 2: Map structure read-only

- List the top-level layout and read only the structural files: `SOUL.md`, `README`, `RESTORE.md`, sync/restore/check scripts, and directory names.
- Personal archive directories (`memories/`, `personal/`, `chat-archive/` or equivalents) are confirmed to exist, never read for content during init. The user asked for structure, not a diary review.
- Check `config/` is desensitized. If real credentials, tokens, or API keys appear in the repo, stop, flag it as the top finding, and do not copy them anywhere.
- Note the repo's own `skills/` library: what categories exist, whether entries are symlinks or curator-managed, and whether it is connected to any shared/public skills library.

## Step 3: Diagnose the SOUL

Check the live SOUL against what an operating agent actually needs, and report gaps as findings, not edits:

- Identity: who the agent is, whose it is, what role it plays (executor, reviewer, companion).
- Division of labor: if multiple agents exist, who diagnoses, who executes, how handoffs are packaged.
- Working discipline: the user's actual workflow (e.g. closed-loop iteration rounds, debate, supervision) — present or absent?
- Direction: the outlook/vision line the agent should optimize toward, not just current tasks.
- Safety lines: credentials never enter the repo, keys are entered by the user in a terminal, destructive actions need confirmation.
- Size sanity: a SOUL of a few hundred bytes of generic tone ("be direct, be helpful") is a placeholder, not an operating identity — name it as such.

## Step 4: Prepare INIT report and SOUL draft

- Write `INIT.md` locally: current state, last-sync evidence, diagnosed gaps, and补齐 suggestions ranked by impact.
- Write the upgrade as `SOUL.draft.md`, never directly over `SOUL.md`. Extend the existing voice and facts; do not invent personality traits, backstory, or commitments the user never stated. Every new claim in the draft must trace to the old SOUL, the user's stated workflow, or a labeled proposal.
- Include a restore checklist when the agent's runtime is in question: model/provider state, gateway/service status, backup cron restored, SSH key-only, skills library reconnected.
- End with a confirmation checklist: push the draft or not, sync shared skills in or not, open questions only the user can answer (where the agent runs now, which model it uses).

## Step 5: Push only on approval

- Soul repos are identity and memory; overwriting the remote SOUL is never routine. Push only after the user approves the draft, and keep the old SOUL recoverable (git history or a dated copy).
- Syncing shared skills into the soul repo (or installing from a public skills library at restore time) is a separate confirmation item, not bundled silently into the SOUL push.
- After pushing, verify the remote file content and report the commit.

## Privacy and safety lines

- Personal archives: existence only, no content reads, no summaries, no quoting — unless the user explicitly asks for that content in this task.
- Credentials found in the repo are reported by location and type only, never reproduced, and rotation is recommended.
- A private soul repo stays private: never copy its personal content into public repos, public skills, or chat beyond structural facts.
- When distilling this practice into a public skill or doc, strip names, dates, and verbatim user quotes; keep the method.

## Combine with closed-loop-iteration

- For a plain init, this skill alone is enough. When the user asks to also optimize the SOUL or the agent setup, run `closed-loop-iteration` around it: propose the init plan, audit it (privacy boundary, invented-persona risk, remote-overwrite risk, trigger scope), improve, and loop at least three rounds with a record.
- The audit questions that matter here: What will this read that it should not? What persona claims have no source? What breaks if the draft is pushed and the agent restarts on it tonight? How will we know the restore worked?

## Stop conditions

- Stop and report if the repo cannot be found, contains live credentials, or the agent's runtime state contradicts the backup history in a way only the user can resolve.
- Stop after the INIT report, draft, and checklist when remaining items need the user's approval or answers; list them separately, never buried in the success summary.
