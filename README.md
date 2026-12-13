# Three.js from prompt photos

Every draft and rewrite is written by the newest supported model through the competition witness; photos taken at a slant
get extra guidance on pose, renders are compared with the photo each round, and the result follows the photo's camera height.
When the photo shows a low object from above, the chosen module is pitched toward the camera before it is handed back
(renders only, no model calls; `miner404/tilt.py`).

Entry point: `main.py` -> `async generate(image, seed, witness) -> str | None`. The plan is in `miner404/versions.py`.

## Live run

```sh
uv venv --python 3.13 .venv-live
uv pip install --python .venv-live/bin/python -r requirements.txt
git clone --branch miner-runtime-v0.1.5 --depth 1 https://github.com/404-Repo/404-gen-subnet.git ../404-sdk
```

Create `witness.json` next to `main.py`, with `witness_url` set to `https://witness.subnet404.xyz` and
`proof_parameters` set to the absolute path of `404-sdk/witness-server/verifier/params`. Then:

```sh
.venv-live/bin/python main.py --prompts prompts.txt --seed PUBLISHED_SEED --wallet-name NAME --wallet-hotkey HOTKEY
```

## Third-party code

`miner404/patch.py` and the SEARCH/REPLACE edit format are MIT-licensed third-party code (see `NOTICE.md`).
