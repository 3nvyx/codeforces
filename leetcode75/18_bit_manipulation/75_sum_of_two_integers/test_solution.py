import ast
import inspect

import pytest
from lckit import check, load

mod = load(__file__)

CASES = [
    # (a, b, expected)
    (1, 2, 3),
    (2, 3, 5),
    (0, 0, 0),
    (0, 7, 7),                   # adding zero
    (-9, 0, -9),
    (7, 1, 8),                   # 0111 + 0001: the carry ripples through three columns
    (-2, 3, 1),                  # mixed signs, positive result
    (2, -3, -1),                 # mixed signs, negative result
    (-1, 1, 0),                  # the carry has to fall off the 32-bit edge (loops forever without a mask)
    (-5, -7, -12),               # both negative
    (1000, 1000, 2000),          # top of the range
    (-1000, -1000, -2000),       # bottom of the range
    (1000, -1000, 0),
]


@pytest.mark.parametrize("a, b, expected", CASES)
def test_sum_of_two_integers(a, b, expected):
    got = mod.Solution().getSum(a, b)
    check(got, expected, a=a, b=b)


def test_sum_of_two_integers_many_pairs():
    """About 4,500 pairs spread over the whole range -1000..1000, both orders, all sign mixes."""
    values = sorted(
        set(range(-1000, 1001, 37))
        | {-1000, -999, -513, -512, -2, -1, 0, 1, 2, 511, 512, 999, 1000}
    )
    solution = mod.Solution()
    for a in values:
        for b in values:
            got = solution.getSum(a, b)
            if got != a + b or isinstance(got, bool):
                check(got, a + b, a=a, b=b)


# --------------------------------------------------------------------------- #
# The "no + or -" rule cannot be seen in the output, so this test reads the code.
# --------------------------------------------------------------------------- #

_DUNDERS = {"__add__", "__radd__", "__iadd__", "__sub__", "__rsub__", "__isub__"}
_OPERATOR_FUNCS = {"add", "sub", "iadd", "isub"} | _DUNDERS


def _only_number_literals(node):
    """True for -1, 2**31 - 1, (1 << 32) - 1: arithmetic on literals, no variable involved."""
    if isinstance(node, ast.Constant):
        return isinstance(node.value, (int, float))
    if isinstance(node, ast.UnaryOp):
        return _only_number_literals(node.operand)
    if isinstance(node, ast.BinOp):
        return _only_number_literals(node.left) and _only_number_literals(node.right)
    return False


def _code_behind_get_sum(tree):
    """Solution.getSum plus every function/method in the file that it refers to, directly or
    through another helper. Falls back to the whole file if getSum is defined some other way."""
    get_sum = None
    for node in tree.body:
        if isinstance(node, ast.ClassDef) and node.name == "Solution":
            for item in node.body:
                if isinstance(item, ast.FunctionDef) and item.name == "getSum":
                    get_sum = item
    if get_sum is None:
        return [tree]

    defs = {}
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            defs.setdefault(node.name, []).append(node)

    reached, todo = [], [get_sum]
    while todo:
        func = todo.pop()
        if any(func is seen for seen in reached):
            continue
        reached.append(func)
        for node in ast.walk(func):
            name = getattr(node, "id", None) if isinstance(node, ast.Name) else getattr(node, "attr", None)
            todo.extend(defs.get(name, []))
    return reached


def _rule_violations(module):
    source = inspect.getsource(module)
    tree = ast.parse(source)

    operator_modules, operator_names = set(), {}       # `import operator as op`, `from operator import add`
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            operator_modules |= {a.asname or a.name for a in node.names if a.name == "operator"}
        elif isinstance(node, ast.ImportFrom) and node.module == "operator":
            operator_names.update(
                {a.asname or a.name: a.name for a in node.names if a.name in _OPERATOR_FUNCS}
            )

    found = set()
    for func in _code_behind_get_sum(tree):
        for node in ast.walk(func):
            what = None
            if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub)):
                if not _only_number_literals(node):
                    what = "the + operator" if isinstance(node.op, ast.Add) else "the - operator"
            elif isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Add, ast.Sub)):
                what = "+=" if isinstance(node.op, ast.Add) else "-="
            elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
                if node.func.id in ("sum", "eval", "exec"):
                    what = f"{node.func.id}()"
            elif isinstance(node, ast.Attribute):
                owner = node.value.id if isinstance(node.value, ast.Name) else None
                if owner in operator_modules and node.attr in _OPERATOR_FUNCS:
                    what = f"operator.{node.attr}"
                elif node.attr in _DUNDERS or node.attr == "fsum":
                    what = node.attr
            elif isinstance(node, ast.Name) and node.id in operator_names:
                what = f"operator.{operator_names[node.id]}"
            if what:
                found.add((node.lineno, what))

    lines = source.splitlines()
    return [(lineno, what, lines[lineno - 1].strip()) for lineno, what in sorted(found)]


def test_sum_of_two_integers_uses_no_plus_or_minus():
    # A solution has to work before its style is judged (this also keeps the empty stub failing).
    check(mod.Solution().getSum(1, 2), 3, a=1, b=2)

    violations = _rule_violations(mod)
    if violations:
        report = ["Rule broken: getSum must not use + or - (in any form). Found:"]
        report += [f"    line {lineno}: {what:<15} {code}" for lineno, what, code in violations]
        report.append("Build the sum from bit operations only: & | ^ ~ << >>   (./lc hint 75)")
        pytest.fail("\n".join(report), pytrace=False)
