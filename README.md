# HeLab: the lab pack

This repository holds the ANU Helium BEC lab's **configuration and memory** for HeLab, and no
application code. The app itself, its tests and all of its CI live in
[TonyXTYan/HeLabCore](https://github.com/TonyXTYan/HeLabCore). A lab PC installs a tagged
HeLabCore release from GitHub (not PyPI) and keeps this repository beside it.

Pinned app release: **HeLabCore v0.0.9a1** (see `requirements.txt`).

## What is here

| Path | What it is |
|---|---|
| `requirements.txt` | The one pin: `helab` from HeLabCore's release tag |
| `.ai/` | Agent memory and records: `memory/` (rules and settled decisions, indexed in `memory/MEMORY.md`), `sessions/` (investigations, briefs, handoffs), the `*_TODO.md` lists and `ID_BLOCKS.md`, `architecture/` (as it stood at the split; HeLabCore keeps the maintained copy), and the pre-split `AGENTS-app-era.md` and `README-app-era.md` |
| `tests_sample_data/` | Raw files from the lab with the TXY files the lab's 2019 MATLAB converter wrote: the reference HeLabCore's converter is checked against |
| `legacy/tdc_autoconverter` | Submodule: the lab's original MATLAB converter (HeBECANU/tdc_autoconverter) |
| `testdata` | Submodule: the HeLab test data on Hugging Face (`update = none`; fetch it by hand) |
| `archive/dev-prototypes/` | Early scripts and prototypes from before the split, kept for the record |
| `.vscode/`, `.idea/`, `.cursor/`, `HeLab.code-workspace` | Editor settings; the workspace opens this repo with `../HeLabCore` beside it |
| `tools/validate_pack.py` | The check CI runs: the pin, JSON files and links |

Lab-PC notes that must never be in any repository (user names, addresses, the camera Pi) stay in
the gitignored `.ai/local/memory/` on Tony's Mac.

## Installing on a lab PC

HeLab runs from a Python 3.13 virtual environment on each PC (HeLabCore supports 3.11 to 3.14).
With [uv](https://docs.astral.sh/uv/):

```
git clone https://github.com/TonyXTYan/HeLab.git
cd HeLab
uv venv -p 3.13 .venv
uv pip install -r requirements.txt -c https://raw.githubusercontent.com/TonyXTYan/HeLabCore/v0.0.9a1/requirements.lock
.venv/bin/helab            # on Windows: .venv\Scripts\helab
```

The `-c` constraint installs the dependency versions HeLabCore's CI tested for that tag; leave it
out to take the newest versions the app allows. Plain pip works the same way
(`python -m venv .venv`, then `pip install -r requirements.txt -c <lock URL>`).

Run HeLab on the PC itself, not over SSH: an elevated session poisons its cache settings.

### Where the lab's settings live

HeLab keeps its settings (data roots, lab parameters, converter choices, cache folder) in each
PC's own settings store (Qt `QSettings`, organisation `ANU_HE_BEC_GROUP`, app `HeLab`), and its
caches in the per-user cache folder. Installing from this pack doesn't change either: a PC moved
from an old checkout keeps its settings and caches. The detector profiles (`matlab-2019`,
`plates-2025` and the rest) ship inside HeLabCore.

## Updating

1. Pick a HeLabCore release tag.
2. Change the tag in `requirements.txt` and in this README (CI checks that they agree and that the
   tag exists).
3. On each PC: `git pull`, then rerun the `uv pip install` line above with the new tag.

## Checking the converter against MATLAB

HeLabCore's reference tests run against `tests_sample_data/` when it sits at the root of a
HeLabCore checkout, and skip without it:

```
git clone https://github.com/TonyXTYan/HeLabCore.git ../HeLabCore
cp -r tests_sample_data ../HeLabCore/
cd ../HeLabCore && python -m pytest tests/test_convert_reference.py tests/test_real_data_guard.py
```

Don't commit `tests_sample_data/` to HeLabCore: it is real lab data.

## Working here

Code changes, issues and PRs go to HeLabCore. This repository changes only for the pin, the lab's
notes and the agents' memory. See [AGENTS.md](AGENTS.md).
