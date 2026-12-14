import pytest
from lckit import check, fresh, load

mod = load(__file__)

# Inputs at the size limit (10,000 characters). Every reasonable approach is fast at this size,
# so these check correctness at scale rather than speed. Nesting depth stays at 1,500 or less
# so that a recursive solution is not punished by Python's recursion limit.
DEEP = "([{" * 500 + "}])" * 500                       # 3,000 chars, nested 1,500 deep
DEEP_BROKEN = "([{" * 500 + "}])" * 499 + "}]]"        # the very last closer has the wrong type
WIDE = "()[]{}" * 1_666                                # 9,996 chars, never nested
LONG = ("(" * 1_000 + ")" * 1_000) * 5                 # 10,000 chars
LONG_UNCLOSED = LONG[:-1]                              # one ")" short

CASES = [
    # (s, expected)
    ("()", True),
    ("()[]{}", True),
    ("(]", False),
    ("([)]", False),               # counts balance, order does not: counters alone say True
    ("{[]}", True),
    ("(", False),                  # left open: must check that nothing remains at the end
    (")", False),                  # closer with nothing open: popping an empty stack
    ("((", False),
    ("())", False),
    ("){", False),
    ("([]){}", True),
    (DEEP, True),
    (DEEP_BROKEN, False),
    (WIDE, True),
    (LONG_UNCLOSED, False),
]


def _id(value):
    """Keep the 10,000-character inputs out of the test id."""
    if isinstance(value, str) and len(value) > 40:
        return f"{len(value)}_chars"
    return None


@pytest.mark.parametrize("s, expected", CASES, ids=_id)
def test_valid_parentheses(s, expected):
    got = mod.Solution().isValid(fresh(s))
    check(got, expected, s=s)
