"""Independent amplitude checks for Compendium §3.1 and Alpha §S7."""
from cmath import exp, pi
from itertools import combinations
from math import sqrt


def inner(left, right):
    return sum(x.conjugate() * y for x, y in zip(left, right))


def unit(vector):
    norm = sqrt(inner(vector, vector).real)
    return [value / norm for value in vector]


def require_close(left, right):
    if abs(left - right) > 1e-12:
        raise ValueError(f"Expected {right}, obtained {left}")


def fourier_example():
    printed = [unit((1, a)) for a in (1, sqrt(3)-1, -sqrt(3))]
    printed_gram = [abs(inner(x, y))**2 for x, y in combinations(printed, 2)]
    omega = exp(2j * pi / 3)
    near_basis = [[omega**(k*j)/sqrt(3) for j in range(3)] for k in range(3)]
    far = [[basis_vector[j].conjugate()/sqrt(2) for j in range(2)]
           for basis_vector in near_basis]
    for v in far:
        require_close(inner(v, v), 1/3)
    for left, right in combinations(far, 2):
        require_close(abs(inner(unit(left), unit(right)))**2, 1/4)
    for i in range(2):
        for j in range(2):
            require_close(sum(v[i] * v[j].conjugate() for v in far),
                          0.5 if i == j else 0)
    require_close(printed_gram[0], (15 + 6*sqrt(3))/26)
    print("Printed overlaps:", [round(x, 9) for x in printed_gram])
    print("Calculated trine: three overlaps 1/4, three weights 1/3, marginal I/2.")


def link(phase):
    return [[1/sqrt(2), 0], [0, phase/sqrt(2)], [0, 0]]


def projected_output(a, b):
    # <Bell_3| on the near indices; the four amplitudes use far order 00,01,10,11.
    return [sum(a[q][i] * b[q][j] for q in range(3))/sqrt(3)
            for i in range(2) for j in range(2)]


def join_example():
    baseline = projected_output(link(1), link(1))
    for z, w, expected_fidelity in [(1, 1, 1), (1j, -1j, 0)]:
        a, b = link(z), link(w)
        fidelity = abs(sum(inner(x, y) for x, y in zip(a, b)))**2
        output = projected_output(a, b)
        for actual, reference in zip(output, baseline):
            require_close(actual, reference)
        require_close(fidelity, expected_fidelity)
        require_close(inner(output, output), 1/6)
        print(f"Phases ({z}, {w}): F={fidelity:.6f}, near probability=1/6, far state matches baseline.")
    control = projected_output(link(1), link(-1))
    require_close(inner(baseline, control), 0)
    require_close(inner(control, control), 1/6)


if __name__ == "__main__":
    fourier_example()
    join_example()
