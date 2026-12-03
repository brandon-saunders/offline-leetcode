"""Helpers for the debug blocks at the bottom of problem.py files (`run <problem> -d`).

Each builder takes the node class defined in the problem file, so the nodes it returns are
exactly the type your solution expects.
"""

from __future__ import annotations

from collections import deque


# --- Singly linked lists (.val, .next) ---

def build_list(node_cls, values, pos=-1):
    """Build a linked list from values; if pos >= 0, link the tail back to node `pos` (cycle)."""
    nodes = [node_cls(value) for value in values]
    for node, following in zip(nodes, nodes[1:]):
        node.next = following
    if nodes and pos >= 0:
        nodes[-1].next = nodes[pos]
    return nodes[0] if nodes else None


def list_values(head, limit=10_000):
    """Return list values in order (stops after `limit` nodes in case of a cycle)."""
    values = []
    while head is not None and len(values) < limit:
        values.append(head.val)
        head = head.next
    return values


# --- Binary trees (.val, .left, .right, optional .parent) ---

def build_tree(node_cls, values):
    """Build a tree from LeetCode level-order values (None = missing child)."""
    if not values or values[0] is None:
        return None
    root = node_cls(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        for side in ("left", "right"):
            if i < len(values) and values[i] is not None:
                child = node_cls(values[i])
                setattr(node, side, child)
                if hasattr(child, "parent"):
                    child.parent = node
                queue.append(child)
            i += 1
    return root


def tree_values(root):
    """Return LeetCode level-order values with trailing Nones trimmed."""
    values, queue = [], deque([root])
    while queue:
        node = queue.popleft()
        if node is None:
            values.append(None)
            continue
        values.append(node.val)
        queue.append(node.left)
        queue.append(node.right)
    while values and values[-1] is None:
        values.pop()
    return values


def find_node(root, value):
    """Return the first tree node holding `value`, or None."""
    stack = [root]
    while stack:
        node = stack.pop()
        if node is None:
            continue
        if node.val == value:
            return node
        stack.extend((node.left, node.right))
    return None


# --- Problem-specific structures ---

def build_graph(node_cls, adj_list):
    """Build an undirected graph from a 1-indexed adjacency list; return node 1."""
    nodes = [node_cls(i + 1) for i in range(len(adj_list))]
    for node, neighbors in zip(nodes, adj_list):
        node.neighbors = [nodes[n - 1] for n in neighbors]
    return nodes[0] if nodes else None


def graph_values(node):
    """Return the adjacency list (ordered by node value) of the graph reachable from node."""
    if node is None:
        return []
    seen, queue = {node.val: node}, deque([node])
    while queue:
        current = queue.popleft()
        for neighbor in current.neighbors:
            if neighbor.val not in seen:
                seen[neighbor.val] = neighbor
                queue.append(neighbor)
    return [[n.val for n in seen[val].neighbors] for val in sorted(seen)]


def build_random_list(node_cls, pairs):
    """Build a list from [val, random_index] pairs (copy list with random pointer)."""
    nodes = [node_cls(val) for val, _ in pairs]
    for i, (_, random_index) in enumerate(pairs):
        nodes[i].next = nodes[i + 1] if i + 1 < len(nodes) else None
        nodes[i].random = nodes[random_index] if random_index is not None else None
    return nodes[0] if nodes else None


def random_list_values(head):
    """Return [val, random_index] pairs for a list with random pointers."""
    nodes = []
    while head is not None:
        nodes.append(head)
        head = head.next
    index = {id(node): i for i, node in enumerate(nodes)}
    return [[node.val, index.get(id(node.random))] for node in nodes]


def build_multilevel(node_cls, values):
    """Build a multilevel doubly linked list from LeetCode's serialized format."""
    head, previous_level, i = None, None, 0
    while i < len(values):
        offset = 0
        while previous_level is not None and i < len(values) and values[i] is None:
            offset += 1
            i += 1
        level = []
        while i < len(values) and values[i] is not None:
            level.append(node_cls(values[i], None, None, None))
            i += 1
        i += 1  # skip the None that ends this level
        for left, right in zip(level, level[1:]):
            left.next, right.prev = right, left
        if previous_level is None:
            head = level[0] if level else None
        elif level:
            previous_level[offset].child = level[0]
        previous_level = level
    return head


def build_nested(nested_cls, values):
    """Convert a nested Python list like [[1, 1], 2] into a list of NestedInteger objects."""
    def convert(value):
        return nested_cls(value if isinstance(value, int) else [convert(v) for v in value])

    return [convert(value) for value in values]
