"""Synthetic library example. No external service or active loan system."""
from dataclasses import dataclass
from random import Random


@dataclass(frozen=True)
class Rule:
    key: str
    audience: str
    item: str
    start: int
    end: int | None
    days: int
    vector: tuple[int, int]
    passage: str


RULES = (
    Rule("A", "student", "camera", 1, 10, 7, (5, 1),
         "Student cameras may be extended by seven days."),
    Rule("B", "staff", "camera", 1, None, 7, (4, 2),
         "Staff cameras may be extended by seven days."),
    Rule("C", "student", "camera", 10, None, 2, (3, 1),
         "Student cameras may be extended by two days."),
    Rule("D", "student", "book", 1, None, 7, (2, 2),
         "Student books may be extended by seven days."),
)


def retrieve(rules, audience, day, query=(2, 1)):
    visible = [r for r in rules if r.audience == audience
               and r.start <= day and (r.end is None or day < r.end)]
    def key(r):
        score = sum(a*b for a, b in zip(query, r.vector, strict=True))
        return -score, r.key
    return sorted(visible, key=key)


def language(context):
    return {"DEFER", "LOOKUP"} | {
        f"{r.key}:{d}" for r in context for d in (2, 7)
    }


def generate(context, rng, weights=None):
    """Sample a character at a time under a finite output language."""
    legal = language(context)
    prefix = ""
    while prefix not in legal:  # no legal string prefixes another
        options = sorted({word[len(prefix)] for word in legal
                          if word.startswith(prefix)})
        scores = [1 if weights is None else weights.get(c, 0)
                  for c in options]
        if sum(scores) == 0:
            return "DEFER"
        prefix += rng.choices(options, weights=scores, k=1)[0]
    return prefix


def check(reply, context, applicable):
    if type(reply) is not str or reply not in language(context):
        return "format or source"
    if reply == "DEFER":
        return "abstained"
    if reply == "LOOKUP":
        return "no further narrowing"
    if len(applicable) != 1:
        return "no unique rule"
    source, days = reply.split(":")
    rule = applicable[0]
    if rule.key != source:
        return "wrong item"
    if str(rule.days) != days:
        return "wrong period"
    return "draft"


def replay(events, rules=RULES, item="camera", audience="student",
           day=10, tokens=250, milliseconds=500, k=2):
    """Replay (reply, token use, elapsed ms) records, with no live calls."""
    for n in (day, tokens, milliseconds, k):
        if type(n) is not int or n < 0:
            raise ValueError("use non-negative integers")
    if len({r.key for r in rules}) != len(rules):
        raise ValueError("ambiguous register identifiers")
    eligible = retrieve(rules, audience, day)
    applicable = [r for r in eligible if r.item == item]
    context = eligible[:k]
    history = []
    def finish(reason):
        return {"result": reason, "records": history,
                "tokens_left": tokens, "ms_left": milliseconds}
    stream = iter(events)
    for _ in range(2):
        if not context:
            return finish("no context")
        if tokens < 120 or milliseconds < 250:
            return finish("reservation unavailable")
        event = next(stream, None)
        if event is None:
            return finish("no recorded reply")
        reply, used, elapsed = event
        if any(type(n) is not int or n < 0 for n in (used, elapsed)):
            raise ValueError("invalid usage record")
        tokens -= used
        milliseconds -= elapsed
        history.append(([r.key for r in context], reply, used, elapsed))
        if used > 120 or elapsed > 250:
            return finish("call limit exceeded")
        if reply == "LOOKUP":
            smaller = [r for r in context if r.item == item]
            if len(smaller) < len(context):
                context = smaller
                continue
        return finish(check(reply, context, applicable))
    return finish("call limit reached")


EVENTS = [("LOOKUP", 94, 210), ("C:2", 105, 230)]
if __name__ == "__main__":
    print(replay(EVENTS))
    print(replay(EVENTS, tokens=210))
    context = retrieve(RULES, "student", 10)[:2]
    rng = Random(23)
    print("Character sampler:", [generate(context, rng) for _ in range(8)])
