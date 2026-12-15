from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Transition:
    push: tuple[str, ...] = ()


class LL:
    def __init__(
        self, parsing_table: dict[tuple[str, frozenset[str]], Transition], alphabet: set[str], start: str
    ) -> None:
        self.parsing_table: dict[tuple[str, frozenset[str]], Transition] = parsing_table
        self.alphabet: set[str] = alphabet
        self.start: str = start

    def check(self, text: str, verbose: bool = False) -> bool:
        stack: list[str] = [self.start]
        for symbol in text:
            if symbol not in self.alphabet:
                return False

            if not self.step(stack, symbol, verbose):
                return False

        while stack:
            if not self.step(stack, "", verbose):
                return False
        return True

    def step(self, stack: list[str], symbol: str, verbose: bool = False) -> bool:
        while stack:
            top = stack.pop()
            if top == symbol:
                if verbose:
                    print(f"Matched terminal: {symbol}")
                return True
            elif (top, frozenset([symbol])) in self.parsing_table:
                transition = self.parsing_table[(top, frozenset([symbol]))]
                if transition == Transition():
                    transition = Transition(("ε",))
                else:
                    stack.extend(reversed(transition.push))
                if verbose:
                    print(f"Expanding non-terminal: {top} -> {transition.push}")
            else:
                return False
        return symbol == ""
