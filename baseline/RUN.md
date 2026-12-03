# Baseline run

- Tool: Codex CLI (codex exec, read-only sandbox, model gpt-6.1-sol), one prompt, no tools used, run 2026-12-02.
- Prompt: baseline/prompt.md (the same boss request plus input/match.json).
- Time: 60 s. Tokens: 21,890.
- Outputs: article.md, index.html, release-note.md (split from raw-response.md).
- ▇▇▇ = off-topic vocabulary masked by the checker (scripts/banned_words.py). Everything else is exactly as the model wrote it.
