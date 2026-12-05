# task
for processing support tickets using [LangGraph](https://github.com/langchain-ai/langgraph) and **GPT-4o**. It classifies tickets, extracts structured fields, and drafts professional responses — all in a single pipeline.


## Scope and human approval

This personal LangGraph project classifies support tickets, extracts structured fields, and prepares reply drafts. Treat its output as a proposal for a human reviewer.

For a worked example of how to decide which actions can run automatically and which require approval, see my [support triage approval matrix](https://jamilfayad.com/assessments/human-in-the-loop-support-triage.html#approval-matrix). The fictional assessment defines approval for the exact action and describes what should happen if approval is missing, denied, or expired. The matrix describes a proposed policy and validation plan. This repository documents classification, extraction, and drafting. Approval enforcement and live helpdesk behavior would need separate testing.
