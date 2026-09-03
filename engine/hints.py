"""
Advanced Hint Engine & Power-ups Module.
Implements 15 mathematical clue generators, power-ups, lifelines, and hint balancing.
"""

import math
import random
from enum import Enum
from typing import Dict, List, Tuple, Any, Optional


class HintType(Enum):
    EVEN_ODD = "even_odd"
    PRIME = "prime"
    FACTORS = "factors"
    DIGIT_SUM = "digit_sum"
    RANGE_HALVER = "range_halver"
    NEAREST_MULTIPLE = "nearest_multiple"
    BINARY_HEX = "binary_hex"
    HOT_COLD_RADAR = "hot_cold_radar"
    QUANTUM_CHOICE = "quantum_choice"
    UNDO_GUESS = "undo_guess"
    TIME_FREEZE = "time_freeze"
    XRAY_PEEK = "xray_peek"
    SHIELD_LIFESAVER = "shield_lifesaver"
    PARITY_RELATION = "parity_relation"
    RANGE_SQUEEZE = "range_squeeze"


HINT_METADATA: Dict[HintType, Dict[str, Any]] = {
    HintType.EVEN_ODD: {"name": "Even / Odd Parity", "cost": 10, "desc": "Reveals if the number is even or odd."},
    HintType.PRIME: {"name": "Prime / Composite", "cost": 15, "desc": "Reveals if the number is prime or composite."},
    HintType.FACTORS: {"name": "Divisibility & Factors", "cost": 20, "desc": "Reveals a small prime factor or total factor count."},
    HintType.DIGIT_SUM: {"name": "Digit Sum Clue", "cost": 25, "desc": "Reveals the sum of all digits in the secret number."},
    HintType.RANGE_HALVER: {"name": "50/50 Range Halver", "cost": 35, "desc": "Eliminates 50% of the remaining search space."},
    HintType.NEAREST_MULTIPLE: {"name": "Nearest Multiple", "cost": 15, "desc": "Reveals the nearest multiple of 5 or 10."},
    HintType.BINARY_HEX: {"name": "Binary / Hex Code", "cost": 30, "desc": "Reveals bit length or hex representation."},
    HintType.HOT_COLD_RADAR: {"name": "Proximity Radar", "cost": 10, "desc": "Gives an exact distance temperature bracket."},
    HintType.QUANTUM_CHOICE: {"name": "Quantum 3-Choice", "cost": 40, "desc": "Presents 3 numbers, one of which is guaranteed to be correct."},
    HintType.UNDO_GUESS: {"name": "Time Rewind (Undo)", "cost": 30, "desc": "Restores your last spent attempt/heart."},
    HintType.TIME_FREEZE: {"name": "Chronos Time Freeze", "cost": 25, "desc": "Adds +15 bonus seconds to the timer."},
    HintType.XRAY_PEEK: {"name": "X-Ray Digit Peek", "cost": 45, "desc": "Reveals the leading or trailing digit."},
    HintType.SHIELD_LIFESAVER: {"name": "Guardian Shield", "cost": 30, "desc": "Grants immunity from losing a life on the next wrong guess."},
    HintType.PARITY_RELATION: {"name": "Square / Root Relation", "cost": 20, "desc": "Reveals if the number is a perfect square or near one."},
    HintType.RANGE_SQUEEZE: {"name": "Auto-Bounds Tightener", "cost": 20, "desc": "Tightly clamps current known min/max bounds."},
}


def is_prime(n: int) -> bool:
    """Checks primality for integer n."""
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def get_factors(n: int) -> List[int]:
    """Returns all factors of n."""
    if n <= 0:
        return [1]
    factors = []
    for i in range(1, int(math.isqrt(n)) + 1):
        if n % i == 0:
            factors.append(i)
            if i * i != n:
                factors.append(n // i)
    return sorted(factors)


def to_roman(n: int) -> str:
    """Converts number to Roman numeral for numbers 1..3999."""
    if n <= 0 or n > 3999:
        return f"HEX: 0x{n:X}"
    val = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
    syb = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
    roman_num = ""
    i = 0
    while n > 0:
        for _ in range(n // val[i]):
            roman_num += syb[i]
            n -= val[i]
        i += 1
    return roman_num


class HintEngine:
    """Computes hints dynamically based on secret number and current game state."""

    @staticmethod
    def get_hint(hint_type: HintType, answer: int, current_min: int, current_max: int, last_guess: Optional[int] = None) -> Tuple[str, Dict[str, Any]]:
        meta = HINT_METADATA.get(hint_type, {"name": "Hint", "cost": 10})
        extra_data: Dict[str, Any] = {}

        if hint_type == HintType.EVEN_ODD:
            is_even = (answer % 2 == 0)
            text = f"The secret number is {'EVEN (divisible by 2)' if is_even else 'ODD (not divisible by 2)'}."
            extra_data["is_even"] = is_even

        elif hint_type == HintType.PRIME:
            prime = is_prime(answer)
            text = f"The secret number is {'a PRIME number' if prime else 'a COMPOSITE (non-prime) number'}."
            extra_data["is_prime"] = prime

        elif hint_type == HintType.FACTORS:
            factors = get_factors(answer)
            primes = [f for f in factors if is_prime(f)]
            if primes:
                chosen = random.choice(primes)
                text = f"The secret number is divisible by {chosen} (and has {len(factors)} total factors)."
            else:
                text = f"The secret number has {len(factors)} total divisor(s)."
            extra_data["factor_count"] = len(factors)

        elif hint_type == HintType.DIGIT_SUM:
            d_sum = sum(int(d) for d in str(abs(answer)))
            text = f"The sum of the digits in the secret number is {d_sum}."
            extra_data["digit_sum"] = d_sum

        elif hint_type == HintType.RANGE_HALVER:
            span = current_max - current_min
            mid = current_min + span // 2
            if answer <= mid:
                new_max = mid
                new_min = current_min
                text = f"50/50 Halver activated! The secret number is in the lower half: [{new_min}, {new_max}]."
            else:
                new_min = mid + 1
                new_max = current_max
                text = f"50/50 Halver activated! The secret number is in the upper half: [{new_min}, {new_max}]."
            extra_data["new_min"] = new_min
            extra_data["new_max"] = new_max

        elif hint_type == HintType.NEAREST_MULTIPLE:
            round_10 = round(answer / 10.0) * 10
            round_5 = round(answer / 5.0) * 5
            text = f"The nearest multiple of 10 is {round_10} (nearest multiple of 5 is {round_5})."
            extra_data["nearest_10"] = round_10

        elif hint_type == HintType.BINARY_HEX:
            bin_str = bin(answer)[2:]
            hex_str = hex(answer)[2:].upper()
            text = f"Binary bit length: {len(bin_str)} bits ({bin_str[-2:]} ending), Hex: 0x{hex_str}."
            extra_data["bits"] = len(bin_str)

        elif hint_type == HintType.HOT_COLD_RADAR:
            if last_guess is None:
                text = "Make at least one guess first to use Proximity Radar!"
            else:
                dist = abs(answer - last_guess)
                if dist == 0:
                    text = "🎯 RADAR: You are directly ON TARGET!"
                elif dist <= 3:
                    text = f"🔥 RADAR: BOILING HOT! You are within 3 numbers away! (Distance: {dist})"
                elif dist <= 8:
                    text = f"♨️ RADAR: VERY WARM! Distance is between 4 and 8. (Distance: {dist})"
                elif dist <= 15:
                    text = f"⛅ RADAR: LUKEWARM. Distance is between 9 and 15. (Distance: {dist})"
                elif dist <= 30:
                    text = f"❄️ RADAR: COLD. Distance is over 15 away."
                else:
                    text = f"🧊 RADAR: FREEZING ICE COLD! Far away (>30 difference)."
                extra_data["distance"] = dist

        elif hint_type == HintType.QUANTUM_CHOICE:
            decoys = set()
            while len(decoys) < 2:
                r = random.randint(current_min, current_max)
                if r != answer:
                    decoys.add(r)
            options = sorted(list(decoys) + [answer])
            text = f"⚛️ Quantum State: The secret number is definitely one of: {options}."
            extra_data["options"] = options

        elif hint_type == HintType.XRAY_PEEK:
            s = str(abs(answer))
            if len(s) > 1:
                digit = s[0]
                text = f"👁️ X-Ray Peek: The FIRST digit of the secret number is {digit}."
            else:
                text = f"👁️ X-Ray Peek: The number is a single-digit number: {s} (parity: {'even' if answer % 2 == 0 else 'odd'})."
            extra_data["first_digit"] = s[0]

        elif hint_type == HintType.PARITY_RELATION:
            sq = math.isqrt(answer)
            is_perfect_sq = (sq * sq == answer)
            if is_perfect_sq:
                text = f"✨ Mathematical Clue: The number is a PERFECT SQUARE ({sq}² = {answer})!"
            else:
                text = f"✨ Mathematical Clue: The square root is between {sq} and {sq + 1} ({sq}² < X < {sq+1}²)."
            extra_data["is_perfect_square"] = is_perfect_sq

        elif hint_type == HintType.RANGE_SQUEEZE:
            lo = max(current_min, answer - random.randint(2, 6))
            hi = min(current_max, answer + random.randint(2, 6))
            text = f"📐 Range Squeeze: Target is tightly bounded between [{lo}, {hi}]."
            extra_data["squeezed_min"] = lo
            extra_data["squeezed_max"] = hi

        else:
            text = f"Power-up {meta['name']} triggered!"

        return text, extra_data
