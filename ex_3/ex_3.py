from LL import LL, Transition

parsing_table = {
    ("S", frozenset({"a"})): Transition(("a", "A", "B")),
    ("A", frozenset({"b"})): Transition(("b", "C")),
    ("B", frozenset({"c"})): Transition(("c", "A")),
    ("C", frozenset({"d"})): Transition(("d", "D")),
    ("C", frozenset({"x"})): Transition(("x", "J")),
    ("D", frozenset({"f"})): Transition(("f",)),
    ("J", frozenset({"b"})): Transition(("b", "K")),
    ("K", frozenset({"b"})): Transition(("J",)),
    ("K", frozenset({"c"})): Transition(()),
    ("K", frozenset({""})): Transition(()),
}


def init_example() -> LL:
    return LL(parsing_table=parsing_table, alphabet={"a", "b", "c", "d", "f", "x"}, start="S")
