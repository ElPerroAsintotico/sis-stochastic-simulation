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

## Work through the first event

With $I$ infected students out of $N$, the rates of infection and recovery are

$$
u = 0.7 (N-I)I/N, \qquad d = 0.6I.
$$

At $I=5$ the rates are 3.49125 and 3. The simulation draws a waiting time from an exponential distribution with rate $u+d$. If the next event falls beyond the observation window, the run ends. For an event inside the window, the probability of infection is $u/(u+d)$, about 53.8%. The remaining probability goes to recovery. Then the rates have to be recomputed for the new count.

The differential equation follows the drift $u-d$. At the start that drift is positive, yet the very next event has roughly a 46% chance of being a recovery. Several early recoveries can eliminate the outbreak altogether. This is also why averaging only the surviving paths answers a different question from averaging every path, including the zeros.

The graph shows a small selection of fresh trajectories. The model assumes homogeneous mixing and immediate return to susceptibility. It is a mathematical exercise about randomness and finite observation windows. It uses no health records or fitted outbreak data.
