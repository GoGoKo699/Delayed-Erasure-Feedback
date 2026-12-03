"""Exact finite checks for the delayed erasure feedback protocols."""

from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import comb

MESSAGES = tuple(product(range(2), repeat=2))
SYMBOLS = {
    "A": lambda x, y: x,
    "B": lambda x, y: y,
    "C": lambda x, y: x ^ y,
}


def survivor_sets(length):
    for count in range(length + 1):
        yield from combinations(range(length), count)


def classical_prefix_counts(words, masks):
    totals = [0] * 5
    for mask, count in masks:
        totals[count] += len({word & mask for word in words})
    return tuple(totals)


def verify_classical_prefix_bound():
    # Permuting the four labels leaves every average-success coefficient unchanged.
    masks = [
        (sum(1 << slot for slot in survivors), len(survivors))
        for survivors in survivor_sets(4)
    ]
    maxima = [0] * 5
    for words in combinations_with_replacement(range(16), 4):
        counts = classical_prefix_counts(words, masks)
        maxima = [max(old, new) for old, new in zip(maxima, counts)]

    assert maxima == [1, 8, 22, 16, 4]
    candidate = [
        sum(SYMBOLS[name](*message) << slot for slot, name in enumerate("BAAC"))
        for message in MESSAGES
    ]
    assert classical_prefix_counts(candidate, masks) == tuple(maxima)


def inner_product(left, right):
    return sum(x * y for x, y in zip(left, right))


def signal_overlap_squared(left, right, constellation):
    # The Bloch vectors are stored with their common normalization removed.
    vectors, norm_squared = constellation
    dot = Fraction(inner_product(vectors[left], vectors[right]), norm_squared)
    return (1 + dot) / 2


def verify_constellation(constellation):
    vectors, norm_squared = constellation
    assert all(inner_product(vector, vector) == norm_squared for vector in vectors.values())
    assert all(total == 0 for total in map(sum, zip(*vectors.values())))


def pattern_score(survivors, schedule, constellation, radical):
    """Represent average success as a + b*sqrt(radical) for one pattern."""
    classes = {}
    for message in MESSAGES:
        record = tuple(
            SYMBOLS[schedule[slot]](*message)
            for slot in survivors
            if schedule[slot] in SYMBOLS
        )
        classes.setdefault(record, []).append(message)

    quantum_survives = constellation is not None and 3 in survivors
    if not quantum_survives:
        return Fraction(len(classes), len(MESSAGES)), Fraction(0)

    direct = Fraction(0)
    radical_coefficient = Fraction(0)
    for messages in classes.values():
        weight = Fraction(len(messages), len(MESSAGES))
        if len(messages) == 1:
            direct += weight
        elif len(messages) == 2:
            radicand = 1 - signal_overlap_squared(*messages, constellation)
            if radicand == 1:
                direct += weight
            else:
                assert radicand == radical
                direct += weight / 2
                radical_coefficient += weight / 2
        else:
            # The complete equally likely constellation is centered.
            # Its scaled projectors form a POVM attaining the dimension bound.
            assert len(messages) == 4
            direct += weight / 2
    return direct, radical_coefficient


def verify_five_slot_code(name, schedule_when_ack, schedule_when_nack, constellation, radical,
                          expected_pairs, expected_half):
    direct = [Fraction(0)] * 6
    radical_coefficients = [Fraction(0)] * 6
    cap = [Fraction(0)] * 6
    deficient_pairs = set()
    if constellation is not None:
        verify_constellation(constellation)

    for survivors in survivor_sets(5):
        # Slot 1 feedback is available before slot 5 and affects slot 5 only.
        schedule = schedule_when_ack if 0 in survivors else schedule_when_nack
        a, b = pattern_score(survivors, schedule, constellation, radical)
        count = len(survivors)
        dimension_cap = min(Fraction(1), Fraction(2**count, 4))
        if (a, b) != (dimension_cap, 0):
            assert count == 2
            assert a + b <= dimension_cap and radical < 1
            deficient_pairs.add(tuple(slot + 1 for slot in survivors))
        direct[count] += a
        radical_coefficients[count] += b
        cap[count] += dimension_cap

    assert deficient_pairs == expected_pairs
    assert cap == [comb(5, k) * min(Fraction(1), Fraction(2**k, 4)) for k in range(6)]
    assert sum(cap) / 32 == Fraction(115, 128)
    half_score = (sum(direct) / 32, sum(radical_coefficients) / 32)
    assert half_score == expected_half

    # The only nonzero coefficient of the deficit occurs at p**3*(1-p)**2.
    deficit = (cap[2] - direct[2], radical_coefficients[2])
    if constellation is None:
        assert deficit == (Fraction(1, 2), 0)
    else:
        a, b = deficit
        assert a > Fraction(1, 2) and b > 0
        assert b**2 * radical > (a - Fraction(1, 2)) ** 2
    label = ", ".join(map(str, sorted(deficient_pairs)))
    direct_deficit, radical_deficit = deficit
    deficit_label = str(direct_deficit)
    if radical_deficit:
        deficit_label += f" - {radical_deficit}*sqrt({radical})"
    print(f"{name}: deficient pairs {label}, loss coefficient {deficit_label}")


def verify_five_slot_examples():
    tetrahedron = ({
        (0, 0): (1, 1, 1),
        (0, 1): (1, -1, -1),
        (1, 0): (-1, 1, -1),
        (1, 1): (-1, -1, 1),
    }, 3)
    square = ({
        (x, y): (0, (-1)**y, (-1)**(x ^ y)) for x, y in MESSAGES
    }, 2)
    verify_classical_prefix_bound()
    verify_five_slot_code(
        "Classical optimum", "BAACA", "BAACB", None, Fraction(0),
        {(2, 3)}, (Fraction(113, 128), Fraction(0)),
    )
    verify_five_slot_code(
        "Tetrahedral code", "ABCTB", "ABCTA", tetrahedron, Fraction(2, 3),
        {(1, 4), (2, 4), (3, 4), (4, 5)}, (Fraction(107, 128), Fraction(8, 128)),
    )
    verify_five_slot_code(
        "Square code", "ABCTB", "ABCTA", square, Fraction(1, 2),
        {(2, 4), (3, 4)}, (Fraction(111, 128), Fraction(4, 128)),
    )


def field_add(a, b, q):
    if q == 4:
        return a ^ b
    return (a + b) % q


def field_multiply(a, b, q):
    if q != 4:
        return (a * b) % q

    # Coefficients are bits in GF(2)[z]/(z^2+z+1).
    unreduced = (a if b & 1 else 0) ^ (a << 1 if b & 2 else 0)
    return unreduced ^ 0b111 if unreduced & 0b100 else unreduced


def online_schedule(directions, mask, length, delay):
    chosen = []
    confirmed = set()
    for slot in range(length):
        acknowledged = slot - delay
        if acknowledged >= 0 and mask & (1 << acknowledged):
            confirmed.add(chosen[acknowledged])
        if not confirmed:
            forbidden = set(chosen[max(0, acknowledged + 1):])
        elif len(confirmed) == 1:
            forbidden = confirmed
        else:
            forbidden = set()
        chosen.append(next(direction for direction in directions if direction not in forbidden))
    return chosen


def verify_online_protocol():
    tested = 0
    for q in (2, 3, 4, 5, 7):
        directions = [(1, a) for a in range(q)] + [(0, 1)]
        words = list(product(range(q), repeat=2))
        encoded = {
            direction: tuple(
                field_add(field_multiply(direction[0], x, q),
                          field_multiply(direction[1], y, q), q)
                for x, y in words
            )
            for direction in directions
        }
        for length in range(1, 9):
            for delay in range(1, 10):
                if min(length, delay) > q + 1:
                    continue
                causal_choices = {}
                for mask in range(1 << length):
                    schedule = online_schedule(directions, mask, length, delay)
                    for slot, direction in enumerate(schedule):
                        confirmed_prefix = mask & ((1 << max(0, slot - delay + 1)) - 1)
                        key = slot, confirmed_prefix
                        assert causal_choices.setdefault(key, direction) == direction

                    survivors = [
                        encoded[direction] for slot, direction in enumerate(schedule)
                        if mask & (1 << slot)
                    ]
                    records = Counter(zip(*survivors)) if survivors else Counter({(): q**2})
                    expected_records = q**min(2, mask.bit_count())
                    assert len(records) == expected_records
                    assert set(records.values()) == {q**2 // expected_records}
                    tested += 1
    print(f"Online protocol: {tested} field, blocklength, delay and erasure-pattern checks")


@lru_cache(maxsize=None)
def linear_span(forms, q):
    span = {(0, 0, 0)}
    for form in forms:
        span = {
            tuple(field_add(x, field_multiply(c, y, q), q) for x, y in zip(vector, form))
            for vector in span
            for c in range(q)
        }
    return frozenset(span)


def three_symbol_schedule(original, choices, mask, length, delay, q):
    sent = []
    confirmed = []
    for slot in range(length):
        acknowledged = slot - delay
        if acknowledged >= 0 and mask & (1 << acknowledged):
            confirmed.append(sent[acknowledged])

        pending = sent[max(0, acknowledged + 1):]
        if not confirmed:
            form = next(candidate for candidate in original if candidate not in pending)
        elif len(confirmed) == 1:
            span = linear_span(tuple(confirmed), q)
            forbidden = span.union(*(linear_span((confirmed[0], old), q) for old in pending))
            form = next(candidate for candidate in choices if candidate not in forbidden)
        elif len(confirmed) == 2:
            span = linear_span(tuple(confirmed), q)
            form = next(candidate for candidate in choices if candidate not in span)
        else:
            form = original[0]
        sent.append(form)
    return sent


def verify_three_symbol_protocol():
    tested = 0
    for q in (2, 3, 4, 5, 7):
        original = tuple((1, t, field_multiply(t, t, q)) for t in range(q)) + ((0, 0, 1),)
        hyperoval = original + ((0, 1, 0),)
        choices = tuple(product(range(q), repeat=3))
        for length in range(1, 9):
            for delay in range(1, 9):
                blind_hyperoval = q % 2 == 0 and length == q + 2 and length <= delay
                if min(length, delay) > q + 1 and not blind_hyperoval:
                    continue

                causal_choices = {}
                for mask in range(1 << length):
                    if blind_hyperoval:
                        schedule = hyperoval
                    else:
                        schedule = three_symbol_schedule(original, choices, mask, length, delay, q)

                    received = []
                    for slot, form in enumerate(schedule):
                        available = mask & ((1 << max(0, slot - delay + 1)) - 1)
                        key = slot, available
                        assert causal_choices.setdefault(key, form) == form
                        if mask & (1 << slot) and len(received) < 3:
                            assert form not in linear_span(tuple(received), q)
                            received.append(form)
                    assert len(received) == min(3, mask.bit_count())
                    tested += 1

    print(f"Three-symbol protocol: {tested} causal finite-field and erasure-pattern checks")


def verify_small_frontiers():
    # Fixing the first bit of a binary parity code leaves the three
    # affine-plane directions on the remaining two bits.
    messages = tuple(product(range(2), repeat=2))
    directions = tuple(tuple(bit(*word) for word in messages) for bit in SYMBOLS.values())
    assert all(
        any(len(set(zip(candidate, old))) < len(messages) for old in directions)
        for candidate in product(range(2), repeat=len(messages))
    )

    # The four extended Reed–Solomon directions over F3 cannot be extended
    # by a fifth linear form with all triples independent.
    ternary = ((1, 0, 0), (1, 1, 1), (1, 2, 1), (0, 0, 1))
    assert all(
        any(candidate in linear_span(pair, 3) for pair in combinations(ternary, 2))
        for candidate in product(range(3), repeat=3)
    )
    print("Small frontiers: binary sliced-column obstruction and ternary linear nonextension")


if __name__ == "__main__":
    verify_five_slot_examples()
    verify_online_protocol()
    verify_three_symbol_protocol()
    verify_small_frontiers()
