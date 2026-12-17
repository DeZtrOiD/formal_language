from LR import SLR, Action, Transition


RULES = {
    1: ("S", ["a", "A", "B"]),
    2: ("A", ["b", "C"]),
    3: ("B", ["c", "A"]),
    4: ("C", ["d", "D"]),
    5: ("C", ["x", "J"]),
    6: ("D", ["f"]),
    7: ("J", ["J", "b"]),
    8: ("J", ["b"]),
}

ALPHABET = {"a", "b", "c", "d", "f", "x"}

TABLE = {
    # ACCEPT
    ("S_0", ""): Transition(Action.ACCEPT),
    # SHIFT
    ("⊥", "a"): Transition(Action.SHIFT, push="a_1"),
    ("a_1", "b"): Transition(Action.SHIFT, push="b_2"),
    ("A_1", "c"): Transition(Action.SHIFT, push="c_3"),
    ("b_2", "d"): Transition(Action.SHIFT, push="d_4"),
    ("b_2", "x"): Transition(Action.SHIFT, push="x_5"),
    ("c_3", "b"): Transition(Action.SHIFT, push="b_2"),
    ("d_4", "f"): Transition(Action.SHIFT, push="f_6"),
    ("x_5", "b"): Transition(Action.SHIFT, push="b_8"),
    ("J_7", "b"): Transition(Action.SHIFT, push="b_7"),
    # REDUCE
    ("B_1", ""): Transition(Action.REDUCE, pop_count=3, rule_id=1),
    ("C_2", ""): Transition(Action.REDUCE, pop_count=2, rule_id=2),
    ("C_2", "c"): Transition(Action.REDUCE, pop_count=2, rule_id=2),
    ("A_3", ""): Transition(Action.REDUCE, pop_count=2, rule_id=3),
    ("D_4", ""): Transition(Action.REDUCE, pop_count=2, rule_id=4),
    ("D_4", "c"): Transition(Action.REDUCE, pop_count=2, rule_id=4),
    ("J_5", ""): Transition(Action.REDUCE, pop_count=2, rule_id=5),
    ("f_6", ""): Transition(Action.REDUCE, pop_count=1, rule_id=6),
    ("f_6", "c"): Transition(Action.REDUCE, pop_count=1, rule_id=6),
    ("b_7", ""): Transition(Action.REDUCE, pop_count=2, rule_id=7),
    ("b_7", "c"): Transition(Action.REDUCE, pop_count=2, rule_id=7),
    ("b_7", "b"): Transition(Action.REDUCE, pop_count=2, rule_id=7),
    ("b_8", ""): Transition(Action.REDUCE, pop_count=1, rule_id=8),
    ("b_8", "c"): Transition(Action.REDUCE, pop_count=1, rule_id=8),
    ("b_8", "b"): Transition(Action.REDUCE, pop_count=1, rule_id=8),
}

# REDUCE
GOTO = {
    ("⊥", "S"): "S_0",
    ("a_1", "A"): "A_1",
    ("A_1", "B"): "B_1",
    ("b_2", "C"): "C_2",
    ("c_3", "A"): "A_3",
    ("d_4", "D"): "D_4",
    ("x_5", "J"): "J_5",
    ("J_7", "J"): "J_7",
}


def init_ex4() -> SLR:
    return SLR(ALPHABET, RULES, TABLE, GOTO)
