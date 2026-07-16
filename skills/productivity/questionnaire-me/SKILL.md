---
name: questionnaire-me
description: Use when a user wants to be questioned, grilled, interviewed, or given a questionnaire to clarify or stress-test a plan, proposal, product, feature, architecture, workflow, or design before implementation.
---

# Questionnaire Me

Map the full decision space before converging. Expose all reasonably foreseeable lines of inquiry up front, then ask detailed questions in manageable adaptive portions.

## Build the decision graph

1. Read the conversation, relevant files, and available evidence. Do not ask for discoverable facts.
2. Explore the proposal in genuinely different directions. Consider outcomes, non-goals, and success measures; users, affected non-users, roles, and ownership; identity, invitations, onboarding, and account lifecycle; happy, alternate, failure, recovery, and abuse paths; data, privacy, permissions, and trust; commercial model and billing; dependencies and degraded operation; accessibility, scale, security, safety, and compliance; rollout, migration, support, maintenance, and retirement; cost, reversibility, opportunity cost, counterfactuals, and second-order effects. When a user group or regulatory context makes them material, explicitly branch into consent, safeguarding, and retention or other data-lifecycle decisions.
3. Keep only material decisions: answers that could change scope, behavior, architecture, risk, sequencing, or the success verdict. Omit reversible implementation details.
4. Connect root decisions, conditional branches, mutual exclusions, and convergence points. Break cycles by combining decisions or promoting one to a root.

## Show the coverage map

Before detailed questions, show a concise coverage map containing every anticipated direction and major branch. Mark always-relevant and conditional areas, important dependencies, and the root answers that control later applicability.

“Up front” means the complete map, not every expanded question. If the graph is large, never dump all possible questions at once.

## Ask in adaptive portions

- Begin every portion with concise answering instructions.
- Ask high-leverage root decisions first.
- Use coherent portions of roughly 15–25 questions; use fewer when questions require deep thought.
- Number questions stably across all portions. Never renumber an earlier question.
- For each question, state `Always` or `Relevant when ...`, bounded options when useful, one recommended answer, and why it matters.
- Normalize compact answers, prose, `unsure`, `N/A`, skipped questions, accepted recommendations, and uncertain mappings into the stable question identifiers.
- Accept replies such as `Accept all recommendations except Q5=C and Q12=unsure`; treat explicit acceptance as an answer, `unsure` as unresolved, `N/A` as a possible applicability signal, and a skipped active required question as unanswered.
- State any uncertain mapping and ask for clarification only when it changes material applicability.
- After each portion, recompute the graph and show a compact ledger: `settled`, `active`, `inactive`, `pending`, `revisit`, and `new`.
- If only part of a portion is answered, update the ledger and ask only the remaining active material omissions before expanding any branch.
- Ask the smallest coherent next set of active material questions. Do not expand inactive branches to fill a portion.

## Apply conditional relevance

- **Activate** a question when its condition becomes true.
- **deactivate** it when the condition becomes false; exclude its answer from synthesis but retain the answer provisionally in case the branch reactivates.
- Keep it **pending** while its parent condition is unanswered or uncertain.
- If the user answers a pending question early, retain the answer provisionally, exclude it from synthesis while pending, and apply it if the question later activates.
- When a parent changes, recompute all descendants.
- For `Accept all recommendations`, recursively apply recommendations to newly active questions until the graph is stable, and identify recommendations accepted without individual confirmation as assumptions in the ledger.
- Surface incompatible active branches as contradictions; do not guess which answer wins.

## Constrain new branches

- Add a `new` branch only for an unanswered active required decision, a direct contradiction, free text that introduces a genuinely new material requirement or branch, or material ambiguity that prevents deciding applicability.
- Do not create `new` branches for optional detail, repeats, or reopening a settled decision without a `revisit` trigger.
- Add every `new` branch visibly to the coverage map, name the answer that revealed it, and ask its questions as a small coherent delta portion.

## Revisit earlier decisions

Move an earlier answer to `revisit` when a later answer invalidates its condition, assumption, available options, or cross-direction consistency. Show the trigger and prior answer, then request confirmation or replacement in the next portion. Never silently rewrite decision history.

## Recover compactly

- Too little initial context: include a short `Brief` section in Portion 1.
- Evidence conflicts with the user's answer: surface the conflict and let the user decide.
- Materially ambiguous free text: state the interpretation and ask only when another interpretation changes applicability.
- Underlying plan changes: rebuild the affected branches and issue a delta portion containing only newly material decisions.

## Finish

When no active material question or contradiction remains, summarize:

- agreed outcome and scope;
- settled decisions and accepted recommendations;
- assumptions and unresolved items;
- inactive branches and the answers that excluded them;
- readiness as `ready`, `ready with stated assumptions`, or `not ready`.

Ask the user to confirm or correct the synthesis. Do not implement the underlying plan. Confirmation alone does not authorize creating code, files, issues, tickets, or an implementation plan; each requires a separate explicit request.
