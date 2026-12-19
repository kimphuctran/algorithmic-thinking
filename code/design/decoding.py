"""Two different questions on a small tree. No language model or network."""
from math import log, sqrt
from random import Random
from collections import Counter

model = {"": {"A": .60, "B": .40},
         "A": {"x": .51, "y": .49},
         "B": {"x": .10, "y": .90}}
reward = {"Ax": .1, "Ay": 1., "Bx": .4, "By": .6}


def beam(model, width, depth):
    live = [(0., "")]
    trace = []
    for _ in range(depth):
        children = [(s + log(p), prefix + token)
                    for s, prefix in live
                    for token, p in model[prefix].items()
                    if p > 0]
        children.sort(key=lambda pair: (-pair[0], pair[1]))
        live = children[:width]
        trace.append(live)
    return trace


def uct(model, rewards, rounds, seed=17, c=sqrt(2)):
    """UCT with one expansion and a model-weighted rollout."""
    rng = Random(seed)
    visits, total = Counter(), Counter()
    best = (-float("inf"), "")
    history = []
    for _ in range(rounds):
        prefix, tree_path = "", [""]
        while prefix in model:
            children = [prefix+t for t in model[prefix]]
            fresh = [x for x in children if not visits[x]]
            if fresh:
                prefix = fresh[0]
                tree_path.append(prefix)
                break
            def score(child):
                n = visits[child]
                bonus = c * sqrt(log(visits[prefix]) / n)
                return total[child] / n + bonus
            prefix = max(children, key=score)
            tree_path.append(prefix)
        leaf = prefix
        while leaf in model:
            probs = model[leaf]
            weights = list(probs.values())
            leaf += rng.choices(list(probs), weights=weights)[0]
        payoff = rewards[leaf]
        best = max(best, (payoff, leaf))
        for node in tree_path:
            visits[node] += 1
            total[node] += payoff
        history.append((tuple(tree_path), leaf, payoff))
    return best, visits, total, history


if __name__ == "__main__":
    for width in (1, 2):
        print(width, beam(model, width, 2))
    best, visits, total, history = uct(model, reward, 32)
    print("First six rollouts", history[:6])
    print("Best observed", best, "visits", visits, "sums", total)
