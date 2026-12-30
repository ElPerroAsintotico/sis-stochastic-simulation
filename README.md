# Five initial cases, two very different outcomes

Our classroom model starts with five infected students in a closed population of 2,000. The deterministic curve approaches 286. In **477 of the original 1,000 simulations**, the count reached zero before the observation window closed.

![Selected stochastic trajectories and the deterministic SIS solution. Some trajectories stop at zero, while others fluctuate near the equilibrium.](paths.png)

## Repeat the experiment

```sh
python3 sis.py
python3 sis.py --runs 1000 --seed 42
```

The first command runs 20 trajectories as a quick check. The second runs a fresh, seeded experiment. With Python 3.12 it produced **447 extinctions in 1,000 runs**. The original report and the rerun use different random draws. With a probability near one half, the standard error of one batch of 1,000 runs is about 1.6 percentage points.

## What the two calculations represent

The deterministic SIS equation tracks a continuous quantity. With the exercise parameters, its positive equilibrium is $2000(1-0.6/0.7)$. Starting above zero, the solution cannot reach zero in finite time.

[sis.py](sis.py) also implements a Gillespie simulation. The count changes by one at each event. As soon as the last infected student recovers there is no way for a new infection to enter. The simulation stops at zero or at time 200, whichever comes first.

The graph shows a small selection of fresh trajectories. The model assumes homogeneous mixing and immediate return to susceptibility. It is a mathematical exercise about randomness and finite observation windows. It uses no health records or fitted outbreak data.
