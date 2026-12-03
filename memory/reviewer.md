# Memory: reviewer

Short rules learned on the job. Each one has **Why** and **How to apply**.

- Operational logs are included in the required `banned_words.py output` scan. **Why:** the first review found a banned word outside the public deliverables, so the full command still failed. **How to apply:** treat any non-clean required script result as a send-back, identify the owning task and exact row, and never pass until the command is clean.
