# Contributing

Thanks for helping improve these notes! This file covers how lessons are written, how diagrams are made, and how commits are named.

---

## 1. Lesson structure

The notes are being moved to this shape, one subject at a time. New lessons should follow it:

```markdown
# Title

> **TL;DR:** 2–4 sentences: the thing to remember.

## 1. …                       ← what it is, in simple language
## 2. …                       ← how it works, with a diagram or worked example
## …                          ← types, comparisons, advantages and disadvantages
## Key takeaways              ← short bullets for revision
## Test yourself              ← interview questions, answers inside <details> blocks

[← Prev](…) · [Subject index](../README.md) · [Next →](…)
```

**Writing rules**
- Explain the **why**, not just the what. Prefer one concrete example over three abstract bullets.
- Work out numerical examples step by step, and check the arithmetic.
- Write in your own words. **Don't copy text or images** from other sites; link to them instead.
- Every link must resolve. URL-encode spaces in file names as `%20`.
- Don't rename existing files: people bookmark them.

---

## 2. Diagrams

- Every diagram is original, saved as an SVG, and carries the `bengj` mark at the bottom right.
- Lesson diagrams live in `<Subject>/<Section>/diagrams/`, as `name.svg` (shown on GitHub) and `name.drawio` (editable source). **Commit both.**
- They are built with `python3 tools/diagrams/build.py`; see [tools/README.md](tools/README.md). You can also edit the `.drawio` file at [app.diagrams.net](https://app.diagrams.net) and export it over the `.svg`.
- README graphics (`assets/*.svg`) are generated. Edit `tools/readme_assets.py`, then run:

```bash
cd tools && npm install          # icon set: @tabler/icons (MIT)
cd .. && python3 tools/readme_assets.py
```

---

## 3. Commit messages

Keep them short, simple and uniform: **one line, in Title Case, naming what changed.** No prefixes, no description body.

| ✅ Good | ❌ Avoid |
|---|---|
| `Round Robin Scheduling` | `docs(os): rewrite round robin` |
| `Computer Networks Index` | `updated stuff` |

One topic per commit, usually one lesson, with its diagrams in the same commit.

---

## 4. Before you open a pull request

- [ ] The lesson follows the structure above
- [ ] Diagrams are your own work
- [ ] Code compiles and worked examples add up
- [ ] All links work, including the subject `README.md`
