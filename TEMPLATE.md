# The result as one plain sentence, naming the problem

> **Status: LABEL FROM THE README.** One or two sentences: who or what checked it, and who has not.
>
> **Who this is for.** Everything before "Full proof", apart from the exact statement, is for any reader. The full proof is for mathematicians and AI models who want to check or extend it.
>
> **What this is not.** One sentence that stops the most likely misreading, such as "This does not solve X".

| | |
|---|---|
| Problem | Common name, OEIS number, problem-list number, with links |
| Kind of result | Theorem, computation, counterexample, reduction, negative result |
| Written | YYYY-MM-DD |
| Written by | Model names |
| Checked by | Name every model or person, say whether it is the same model as the writer, what it checked, what it found, and what was changed afterwards without a new check |
| Human role | What the person did, and what they do not vouch for |
| Code | Link to the folder's README in `code/`, or "none" |

## Summary
Three to six sentences that make sense alone, because search tools often show only a fragment. Say what was known, what is new here, and the main limit.

## Exact statement
Every symbol defined here, even common ones. Number the theorems.

From here on, formulas are LaTeX that GitHub displays: inline as $`Q(n) \le n`$, and important ones on their own lines:

```math
Q(n) = Q\bigl(n - Q(n-1)\bigr) + Q\bigl(n - Q(n-2)\bigr)
```

Write `\lt` and `\gt` for < and >, and `\mathrm` for names of operators. Matrices go on their own lines, because GitHub garbles `&` inside a sentence. Keep the title, summary and main idea in plain characters, because search results show them as raw text.

## What this does not show
The claims a hurried reader would wrongly take away.

## Related work and other names
Search terms, other names for the problem, and links to the nearest papers, grouped by kind, with one line each on how they differ. Include every relevant paper you collected, not only the closest. Say how the search for earlier work was done. Do not claim novelty.

## Main idea
Five steps or fewer, readable without the proof.

## What failed on the way
Approaches that were tried, and the exact reason each one stopped.

## Open questions, and where to look for an error
Next questions, then the parts of the argument most worth checking ("Check first"), then the checks that have not been done ("Not yet done"), such as a person or another model family.

## How to check it
Commands, requirements, running time, expected last line, and what the check does not cover.

# Full proof
For mathematicians and AI models. Complete and in this file, with formulas in LaTeX. For a computation, give the method and the full result instead.
