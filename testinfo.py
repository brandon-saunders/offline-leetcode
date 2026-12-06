"""Record what a test fed the solution, what it expected, and what came back.

Tests call the solution through `check` (one call, one answer) or `run_ops` (a design class driven
by a LeetCode-style operation list). Both store the INPUT, EXPECTED and OUTPUT of the latest call;
when the test fails, conftest.py prints them in the "test info" section.

    check(lambda: Solution().twoSum(nums[:], target), [0, 1], inputs={"nums": nums, "target": target})

    run_ops(MinStack, ["MinStack", "push", "getMin"], [[], [-2], []], [None, None, -2])

Linked list, tree, graph and random-pointer nodes print in LeetCode's list format. Values whose
printed form is longer than LARGE_LIMIT characters are left out; the test info then shows where
expected and output first differ, and for run_ops, the steps around the first mismatch.
"""

from __future__ import annotations

import pprint
import reprlib

# Longest printed value shown in full; longer ones are left out of the test info
LARGE_LIMIT = 2000
WIDTH = 100
# Steps shown on each side of the first mismatch when run_ops lists are too large to print
WINDOW = 5

_record: dict | None = None
_case = 0


class Described:
    """An EXPECTED value that is a rule rather than one literal answer, e.g. Described("any valid order")."""

    def __init__(self, text: str):
        self.text = text

    def __repr__(self) -> str:
        return self.text


class Raised:
    """Stands in for an output when the solution raised instead of returning."""

    def __init__(self, exc: BaseException):
        self.exc = exc

    def __repr__(self) -> str:
        message = str(self.exc)
        return f"raised {type(self.exc).__name__}" + (f": {message}" if message else "")


class _NotRun:
    def __repr__(self) -> str:
        return "<not run>"


NOT_RUN = _NotRun()


def reset() -> None:
    """Forget the previous test's record (conftest.py calls this before each test)."""
    global _record, _case
    _record = None
    _case = 0


def current() -> dict | None:
    return _record


def same(output, expected) -> bool:
    """Default comparison: ==, except that None, True and False must match exactly."""
    if expected is None or isinstance(expected, bool):
        return output is expected
    return output == expected


def check(call, expected, *, inputs: dict, valid=None, note: str | None = None):
    """Run call() once, record it for the test info, and fail unless the output is accepted.

    call: zero-argument function that calls the solution and returns its answer. For in-place
        problems, return the mutated argument.
    expected: the answer to show under EXPECTED (one valid answer when several are accepted).
    inputs: argument name -> value, shown under INPUT. Captured before call() runs, so later
        mutation does not change what is shown.
    valid: optional function(output) deciding acceptance. It fails the case by returning a falsy
        value or raising AssertionError (whose message is shown). Default: same(output, expected).
    note: optional line shown under EXPECTED, e.g. "any order".
    """
    __tracebackhide__ = True
    global _record, _case
    _case += 1
    _record = {
        "kind": "check",
        "case": _case,
        "inputs": [(name, _snapshot(value)) for name, value in inputs.items()],
        "expected": _snapshot(expected),
        "note": note,
        "output": None,
        "reason": None,
        "failed": True,
    }
    try:
        output = call()
    except Exception as exc:
        _record["output"] = _snapshot(Raised(exc))
        raise
    _record["output"] = _snapshot(output)

    try:
        ok = valid(output) if valid else same(output, expected)
    except AssertionError as exc:
        # Drop the "assert ..." explanation pytest appends to messages in rewritten test files
        reason = str(exc).split("\nassert ", 1)[0].strip()
        ok, _record["reason"] = False, reason or "the output failed a validity check"
    except Exception as exc:
        ok, _record["reason"] = False, f"the output could not be checked ({type(exc).__name__}: {exc})"
    if not ok:
        raise AssertionError("wrong answer (see test info)")
    _record["failed"] = False
    return output


def run_ops(cls, ops: list[str], args: list[list], expected: list, *, compare=None):
    """Run a LeetCode-style operation list on a design class, record it, and fail on any mismatch.

    ops[0] is the class name and args[0] the constructor arguments; each later op is a method name
    called with the matching args entry. Every op runs even after a mismatch or an exception, so the
    full OUTPUT list can be compared with EXPECTED. If the constructor raises, nothing else runs.
    compare: optional function(op, output, expected) -> bool. Default: same(output, expected).
    """
    __tracebackhide__ = True
    global _record, _case
    _case += 1
    if not (len(ops) == len(args) == len(expected)):
        raise ValueError("run_ops: ops, args and expected must have the same length")
    _record = {
        "kind": "ops",
        "case": _case,
        "ops": _snapshot(ops),
        "args": _snapshot(args),
        "expected": _snapshot(expected),
        "output": None,
        "mismatch": None,
        "failed": True,
    }
    compare = compare or (lambda op, out, exp: same(out, exp))
    outputs: list = []
    oks: list[bool] = []
    first_exc = None
    mismatch = None
    obj = None
    for index, (op, op_args) in enumerate(zip(ops, args)):
        if index > 0 and obj is None:
            outputs.append(NOT_RUN)
            continue
        try:
            result = cls(*op_args) if index == 0 else getattr(obj, op)(*op_args)
        except Exception as exc:
            result = Raised(exc)
            first_exc = first_exc or exc
        if index == 0:
            obj = None if isinstance(result, Raised) else result
            result = result if isinstance(result, Raised) else None
        outputs.append(result)
        ok = not isinstance(result, Raised) and _safe(compare, op, result, expected[index])
        oks.append(ok)
        if not ok and mismatch is None:
            mismatch = index

    _record["output"] = _snapshot(outputs)
    if mismatch is not None:
        _record["mismatch"] = (
            mismatch,
            ops[mismatch],
            _short(args[mismatch]),
            _short(expected[mismatch]),
            _short(outputs[mismatch]),
        )
        # Steps around the first mismatch, shown when the full lists are too large to print
        _record["window"] = [
            (i, ops[i], _short(args[i]), _short(expected[i]), _short(outputs[i]), oks[i])
            for i in range(max(0, mismatch - WINDOW), min(len(ops), mismatch + WINDOW + 1))
        ]
        if first_exc is not None:
            raise first_exc
        raise AssertionError(f"wrong answer at index {mismatch} (see test info)")
    _record["failed"] = False
    return outputs


def _safe(compare, op, output, expected) -> bool:
    try:
        return bool(compare(op, output, expected))
    except Exception:
        return False


# ----------------------------------------------------------------------------- formatting


def _snapshot(value):
    """Plain-data copy (nodes converted) plus its repr, taken now so later mutation does not leak in."""
    plain = to_plain(value)
    text = repr(plain)
    return {"text": text, "plain": plain, "summary": _summary(plain)}


def _short(value) -> str:
    return reprlib.Repr(maxlist=12, maxstring=80, maxother=80).repr(to_plain(value))


def _summary(plain) -> str:
    if isinstance(plain, (list, tuple, dict, set, str)):
        kind = {list: "list", tuple: "tuple", dict: "dict", set: "set", str: "string"}.get(type(plain), "value")
        unit = "characters" if isinstance(plain, str) else "items"
        return f"{kind} of {len(plain):,} {unit}"
    return type(plain).__name__


def to_plain(value, _depth: int = 0):
    """Convert nodes (inside containers too) to LeetCode's list formats; leave other values alone."""
    if isinstance(value, (int, float, str, bool, type(None), Raised, Described, _NotRun)):
        return value
    if isinstance(value, list):
        return [to_plain(v, _depth + 1) for v in value] if _needs_convert(value) else list(value)
    if isinstance(value, tuple):
        return tuple(to_plain(v, _depth + 1) for v in value) if _needs_convert(value) else value
    if isinstance(value, dict):
        return {k: to_plain(v, _depth + 1) for k, v in value.items()}
    if isinstance(value, set):
        return value
    if _is_tree(value):
        return _tree_values(value)
    if hasattr(value, "random") and hasattr(value, "next") and hasattr(value, "val"):
        return _random_list_values(value)
    if hasattr(value, "next") and hasattr(value, "val"):
        return _list_values(value)
    if hasattr(value, "neighbors") and hasattr(value, "val"):
        return _graph_values(value)
    return value


def _needs_convert(items) -> bool:
    for item in items:
        if isinstance(item, (int, float, str, bool, type(None))):
            continue
        return True
    return False


def _is_tree(node) -> bool:
    return hasattr(node, "left") and hasattr(node, "right") and hasattr(node, "val")


class _Cycle(list):
    """A linked list whose tail points back into it; prints the connection after the values."""

    def __init__(self, values, pos):
        super().__init__(values)
        self.pos = pos

    def __repr__(self) -> str:
        return f"{list.__repr__(self)} (tail connects to index {self.pos})"


def _list_values(head):
    seen: dict[int, int] = {}
    values = []
    node = head
    while node is not None:
        if id(node) in seen:
            return _Cycle(values, seen[id(node)])
        seen[id(node)] = len(values)
        values.append(to_plain(node.val))
        node = node.next
    return values


def _random_list_values(head):
    nodes, index = [], {}
    node = head
    while node is not None and id(node) not in index:
        index[id(node)] = len(nodes)
        nodes.append(node)
        node = node.next
    return [[to_plain(n.val), None if n.random is None else index.get(id(n.random), "?")] for n in nodes]


def _tree_values(root):
    values, queue, seen = [], [root], set()
    i = 0
    while i < len(queue):
        node = queue[i]
        i += 1
        if node is None:
            values.append(None)
            continue
        if id(node) in seen:
            values.append("<cycle>")
            continue
        seen.add(id(node))
        values.append(to_plain(node.val))
        queue.append(node.left)
        queue.append(node.right)
    while values and values[-1] is None:
        values.pop()
    return values


def _graph_values(start):
    seen, stack = {id(start): start}, [start]
    while stack:
        node = stack.pop()
        for neighbor in node.neighbors or []:
            if id(neighbor) not in seen:
                seen[id(neighbor)] = neighbor
                stack.append(neighbor)
    nodes = sorted(seen.values(), key=lambda n: n.val)
    return [[neighbor.val for neighbor in node.neighbors or []] for node in nodes]


def _fmt(snap, prefix: str = "") -> list[str]:
    """Lines for one snapshot, `prefix` on the first line and continuation lines aligned under it."""
    if _hidden(snap):
        return [f"{prefix}(too large to show: {snap['summary']})"]
    text = snap["text"]
    if len(prefix) + len(text) > WIDTH and isinstance(snap["plain"], (list, tuple, dict)) and not isinstance(snap["plain"], _Cycle):
        text = pprint.pformat(snap["plain"], width=WIDTH - len(prefix), sort_dicts=False, compact=True)
    lines = text.splitlines() or [""]
    pad = " " * len(prefix)
    return [prefix + lines[0], *(pad + line for line in lines[1:])]


def _hidden(snap) -> bool:
    return len(snap["text"]) > LARGE_LIMIT


LARGE_HEADER = "Large test failed. Values too large to show are left out."


def render(record: dict | None) -> list[str]:
    """The test info lines for a failed test's record (an explanation when there is none)."""
    if record is None or not record["failed"]:
        return ["No solution call failed through check() or run_ops(); see the traceback below."]
    lines: list[str] = []
    if record["case"] > 1:
        lines += [f"Case {record['case']} of this test failed (cases 1-{record['case'] - 1} passed).", ""]

    if record["kind"] == "check":
        snaps = [snap for _, snap in record["inputs"]] + [record["expected"], record["output"]]
        if any(_hidden(snap) for snap in snaps):
            lines += [LARGE_HEADER, ""]
        lines.append("INPUT:")
        for name, snap in record["inputs"]:
            lines += _fmt(snap, f"{name} = ")
        lines += ["", "EXPECTED:", *_fmt(record["expected"])]
        if record["note"]:
            lines.append(f"({record['note']})")
        lines += ["", "OUTPUT:", *_fmt(record["output"])]
        difference = _first_difference(record["expected"], record["output"])
        if difference and (_hidden(record["expected"]) or _hidden(record["output"])):
            lines += ["", difference]
        if record["reason"]:
            lines += ["", f"Failed check: {record['reason']}"]
        return lines

    snaps = [record["ops"], record["args"], record["expected"], record["output"]]
    if any(_hidden(snap) for snap in snaps):
        lines += [LARGE_HEADER, ""]
    if _hidden(record["ops"]) or _hidden(record["args"]):
        lines += ["INPUT:", *_fmt(record["ops"], "operations = "), *_fmt(record["args"], "arguments = ")]
    else:
        lines += ["INPUT:", *_fmt(record["ops"]), *_fmt(record["args"])]
    lines += ["", "EXPECTED:", *_fmt(record["expected"])]
    lines += ["", "OUTPUT:", *_fmt(record["output"])]
    if record["mismatch"]:
        index, op, args, expected, output = record["mismatch"]
        lines += ["", f"First mismatch at index {index:,}: {op}{_call_args(args)} expected {expected}, got {output}"]
        if any(_hidden(snap) for snap in snaps) and record.get("window"):
            window = record["window"]
            lines += ["", f"Steps {window[0][0]:,}-{window[-1][0]:,} around it (* marks a wrong step):"]
            calls = [f"{op}{_call_args(args)}" for _, op, args, _, _, _ in window]
            width = max(len(call) for call in calls)
            for (i, _, _, expected, output, ok), call in zip(window, calls):
                lines.append(f"{' ' if ok else '*'} {i:>7,}  {call:<{width}}  expected {expected}, got {output}")
    return lines


def _call_args(args_repr: str) -> str:
    inner = args_repr[1:-1] if args_repr.startswith("[") and args_repr.endswith("]") else args_repr
    return f"({inner})"


def _first_difference(expected_snap, output_snap) -> str | None:
    """For hidden list/str values: where they first differ, so a large failure still says something."""
    expected, output = expected_snap["plain"], output_snap["plain"]
    if not (isinstance(expected, (list, str, tuple)) and isinstance(output, (list, str, tuple))):
        return None
    for index, (a, b) in enumerate(zip(expected, output)):
        if a != b:
            return f"First difference at index {index:,}: expected {_short(a)}, got {_short(b)}"
    if len(expected) != len(output):
        return f"Lengths differ: expected {len(expected):,} items, got {len(output):,}"
    return None
