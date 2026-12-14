import hashlib
import json
import math
from decimal import Decimal, ROUND_CEILING, ROUND_FLOOR, localcontext
from fractions import Fraction
from pathlib import Path


ROOT = Path(__file__).resolve().parent
UNIT = 10**44
RANK = 24


def require(condition, message):
    if not condition:
        raise ValueError(message)


def decimal(value):
    return Decimal(value.numerator) / value.denominator


def power_bound(base, exponent):
    result = Decimal(1)
    while exponent:
        if exponent % 2:
            result *= base
        exponent //= 2
        if exponent:
            base *= base
    return result


def bob_upper(length, crossover):
    with localcontext() as context:
        context.rounding = ROUND_CEILING
        small = decimal(crossover)
        large = decimal(1 - crossover)
        odds = decimal(crossover / (1 - crossover))
        inverse = decimal((1 - crossover) / crossover)
        total = Decimal(0)
        for index in range(length + 1):
            mass = math.comb(length, index) * power_bound(small, index) * power_bound(large, length - index)
            power = length - 2 * index
            likelihood = power_bound(odds if power >= 0 else inverse, abs(power))
            total += mass * (1 + likelihood).ln().next_plus()
        return total


def diagonal_bound(matrix):
    rotations = 0
    for sweep in range(6):
        cutoff = 10**(25 - 3 * sweep)
        for left in range(RANK):
            first = matrix[left]
            for right in range(left + 1, RANK):
                cross = first[right]
                if abs(cross) < cutoff:
                    continue
                second = matrix[right]
                gap = first[left] - second[right]
                angle = math.atan2(2 * cross, gap) / 2
                if abs(angle) > math.pi / 4:
                    angle -= math.copysign(math.pi / 2, angle)
                num = round(math.tan(angle / 2) * (1 << 56))
                cosine = (1 << 112) - num * num
                sine = num << 57
                denom = (1 << 112) + num * num
                for index in range(RANK):
                    if index == left or index == right:
                        continue
                    old, other = first[index], second[index]
                    first[index] = matrix[index][left] = (cosine * old + sine * other) // denom
                    second[index] = matrix[index][right] = (cosine * other - sine * old) // denom
                shift = (2 * cosine * sine * cross - sine * sine * gap) // (denom * denom)
                first[left] += shift
                second[right] -= shift
                first[right] = second[left] = ((cosine**2 - sine**2) * cross - cosine * sine * gap) // (denom**2)
                rotations += 1
    error = Decimal(RANK * (2 + rotations)) / UNIT
    total = Decimal(0)
    for index, row in enumerate(matrix):
        point = Decimal(max(1, row[index])) / UNIT
        slope = point.ln().next_minus() + 1
        require(abs(slope) < 110, 'slope range')
        total += point * slope - point - 110 * (error + Decimal(1) / UNIT)
    return total


def block_bound(size, tangent_sq, ratio_lo, ratio_hi, diagonal, baseline):
    num, den = tangent_sq.as_integer_ratio()
    choose = [math.comb(size, index) for index in range(RANK)]
    factors = []
    for mode, ratio in [(ROUND_FLOOR, ratio_lo), (ROUND_CEILING, ratio_hi)]:
        with localcontext() as context:
            context.rounding = mode
            base = power_bound(Decimal(den) / (num + den), size // 2)
            root = (ratio * decimal(tangent_sq)).sqrt()
            root = root.next_minus() if mode == ROUND_FLOOR else root.next_plus()
            factors.append([UNIT * base * power_bound(root, index) for index in range(2 * RANK)])
    coupling = [[0] * RANK for index in range(RANK)]
    for row in range(RANK):
        previous, current, divisor = 0, 1, 1
        for col in range(row + 1):
            root = (Decimal(choose[row]) / choose[col]).sqrt().next_minus()
            lower = factors[0][row + col] * root * abs(current) / divisor
            with localcontext() as context:
                context.rounding = ROUND_CEILING
                root = (Decimal(choose[row]) / choose[col]).sqrt().next_plus()
                upper = factors[1][row + col] * root * abs(current) / divisor
            require(upper - int(lower) <= 1, 'coupling precision')
            coupling[col][row] = coupling[row][col] = int(lower) if current >= 0 else -int(lower)
            coeff = (size - row - col) * num - (row - col) * den
            previous, current = current, (coeff * current - num * den * (size - col + 1) * previous) // (col + 1)
            divisor *= num
    total = -baseline
    for sign in (-1, 1):
        matrix = [[sign * entry for entry in row] for row in coupling]
        for index, value in enumerate(diagonal):
            matrix[index][index] += value
        total += diagonal_bound(matrix) / 2
    return max(Decimal(0), total)


def eve_lower(length, error, noise):
    bias_sq = (1 - 2 * error)**2
    lateral_sq = (1 - bias_sq) * (1 - 2 * noise)**2
    radius_sq = bias_sq + lateral_sq
    radius_lo = decimal(radius_sq).sqrt().next_minus()
    high_lo = (1 + radius_lo) / 2
    with localcontext() as context:
        context.rounding = ROUND_CEILING
        radius_hi = decimal(radius_sq).sqrt().next_plus()
        ratio_hi = (1 - radius_lo) / (1 + radius_lo).next_minus()
    ratio_lo = (1 - radius_hi) / (1 + radius_hi).next_plus()
    diagonal = [int(UNIT * power_bound(ratio_lo, index)) for index in range(RANK)]
    with localcontext() as context:
        context.rounding = ROUND_CEILING
        baseline = Decimal(0)
        for index, entry in enumerate(diagonal):
            upper = power_bound(ratio_hi, index)
            require(UNIT * upper - entry <= 1, 'diagonal precision')
            baseline += Decimal(entry) / UNIT * upper.ln().next_plus()
    determinant = decimal((1 - radius_sq) / 4)
    total = Decimal(0)
    for index in range(140, 331):
        size = length - 2 * index
        copies = math.comb(length, index) - math.comb(length, index - 1)
        weight = copies * power_bound(determinant, index) * power_bound(high_lo, size)
        total += weight * block_bound(size, lateral_sq / bias_sq, ratio_lo, ratio_hi, diagonal, baseline)
    return total


def check_rate(protocol):
    length = protocol['m']
    error = Fraction(protocol['q_error'])
    noise = Fraction(protocol['noise_eta'])
    require(length == 2000 and protocol['family'] == 'noisy_repetition', 'family')
    require(Fraction('0.129379000001') <= error < Fraction(1, 2) and 0 < noise < Fraction(1, 2), 'domain')
    with localcontext() as context:
        context.prec = 85
        context.rounding = ROUND_FLOOR
        bob = bob_upper(length, error + noise * (1 - 2 * error))
        eve = eve_lower(length, error, noise)
        rate = (eve - bob) / length / Decimal(2).ln().next_plus()
        require(rate > Decimal('2.98e-18'), 'rate bound')
        print('Independent lower bound (bits/sifted bit):', format(rate, '.8E'))


def sqrt_floor(value):
    scale = 10**60
    return Fraction(math.isqrt(value.numerator * scale**2 // value.denominator), scale)


def check_large_blocks():
    lower = Fraction('0.13115101070766013618')
    upper = lower + Fraction(1, 10**20)
    for error, sign in [(lower, 1), (upper, -1)]:
        square = 4 * error * (1 - error)
        require(3 * square > 1, 'squaring domain')
        require(sign * (square * (1 - square)**2 - (3 * square - 1)**2) > 0, 'root bracket')
    error = Fraction('0.13115101070766')
    square = 4 * error * (1 - error)
    delta = Fraction(1, 10**9)
    eve = 1 - square * delta**2 / (1 + sqrt_floor(square * (1 - delta**2)))
    bob_sq = 1 - (1 - square) * delta**2
    require(eve > 0 and eve**2 > bob_sq * (1 + Fraction(1, 10**34))**2, 'exponent gap')
    require(2**1000 > 2 * (10**37 + 1), 'finite block factor')
    print('Large-block threshold lower bound in (0.13115101070766013618, 0.13115101070766013619)')


def check_package():
    entries = set()
    for line in (ROOT / 'SHA256SUMS').read_text().splitlines():
        digest, name = line.split('  ', 1)
        require(name not in entries and not (ROOT / name).is_symlink(), 'manifest entry')
        require(hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == digest, name)
        entries.add(name)
    require(entries == {'README.md', 'Proof.md', 'log.md', 'verify.py', 'submission/protocol.json',
                        'trace/checker_verdict.json', 'check_output.txt'}, 'manifest coverage')
    require(list((ROOT / 'submission').iterdir()) == [ROOT / 'submission/protocol.json'], 'submission contents')
    raw = (ROOT / 'check_output.txt').read_bytes()
    require(raw == (ROOT / 'trace/checker_verdict.json').read_bytes() and len(raw.splitlines()) == 1, 'trace')
    result = json.loads(raw, parse_float=Fraction)
    protocol = json.loads((ROOT / 'submission/protocol.json').read_text())
    require(result['valid'] is True and result['improves_record'] is True, 'verdict')
    require(result['level'] == 'A' and result['milestone'] == 'L3', 'milestone')
    require(result['score'] == result['objective'] == Fraction(protocol['q_error']) == Fraction('0.130137'), 'score')
    require(protocol['noise_eta'] == '0.393', 'noise')
    check_rate(protocol)
    check_large_blocks()


if __name__ == '__main__':
    check_package()
