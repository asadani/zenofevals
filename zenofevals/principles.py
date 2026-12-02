"""The principles as structured data."""

from dataclasses import dataclass
from typing import Dict, List, Tuple

THEMES: Dict[str, str] = {
    'define': 'Define',
    'build': 'Build',
    'run': 'Run',
    'interpret': 'Interpret',
}


@dataclass(frozen=True)
class Principle:
    number: int
    text: str
    explanation: str
    theme: str
    do: str
    dont: str


PRINCIPLES: Tuple[Principle, ...] = (
    Principle(
        1, 'Know what good looks like before you measure it.',
        'Write down what a correct, useful output looks like before you build or tune. Without it, every result looks "pretty good".',
        'define',
        do='Write acceptance criteria and a handful of graded examples first.',
        dont='Decide what counts as success after seeing the outputs.',
    ),
    Principle(
        2, "Your users' tasks are better than someone else's benchmark.",
        "Public benchmarks measure someone else's problem. Build evals from the tasks your users actually bring.",
        'define',
        do='Sample real, anonymized requests into your eval set.',
        dont='Choose a model on leaderboard rank alone.',
    ),
    Principle(
        3, 'Blend the scores and you blend away the failures.',
        'A single average hides trade-offs: a system can get more helpful and less safe while its score stays flat. Track completion, correctness, safety and refusals separately.',
        'define',
        do='Report task success and harmful-output rate as separate numbers.',
        dont='Ship because a single "quality score" went up 2%.',
    ),
    Principle(
        4, 'Real is better than synthetic, though synthetic fills the gaps.',
        "Real cases capture the mess users bring; synthetic cases cover rare and risky situations you haven't seen yet. Start real, then fill the gaps on purpose.",
        'build',
        do="Start from real cases, then generate edge cases for scenarios you're missing.",
        dont='Build the whole set from model-generated questions.',
    ),
    Principle(
        5, 'Every failure is a test case waiting to be written.',
        "When something goes wrong in production, add it to the eval set so it can't quietly come back.",
        'build',
        do='Turn each bug report into a regression case.',
        dont='Patch the prompt and move on without a test.',
    ),
    Principle(
        6, 'Let code grade what code can.',
        "Exact checks—does it parse, does the test pass, does the number match—are cheap, fast and reliable. Use model graders only for judgments code can't make, and validate them.",
        'build',
        do='Check JSON validity and field values with code.',
        dont='Ask a model whether the JSON is valid.',
    ),
    Principle(
        7, 'An eval you trained on is a memory test.',
        'If eval cases leak into prompts, few-shot examples or fine-tuning data, the score measures recall, not ability. Keep a held-out set that nothing is tuned on.',
        'build',
        do='Keep a locked test set apart from the examples you iterate on.',
        dont='Paste failing eval cases into the prompt as examples and celebrate the gain.',
    ),
    Principle(
        8, 'If it could move the score, rerun the evals.',
        'Prompts, models, tools, retrieval data and parameters all change behavior. Rerun the relevant evals whenever one of them changes.',
        'run',
        do='Run evals in CI on every prompt or model change.',
        dont='Upgrade the model version on a Friday without re-running anything.',
    ),
    Principle(
        9, 'One run finds a case; many runs find a pattern.',
        "A single run can reveal a bug, but model outputs vary, so it can't show reliability. Repeat runs and report the spread, not just the best result.",
        'run',
        do='Run each case several times and report the pass rate with its spread.',
        dont='Compare two prompts on one run each.',
    ),
    Principle(
        10, 'Quality without cost and latency is half a measure.',
        "A better answer that's ten times slower or more expensive may be a worse product. Measure cost and latency next to quality.",
        'run',
        do='Report accuracy, cost per task and p95 latency together.',
        dont='Switch to a model that gains 1% accuracy at triple the cost without noticing.',
    ),
    Principle(
        11, 'Grade the grader.',
        'Model graders have biases—toward length, style and outputs like their own. Check their judgments against human labels before you trust them.',
        'interpret',
        do='Have humans grade a sample and measure agreement with the model grader.',
        dont='Trust a judge model because its scores look reasonable.',
    ),
    Principle(
        12, 'Averages hide what transcripts reveal.',
        'Read actual outputs—failures and a sample of passes—and break scores down by kind of task. The average can rise while an important slice gets worse.',
        'interpret',
        do='Read a sample of transcripts every release and slice scores by category.',
        dont='Look only at the dashboard number.',
    ),
    Principle(
        13, "A saturated eval can guard, but it can't guide.",
        'When everything passes, an eval still catches regressions but no longer shows how to improve. Keep it as a guard and add harder cases to lead the way.',
        'interpret',
        do='Keep the saturated suite in CI and build a harder one.',
        dont='Mistake 100% on an easy suite for a finished system.',
    ),
)


def by_theme(theme: str) -> List[Principle]:
    """Return the principles in one theme (define, build, run, interpret)."""
    if theme not in THEMES:
        raise ValueError("unknown theme %r; choose from %s" % (theme, ", ".join(THEMES)))
    return [p for p in PRINCIPLES if p.theme == theme]


def get(number: int) -> Principle:
    """Return a principle by its stable number."""
    for p in PRINCIPLES:
        if p.number == number:
            return p
    raise KeyError(number)
