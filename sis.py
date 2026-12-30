"""Closed, homogeneous SIS model from a classroom exercise."""

import argparse
from collections.abc import Iterator
from dataclasses import dataclass
from math import exp
from random import Random


@dataclass(frozen=True)
class Model:
    size: int = 2000
    beta: float = 0.7
    recovery: float = 0.6

    def deterministic(self, initial: int, time: float) -> float:
        """Closed-form solution to the deterministic SIS equation."""
        if initial == 0:
            return 0.0
        growth = self.beta - self.recovery
        if growth == 0:
            return initial / (1 + self.beta * initial * time / self.size)
        capacity = self.size * growth / self.beta
        return capacity / (1 + (capacity / initial - 1) * exp(-growth * time))

    def path(
        self, initial: int, horizon: float, rng: Random
    ) -> Iterator[tuple[float, int]]:
        """Generate events until the observation window closes or I reaches zero."""
        t, infected = 0.0, initial
        yield t, infected
        while infected:
            up = self.beta * (self.size - infected) * infected / self.size
            total = up + self.recovery * infected
            t += rng.expovariate(total)
            if t > horizon:
                return
            infected += 1 if rng.random() * total < up else -1
            yield t, infected

    def extinct(self, rng: Random) -> bool:
        return any(count == 0 for _, count in self.path(5, 200, rng))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=int, default=20)
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()
    if args.runs < 1:
        parser.error("--runs must be positive")
    model, rng = Model(), Random(args.seed)
    extinct = sum(model.extinct(rng) for _ in range(args.runs))
    print(f"Deterministic I(200): {model.deterministic(5, 200):.2f}")
    print(f"Extinct by t=200: {extinct}/{args.runs} (seed {args.seed})")
