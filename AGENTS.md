# HeLab lab pack: agent notes

This repository is the lab pack: the ANU Helium BEC lab's configuration and the agents' memory
for HeLab. **It holds no application code.** The app, its tests, docs, roadmaps and CI are in
`TonyXTYan/HeLabCore` (public); a lab PC installs a tagged HeLabCore release from GitHub, pinned
in `requirements.txt` ([README](README.md)).

## Rules

- **Code goes to HeLabCore.** Any change to the app, its tests, CI, docs or roadmaps is a branch
  and PR on HeLabCore, which follows its own `AGENTS.md`. Nothing private goes there: no lab
  user names, host names, IP addresses, passwords, personal paths or lab data
  (`tests_sample_data/` included).
- **Memory stays here.** Read [`.ai/memory/MEMORY.md`](.ai/memory/MEMORY.md) first and open
  individual memory files only when relevant. Settled decisions go in `.ai/memory/results/`,
  indexed there; investigations and handoffs in `.ai/sessions/YYYY-MM-DD-<tool>-<title>/`;
  questions only Tony can answer in [`.ai/DECISIONS_TODO.md`](.ai/DECISIONS_TODO.md); checks that
  need the lab in [`.ai/MANUAL_TODO.md`](.ai/MANUAL_TODO.md); work agents may do unasked in
  [`.ai/AI_TODO.md`](.ai/AI_TODO.md); IDs as in [`.ai/ID_BLOCKS.md`](.ai/ID_BLOCKS.md).
- **Address the user as "🎓Tony"** when answering him directly.
- **Commits.** Ask Tony before `git commit` in his checkout or on his branches. An agent on its
  own new branch commits freely and pushes once, when its work is done. Standing exception: the
  Assistant commits record-only changes (the three `.ai/*_TODO.md` lists and `.ai/ID_BLOCKS.md`)
  without asking. Never amend or rewrite commits on Tony's Mac branches.
- **Branches are kept.** Never delete a branch, locally or on GitHub.
- **Don't guess Tony's decision.** Add it to `.ai/DECISIONS_TODO.md` with options and a proposed
  answer, and carry on with what doesn't depend on it.
- **CI is kept small.** This repo will be private, where Actions minutes are paid: one Ubuntu job
  ([`validate.yml`](.github/workflows/validate.yml)), few pushes, cancel superseded runs.
- **Changing the pin.** Change the tag in `requirements.txt` and `README.md` together, then run
  `python tools/validate_pack.py --online`.

## History

Before 2026-12-18 this repository was the app itself. Its full agent rules and README from then
are kept as [`.ai/AGENTS-app-era.md`](.ai/AGENTS-app-era.md) and
[`.ai/README-app-era.md`](.ai/README-app-era.md); older sessions link to paths that now live in
HeLabCore. The code's history stays in this repository's git history and branches;
`HeBECANU/HeLab` is the lab's copy as it was.
