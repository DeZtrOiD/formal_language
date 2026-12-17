from dataclasses import dataclass
from enum import Enum, auto


class Action(Enum):
    SHIFT = auto()
    REDUCE = auto()
    ACCEPT = auto()


@dataclass(frozen=True)
class Transition:
    action: Action
    push: str | None = None
    pop_count: int = 0
    rule_id: int | None = None


class SLR:
    def __init__(
        self,
        alphabet: set[str],
        rules: dict[int, tuple[str, list[str]]],
        table: dict[tuple[str, str], Transition],
        goto: dict[tuple[str, str], str],
        start: str = "⊥",
    ) -> None:
        self.alphabet = frozenset(alphabet)
        self.rules = rules
        self.table = table
        self.goto = goto
        self.start = start

    def check(self, text: str, verbose: bool = False) -> tuple[bool, list[int]]:
        if not set(text) <= self.alphabet:
            return False, []

        stack: list[str] = [self.start]
        pos = 0
        output: list[int] = []

        while True:
            top = stack[-1]
            sym = text[pos] if pos < len(text) else ""
            tr = self.table.get((top, sym))

            if verbose:
                self._log(stack, text[pos:], tr)

            if tr is None:
                return False, output

            match tr.action:
                case Action.SHIFT:
                    stack.append(tr.push)
                    pos += 1

                case Action.REDUCE:
                    del stack[-tr.pop_count :]
                    lhs, _ = self.rules[tr.rule_id]
                    push = self.goto.get((stack[-1], lhs))
                    if push is None:
                        return False, output
                    stack.append(push)
                    output.append(tr.rule_id)

                case Action.ACCEPT:
                    return True, output

    def _log(self, stack: list[str], rest: str, tr: Transition | None) -> None:
        if tr is None:
            action_str = "ERROR"
        else:
            match tr.action:
                case Action.SHIFT:
                    action_str = f"SHIFT {tr.push}"
                case Action.REDUCE:
                    action_str = f"REDUCE {tr.rule_id} (pop {tr.pop_count})"
                case Action.ACCEPT:
                    action_str = "ACCEPT"
        print(f"{''.join(stack):<20} | {rest:<15} | {action_str}")
