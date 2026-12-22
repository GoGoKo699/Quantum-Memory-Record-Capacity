"""A small instance of the support and compression step for a fixed horizon."""
from itertools import product

if not __debug__:
    raise SystemExit("Assertions are required. Run without -O.")


def span(columns):
    result = {0}
    for v in columns:
        result |= {x ^ v for x in result}
    return result


def independent(columns):
    return len(span(columns)) == 1 << len(columns)


# Low four bits form W. The other six form the complement.
W = 15
U = [W, 0b111100 << 4, 0b001111 << 4]
V = [3, 12, 0b111111 << 4]
D = [3]
N = [1, 4]


def syndrome(x):
    return tuple((x & v).bit_count() % 2 for v in V)


def check():
    assert independent(V) and independent(U+D+N)
    kernel = {x for x in range(1024) if not any(syndrome(x))}
    assert span(U+D) <= kernel and span(N) & kernel == {0}
    # Extend D to the four logical columns. Map all basis words in V^perp
    # to their logical labels, so X stabilizer translations have label zero.
    B = D.copy()
    for v in sorted(kernel):
        if v not in span(U+B):
            B.append(v)
    assert len(B) == 4 and independent(U+B+N)
    labels = {u ^ combine(B, x): x for x in range(16) for u in span(U)}
    assert set(labels) == kernel
    masks = extensions = 0
    ranks = set()
    for i, j in product(range(4), range(4, 10)):
        lost = (1 << i) | (1 << j)
        for checks in (U, V):
            assert len({v & lost for v in span(checks)}) == 4
        table = {word & ~lost: label for word, label in labels.items()}
        assert len(table) == 128
        extra = next(1 << t for t in range(10)
                     if not ((1 << t) & lost) and (1 << t) not in table)
        # One missing survivor basis direction. Try all possible logical
        # outputs on it, each compatible with a reversible basis completion.
        for output in range(16):
            decoder = dict(table)
            decoder.update({v ^ extra: y ^ output for v, y in table.items()})
            assert len(decoder) == 256 and decoder[W & ~lost] == 0
            shifts = {decoder[v & ~lost] for v in span(D+N)}
            assert shifts == {decoder[v & ~lost] for v in range(16)}
            assert len(shifts) <= 2**((W & ~lost).bit_count()-1)
            for s in span(D+N):
                for word, label in labels.items():
                    assert decoder[(word ^ s) & ~lost] == label ^ decoder[s & ~lost]
            ranks.add(len(shifts).bit_length()-1)
            extensions += 1
        masks += 1
    assert (masks, extensions, ranks) == (24, 384, {1, 2})
    print(f"{masks} masks and {extensions} decoder choices passed")
    print("3 pending dimensions reduced to 1 or 2")


def combine(columns, x):
    word = 0
    for i, v in enumerate(columns):
        if (x >> i) & 1:
            word ^= v
    return word


if __name__ == "__main__":
    check()
