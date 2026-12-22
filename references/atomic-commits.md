# Atomic commits

SPLIT is read-only. Multiple tasks may share a branch; its name or ticket does not determine commit boundaries. Group by independently understandable intent and reviewability, not arbitrary file counts. Keep implementation and directly related tests together; separate unrelated formatting, dependency upgrades or generated outputs only when each resulting commit remains coherent. Respect project requirements about buildable intermediate commits.

Report each proposed message with exact paths and, for shared files, hunk context or line ranges. Explain ordering dependencies. Inspect staged and unstaged diffs separately and label them. Do not move hunks into/out of the index or commit. If hunks overlap, explain that manual separation is needed. Avoid reproducing sensitive patch content. A subsequent COMMIT still requires presenting the final staged proposal and explicit approval.
