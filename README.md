# symq

Symmetric int8 quantization. The scale is `max(|x|) / 127`, so the stored codes stay in `-127..127` and never use `-128`.

```python
import symq

scale = symq.sym_params([-127.0, 127.0])   # 1.0
codes = symq.sym_quantize([-127.0, 0.0, 127.0], scale)  # [-127, 0, 127]
back = symq.sym_dequantize(codes, scale)
```

`python symq.py` prints:

```
1.0
[-127, 0, 127]
```

## What it does

`sym_params(xs)` returns one scale for the whole vector. An all-zero vector gets scale `1.0` so the later divide does not blow up. `sym_quantize` rounds, then clamps to `[-127, 127]`. `sym_dequantize` multiplies the codes back by the scale.

Empty input and a non-positive scale raise `ValueError`.

## Run the tests

```
python -m unittest test_symq.py
```

The tests check the `-127..127` span and the all-zero scale.

## Limits

Standard library only. One scale for the whole vector, not per group. No saturating arithmetic on the codes. Those two are unchecked in `ROADMAP.md`. This file does not load model weights and does not open a socket.

MIT.
## Arguments

```
python symq.py -127 0 127
```

```
1.0
[-127, 0, 127]
```

No arguments still prints the example above.

`sym_groups(xs, group)` uses one scale per slice.

```
python -c "import symq; print(symq.sym_groups([-127.0, 127.0, 0.0, 0.0], 2))"
```

```
([1.0, 1.0], [-127, 127, 0, 0])
```
