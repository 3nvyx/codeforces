import pytest
from lckit import check, fresh, load

mod = load(__file__)

# Large inputs are built here, outside the timed test.
_HALF = "ab, c1! " * 12_500                                  # 100,000 characters
BIG_TRUE = _HALF + _HALF[::-1]                               # 200,000: an exact mirror image
# Same, but the "1" right after the centre becomes "2": the two middle characters differ.
BIG_FALSE = _HALF + _HALF[::-1].replace("1", "2", 1)
BIG_SYMBOLS = "?!" * 100_000                                 # nothing counts -> True

CASES = [
    # (s, expected)
    ("A man, a plan, a canal: Panama", True),
    ("race a car", False),
    (" ", True),
    ("0P", False),                 # digits count; a letters-only filter sees just "P"
    ("a", True),
    (".,", True),                  # only symbols; inner skip loops must not run off the end
    ("ab_a", True),                # "_" is not alphanumeric (regex \W would keep it)
    ("aA", True),                  # case is ignored
    ("ab", False),
    ("12321", True),
    ("1231", False),
    ("No 'x' in Nixon", True),
    (BIG_TRUE, True),
    (BIG_FALSE, False),            # mismatch only at the very centre
    (BIG_SYMBOLS, True),
]


def _id(value):
    """Keep the 200,000-character inputs out of the test id."""
    if isinstance(value, str) and len(value) > 40:
        return f"{len(value)}_chars"
    return None


@pytest.mark.parametrize("s, expected", CASES, ids=_id)
def test_valid_palindrome(s, expected):
    got = mod.Solution().isPalindrome(fresh(s))
    check(got, expected, s=s)
