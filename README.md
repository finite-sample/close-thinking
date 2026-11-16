# Close Thinking (Past the First GenAI Prompt)

A collection of hands-on engineering assignments designed to teach students how to think critically when building with generative AI.

GenAI is great at producing plausible first drafts—and terrible at questioning hidden assumptions. Each module here gives students a realistic, slightly underspecified task that looks easy to "one-shot" with an LLM, then evaluates their solution against a benchmark built from real-world edge cases, dirty data, and pipeline constraints.

## Modules

1. **[`01-pii-scrubber/`](01-pii-scrubber/README.md)** *(based on [`gojiplus/piinata`](https://github.com/gojiplus/piinata))*
   - **Task:** Use GenAI to build a PII scrubber for research/survey files.
   - **What GenAI usually misses:** Multi-format reading & silent file-skipping, split `lat`/`lon` columns, column-name substring traps (`reason_visit`, `latrine_type`), PII hidden behind question numbers (`q12`), dirty Unicode / non-Latin scripts, Qualtrics 3-row headers, and false-alarm decoys (villages, schemes, 9-digit order IDs).
