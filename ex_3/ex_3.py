from LL import LL_1, Transition

parsing_table = {
    ("S", "a"): Transition(("a", "A", "B")),
    ("A", "b"): Transition(("b", "C")),
    ("B", "c"): Transition(("c", "A")),
    ("C", "d"): Transition(("d", "D")),
    ("C", "x"): Transition(("x", "J")),
    ("D", "f"): Transition(("f",)),
    ("J", "b"): Transition(("b", "K")),
    ("K", "b"): Transition(("J",)),
    ("K", "c"): Transition(()),
    ("K", ""): Transition(()),
}


def init_example() -> LL_1:
    return LL_1(parsing_table=parsing_table, alphabet={"a", "b", "c", "d", "f", "x"}, start="S")
