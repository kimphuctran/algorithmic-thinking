from collections import namedtuple
Job = namedtuple("Job", "code start end benefit")

def ordered(jobs):
    # The caller supplies valid jobs with distinct codes.
    return sorted(jobs, key=lambda j: (j.end, j.code))


def most_jobs(jobs):
    """Maximise the count by earliest finish."""
    chosen = []
    for j in ordered(jobs):
        if not chosen or j.start >= chosen[-1].end:
            # Only the last finish time is needed.
            chosen.append(j)
    return chosen
