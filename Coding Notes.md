# Python

## Basic

### Yield

## NumPy

### Sliding Window

- **Intuition:** Imagine reading a book through a rectangular cut-out: you can only see a few words at a time, and as you slide the cut-out across the page, new words come into view while old ones fade out.
- **Why:** Useful for sequential data processing such as *time-series analysis*, *moving averages*, and *signal processing* — whenever you need to focus on a small local slice of data at a time.

## Tooling & Workflow

### Ruff Format & Trailing Newline

- **Cause:** Two lines/files that look identical can still fail `ruff format` with `unformatted` if the file is missing a trailing newline (`\n`) after the last line (`ruff format` requires every file to end with `\n`).
- **Prevention:** Enable `Insert Final Newline` in VS Code / your editor.
- **Pre-commit check order:**
  ```bash
  ruff format .
  ruff check .
  pytest
  ```
- _Watch out:_ Visually identical last lines can hide a missing trailing `\n` — always run `ruff format .` before `ruff check .` and `pytest`.

# Software Engineering

## Testing

### Smoke Test (`smoke testing`)

- **Definition:** A minimal, fast "does it even start and run?" sanity check run before deeper development or heavier test suites, confirming that the core environment, packaging, and entry points are not broken from the outset.
- **Origin & Intuition:** Comes from hardware and circuit engineering — power on a newly soldered circuit board first to see whether it emits smoke; if it burns immediately, there is no point running fine-grained measurements. （词源来自硬件电路：新板子先通电看“冒不冒烟”，如果一上来就烧了，后面精细指标没必要再测。）

# AI Workflows & Prompts

## Code Review Prompt

Reusable prompt template for independent PR reviews with `code-review-skill` (fill in the `<...>` placeholders):

```text
请使用 code-review-skill 对我当前的 PR 做一次严格的独立 Code Review。
仓库路径：<repo-path>（分支：<branch-name>）
GitHub PR：<pr-url>

要求：
1. 只依据 <rfc-or-spec-path> 和 git diff main...HEAD 进行审查，不要修改任何文件。
2. 按 code-review-skill 的严重级别输出：
   - 🔴 [blocking]（必须修复才能合并）
   - 🟡 [important]（应修复，或给出书面豁免理由）
   - 🟢 [nit]（可选小建议）
3. 末尾给出明确结论（Approve / Request Changes），并附 2 个面试官针对这份 diff 最可能追问的问题。
```
