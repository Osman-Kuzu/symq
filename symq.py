"""symq

Signed weights are centered on zero. symq maps the max absolute value onto int8, skipping -128.

Standard library only. No network calls.
"""
def sym_params(xs):
    if not xs:
        raise ValueError("empty")
    m = max(abs(x) for x in xs)
    if m == 0:
        return 1.0
    return m / 127.0

def sym_quantize(xs, scale):
    if scale <= 0:
        raise ValueError("scale")
    out = []
    for x in xs:
        q = int(round(x / scale))
        out.append(min(127, max(-127, q)))
    return out

def sym_dequantize(qs, scale):
    return [q * scale for q in qs]

def main():
    scale = sym_params([-127.0, 127.0])
    print(scale)
    print(sym_quantize([-127.0, 0.0, 127.0], scale))


if __name__ == "__main__":
    main()
