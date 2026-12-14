import random
import string

import pytest
from lckit import check, fail, fresh, load

mod = load(__file__)

_rng = random.Random(271)
_alphabet = string.printable + "#,:;|/\\\x00\x1f"
BIG = ["".join(_rng.choice(_alphabet) for _ in range(_rng.randint(0, 200))) for _ in range(200)]

CASES = [
    ["neet", "code", "love", "you"],
    ["we", "say", ":", "yes"],
    [""],                                   # one empty string...
    [],                                     # ...is not the same as no strings
    ["", ""],
    ["", "a", ""],
    ["a,b", "#"],
    ["5#hello", "#", "##", "3#"],           # looks like a length prefix
    ["123", "4", "", "56"],                 # digits only
    ["a b", " ", "  ", "\n", "\t", "line1\nline2"],
    ["\\", "\\n", "\"", "'", "[]", "['x']"],
    ["héllo", "日本語", "🙂"],                # non-ASCII text
    ["x" * 200, "", "y" * 200],
    ["10#aaaaaaaaaa", "1", "0#"],
    BIG,
]


@pytest.mark.parametrize("strs", CASES)
def test_encode_and_decode_strings(strs):
    encoded = mod.Codec().encode(fresh(strs))
    if not isinstance(encoded, str):
        fail(encoded, "encode() must return one str", strs=strs)
    decoded = mod.Codec().decode(encoded)       # a different object: no hidden state allowed
    check(decoded, strs, strs=strs, encoded=encoded)


def test_survives_its_own_output():
    """Feed the codec its own encoded text. Any 'special' separator character your format
    relies on shows up in that text, so a scheme that searches for a separator breaks here."""
    first = mod.Codec().encode(["ab", "cd", "", "ef"])
    if not isinstance(first, str):
        fail(first, "encode() must return one str", strs=["ab", "cd", "", "ef"])
    strs = [first, first + first, first[::-1], *first]
    encoded = mod.Codec().encode(fresh(strs))
    decoded = mod.Codec().decode(encoded)
    check(decoded, strs, strs=strs, encoded=encoded)
