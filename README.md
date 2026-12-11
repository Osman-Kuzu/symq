# symq

Signed weights are centered on zero. symq maps the max absolute value onto int8, skipping -128.

Field: Quantization.

## Run

```
python symq.py
```

## Output from this machine

```
1.0
[-127, 0, 127]
```

## Test

```
python -m unittest test_symq.py
```

Those tests passed before this commit.

## Limits

- Standard library only.
- No model weights and no network calls.
- Later items in ROADMAP.md are not implemented.

