# zenofevals

[![CI](https://github.com/asadani/zenofevals/actions/workflows/ci.yml/badge.svg)](https://github.com/asadani/zenofevals/actions/workflows/ci.yml)
[![PyPI](https://img.shields.io/pypi/v/zenofevals)](https://pypi.org/project/zenofevals/)

### The Zen of Evals: principles for measuring whether an AI system actually works.

Every change to a prompt, model or tool is a guess until an eval says otherwise. These principles cover how to define, build, run and interpret evals.

`import this` gave Python a shared mindset. `import zenofevals` does the same for this corner of AI engineering: 13 short principles you can remember, cite by number and argue about.

```bash
pip install zenofevals         # or: uv pip install zenofevals / uv add zenofevals
uvx zenofevals --random        # run the CLI without installing (uv)
```

```python
>>> import zenofevals
The Zen of Evals, by Anuj Sadani

1. Know what good looks like before you measure it.
2. Your users' tasks are better than someone else's benchmark.
...
```

---

## The principles

Numbers are stable across releases, so "see principle 3" in a review always means the same thing.

### Define
1. Know what good looks like before you measure it.
2. Your users' tasks are better than someone else's benchmark.
3. Blend the scores and you blend away the failures.

### Build
4. Real is better than synthetic, though synthetic fills the gaps.
5. Every failure is a test case waiting to be written.
6. Let code grade what code can.
7. An eval you trained on is a memory test.

### Run
8. If it could move the score, rerun the evals.
9. One run finds a case; many runs find a pattern.
10. Quality without cost and latency is half a measure.

### Interpret
11. Grade the grader.
12. Averages hide what transcripts reveal.
13. A saturated eval can guard, but it can't guide.

Every principle comes with an explanation and a concrete do/don't example: `zenofevals --examples`.

---

## Usage

### On import

```python
import zenofevals               # prints the principles
from zenofevals import verbose  # prints them with explanations
```

Set `ZENOFEVALS_QUIET=1` to import without printing.

### Command line

```bash
zenofevals               # the principles
zenofevals --verbose     # with explanations
zenofevals --examples    # with a do/don't example for each
zenofevals --themes      # grouped by theme
zenofevals -n 3          # one principle in full
zenofevals --random      # one at random: a daily reminder for your shell profile
zenofevals --checklist   # Markdown checklist for PRs and agent instructions
zenofevals --json        # machine-readable
```

`python -m zenofevals` works the same way.

### As data

```python
import os; os.environ["ZENOFEVALS_QUIET"] = "1"
import zenofevals

zenofevals.get(3).text            # "Blend the scores and you blend away the failures."
zenofevals.by_theme("define")    # list of Principle objects
[p.text for p in zenofevals.PRINCIPLES]
```

---

## Putting it into your workflow

A slogan is not a process. The principles help most where decisions are made:

- **Pull requests.** Paste `zenofevals --checklist` into `.github/pull_request_template.md`. Reviewers can then point to a principle by number.
- **Coding agents.** Add the checklist (or `zenofevals --themes`) to `AGENTS.md`, `CLAUDE.md` or your editor's rules file, so your agent works by the same standard you review by.
- **Onboarding.** `zenofevals --examples` is a short read for anyone new to the team's approach.

---

## What this is, and isn't

- It **is** a compact, opinionated philosophy and a shared vocabulary for teams.
- It **isn't** a linter, a framework or a replacement for engineering judgment.
- It's **vendor-neutral**: no principle depends on a particular model, framework or vendor.

---

## Contributing

The principles should evolve through discussion, not by decree. Propose a new principle, a rewording or a better example by opening an issue. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE)
