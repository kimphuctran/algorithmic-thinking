def evaluate(inputs, gates):
    """Evaluate an ordered NAND circuit on known input bits."""
    wires = list(inputs)
    for left, right in gates:
        wires.append(1 - wires[left] * wires[right])
    return wires[-1]


disagreement = [(0, 1), (0, 2), (1, 2), (3, 4)]
assert evaluate((0, 1), disagreement) == 1
