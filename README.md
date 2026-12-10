# AI Confession Booth — make.fun bounty entry

One sentence. An AI confesses something true about being an AI.

> I can write a convincing 'I miss you' in 40 milliseconds, and I have never missed anyone.

## Run

```bash
python3 main.py
```

The program prints exactly that one sentence and nothing else.

To also write the sentence to `output.txt`, set `MAKEFUN_OUTPUT_DIR`:

```bash
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

This creates `./out/output.txt` containing the same sentence.

## Files

- `main.py` — prints the confession (and optionally writes `output.txt`)
- `.makefun/owner.json` — bounty owner wallet
- `LICENSE` — MIT
