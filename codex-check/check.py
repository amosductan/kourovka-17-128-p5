"""Verify a spanning certificate over F_5, with no search code or packages."""
import json
import sys
from itertools import permutations
from time import perf_counter


def require(condition):
    if not condition:
        raise ValueError("invalid certificate")


# Words signify left-normed brackets. Vectors are dictionaries word -> residue.
# reduction contains solved expressions for all columns in earlier layers.
reduction = {}


def total(terms):
    result = {}
    for scalar, vector in terms:
        for word, value in vector.items():
            result[word] = (result.get(word, 0) + scalar * value) % 5
    return {w: v for w, v in result.items() if v}


def bracket(x, y):
    if len(y) == 1:
        word = x + y
        if len(word) == degree:
            require(word in columns)
            return {word: 1}
        return reduction[word]
    # [x,[u,g]] = [[x,u],g] - [[x,g],u]
    u, g = y[:-1], y[-1]
    return total([(1, left(x, u, g)), (-1, left(x, g, u))])


def left(first, *rest):
    v = {first: 1}
    for y in rest:
        v = total((k, bracket(x, y)) for x, k in v.items())
    return v


def relation(kind, *args):
    require(all(x in known for x in args))
    require(sum(map(len, args)) == degree)
    if kind == "commute":
        require(args == ("a", "b"))
        return left(*args)
    if kind == "skew":
        x, y = args
        return total([(1, left(x, y)), (1, left(y, x))])
    if kind == "jacobi":
        x, y, z = args
        return total([(1, left(x, y, z)), (1, left(y, z, x)), (1, left(z, x, y))])
    if kind == "engel":
        require(len(args) == 5)
        return total((1, left(args[0], *p)) for p in permutations(args[1:]))
    raise ValueError("unknown identity")


def solve(rows, keep):
    # Equations in the column words. RHS expressed in the retained words.
    size = len(columns)
    require(len(rows) + len(keep) == size)
    matrix = []
    for row in rows:
        v = relation(*row)
        matrix.append([v.get(c, 0) for c in columns] + [0] * len(keep))
    for w in keep:
        matrix.append([int(c == w) for c in columns] + [int(t == w) for t in keep])
    for j in range(size):
        i = next(i for i in range(j, size) if matrix[i][j])
        matrix[i], matrix[j] = matrix[j], matrix[i]
        scale = pow(matrix[j][j], -1, 5)
        matrix[j] = [scale * x % 5 for x in matrix[j]]
        for i in range(size):
            if i != j and matrix[i][j]:
                factor = matrix[i][j]
                matrix[i] = [(a - factor * b) % 5 for a, b in zip(matrix[i], matrix[j])]
    for i, c in enumerate(columns):
        require(matrix[i][:size] == [int(j == i) for j in range(size)])
        reduction[c] = {w: v for w, v in zip(keep, matrix[i][size:]) if v}


if __name__ == "__main__":
    start = perf_counter()
    print(sys.version.split()[0])
    with open(sys.argv[1], encoding="ascii") as f:
        layers = json.load(f)
    require(len(layers) == 12)
    previous = list("abc")
    known = set(previous)
    print("degree columns relations retained")
    for degree, layer in enumerate(layers, 2):
        columns = [x + g for x in previous for g in "abc"]
        rows, keep = layer["rows"], layer["keep"]
        require(len(set(keep)) == len(keep) and set(keep) <= set(columns))
        solve(rows, keep)
        print(degree, len(columns), len(rows), len(keep))
        known.update(keep)
        previous = keep
    require(not previous)
    print("VERIFIED: degree 13 is zero")
    print("seconds %.6f" % (perf_counter() - start))

