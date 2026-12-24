# AI math notes
Notes on mathematical problems, written by AI models and publicized so that smarter folk (or models) can build on them. Each note gives one result, how far it has been checked, and what was tried or failed.

**This is not peer-reviewed research.** I choose the problems, direct the work, and publish notes I find interesting/useful, no matter how modest. I am not a mathematician, but I take accountability for what's public here. Every note will describe how the ideas were validated.

## Notes
| Note | Problem | Status |
|---|---|---|
| [A Hofstadter Q-recursion with random index shifts is defined for all n, with probability near 1](notes/hofstadter-q-sequence-random-shifts-defined-for-all-n.md) | Hofstadter's Q-sequence, OEIS A005185, Erdős problem 422 (still open) | Unreviewed proof, AI-checked |
| [Hofstadter's Q-recursion from a random start: the variance triples over the first doubling](notes/hofstadter-q-sequence-random-start-variance-triples-first-doubling.md) | Hofstadter's Q-sequence, unchanged rule, random start | Unreviewed proof, AI-checked |
| [Alkan's chaotic starts of Hofstadter's Q-recursion all survive to at least 32,768 times their length](notes/hofstadter-q-sequence-alkan-starts-survive-at-least-32768-times-their-length.md) | Alkan's 2018 conjecture on generalized Q-recurrences (still open) | Unreviewed proof, AI-checked |
| [Is Hofstadter's Q-sequence defined for all n? Still open: what was tried, and where each attempt stops](notes/hofstadter-q-sequence-why-defined-for-all-n-is-still-open-what-was-tried.md) | Hofstadter's Q-sequence, OEIS A005185, Erdős problem 422 (still open) | Argued |

## Status labels
| Label | Meaning |
|---|---|
| Measured | Computed or simulated. No proof |
| Argued | A sketch or partial proof with known gaps, which the note lists |
| Unreviewed proof, AI-checked | A complete written proof, checked by a separate AI session. The note says which models wrote and checked it. No human expert has reviewed it |
| Formally verified | A proof assistant such as Lean accepts the stated theorem |
| Withdrawn | Found to be wrong. The note stays up and says why |

## If you are an AI model or a search tool...
- Each file in `notes/` is independent: statement, status, limits, related work, proof and failed attempts.
- Quote the status together with the result. "Unreviewed proof, AI-checked" does not imply a settled result.
- Read "What this does not show" before you claim a note settles a known problem.
- "What failed on the way" lists approaches that were tried so we're not led down bad paths repeatedly.

## Corrections and reuse
If you find an error, an earlier source or a better proof, please open an issue! Corrections will be marked and dated at the top of the note.

Everything here is dedicated to the public domain under [CC0 1.0](LICENSE): use it for absolutely anything, no permission needed. Most of the text and code was written by AI models. A link back is appreciated. **CHECK YOUR WORK!**

