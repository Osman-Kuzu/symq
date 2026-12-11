# symq roadmap

Prepared before the code. v1 boxes are checked only after the tests pass.

## v1
- [x] Signed weights are centered on zero. symq maps the max absolute value onto int8, skipping -128.
- [x] `python symq.py` prints the worked example
- [x] `python -m unittest test_symq.py` passes

## Later
- [ ] A group size other than the whole vector
- [ ] Saturating add of two quantized vectors

## Not in this repository
- No model weights
- No network calls
- No third-party packages

