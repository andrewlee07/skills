# Questionnaire Me Skill Design

## Purpose

Create a portable `questionnaire-me` agent skill that stress-tests a plan or design by mapping the anticipated decision tree up front, then asking its detailed questions in manageable adaptive portions. Unlike a sequential grilling session, the user can see every anticipated line of inquiry before answering while conditional branches expand only when relevant.

The skill is planning-only. It must not implement the plan being discussed until the user separately confirms that the shared understanding is complete and asks to proceed.

## Distribution

Create a public GitHub repository at `andrewlee07/skills`. Store the skill at:

```text
skills/productivity/questionnaire-me/
├── SKILL.md
└── agents/
    └── openai.yaml
```

Keep `SKILL.md` vendor-neutral so the same source works in Codex and Claude. `agents/openai.yaml` provides optional Codex-facing metadata and must not be required by the workflow. Repository-level installation instructions will cover both agents. Include the repository's chosen license and attribution for the design derived from Matt Pocock's MIT-licensed `grill-me` and `grilling` skills.

## Invocation and Scope

Trigger when the user asks to be questioned, grilled, interviewed, or given a questionnaire to clarify or stress-test a plan, proposal, product, feature, architecture, workflow, or design.

Use the current conversation as the initial brief. If a codebase or document set is available, inspect it before generating questions. Do not ask the user for facts that can be discovered safely from those sources. Ask about decisions, preferences, trade-offs, and missing intent.

## Core Workflow

1. **Establish the brief.** Identify the proposed outcome, available evidence, explicit constraints, and known decisions.
2. **Inspect available context.** Read relevant code and documents before asking discoverable factual questions.
3. **Explore divergently.** Deliberately examine the proposal from several independent directions before converging on questions. Challenge the obvious framing, surface counterfactuals, and look for second-order effects, failure paths, edge cases, and neglected stakeholders.
4. **Build a decision graph.** Identify root decisions, dependent decisions, mutually exclusive branches, and convergence points across those directions. Remove questions that are already answered by evidence or prior conversation.
5. **Check the graph.** Put prerequisites before dependants, break circular dependencies, and ensure every conditional question has an explicit activation rule.
6. **Show the coverage map.** Present every anticipated direction and branch at a useful summary level so the user can inspect the scope before answering detailed questions.
7. **Ask the next portion.** Begin with high-leverage root decisions, then expand only active branches in bounded portions.
8. **Evaluate and revisit.** Normalize compact answers, prose, accepted recommendations, `unsure`, `N/A`, and skipped branches. Re-evaluate the graph whenever an answer changes and revisit earlier decisions when later evidence invalidates an assumption.
9. **Continue until stable.** After every portion, report decision-graph progress and generate the next smallest useful portion of active material questions.
10. **Resolve exceptional gaps.** Add a new branch only if answers contradict each other, omit an applicable required decision, or reveal something that could not reasonably have been anticipated.
11. **Synthesize shared understanding.** Summarize settled decisions, accepted recommendations, assumptions, unresolved items, and deliberately excluded branches.
12. **Stop at confirmation.** Ask whether the shared understanding is correct. Do not implement the underlying plan as part of this skill.

## Divergent Coverage Pass

Before writing questions, make several passes through the brief from different perspectives. Do not let the initial framing, the agent's recommendation, or the most familiar implementation pattern prematurely narrow the questionnaire.

Consider the directions that are material to the proposal, including:

- desired outcomes, non-goals, and competing definitions of success;
- distinct users, operators, owners, administrators, and affected non-users;
- happy paths, alternate workflows, abandonment, recovery, and irreversible actions;
- information, state, ownership, retention, privacy, permissions, and trust boundaries;
- integrations, dependencies, offline behavior, degraded services, and failure isolation;
- scale, performance, accessibility, internationalization, security, safety, and compliance;
- rollout, migration, compatibility, support, observability, maintenance, and eventual retirement;
- cost, schedule, team capability, reversibility, opportunity cost, and build-versus-buy choices;
- abuse cases, perverse incentives, unintended consequences, and what happens when the central assumption is wrong.

This is a perspective checklist, not a mandatory section list. Include a question only when its answer could change scope, behavior, architecture, risk, sequencing, or the success verdict. Merge overlapping questions and omit low-impact implementation preferences. The goal is broad thought followed by selective questions, not a large questionnaire for its own sake.

After the separate passes, connect cross-direction dependencies. For example, a user-role answer may activate privacy questions, a rollout choice may activate migration questions, or a failure-recovery requirement may invalidate an otherwise preferred architecture.

## Coverage Map and Portioning

“Up front” applies to the **coverage map**, not to every fully expanded question. A plan that might require 30 sequential grilling questions can produce far more conditional questions when every branch is made explicit; dumping all of them at once would obscure the important decisions.

The initial coverage map must:

- name every anticipated direction and major branch;
- distinguish always-relevant areas from conditional branches;
- show important dependencies between areas;
- identify which root answers will determine later applicability;
- stay concise enough to scan before the first portion.

After the map, ask detailed questions in portions of roughly 15–25 questions. Use fewer when decisions are complex and more only when each question is brief. A portion must be internally coherent and should resolve one or more connected parts of the decision graph.

Portion order is adaptive:

1. Ask high-leverage root questions first.
2. Recompute active, inactive, and pending branches.
3. Ask the smallest coherent set of active material questions next.
4. Continue until no active material question remains unanswered and no contradiction remains unresolved.

Do not pre-expand inactive branches merely to reach a target portion size. Do not hide a new line of inquiry: add it visibly to the coverage map and explain which answer revealed it.

After each portion, show a compact progress ledger:

- `settled`: answered decisions still valid;
- `active`: relevant branches awaiting questions or answers;
- `inactive`: branches excluded by current answers;
- `pending`: branches whose conditions are not yet settled;
- `revisit`: earlier answers whose assumptions may no longer hold;
- `new`: directions discovered after the initial map.

## Questionnaire Contract

Begin each portion with concise answering instructions. Support answers such as:

```text
Accept all recommendations except Q5=C and Q12=unsure.
```

Each question must contain:

- a stable question number;
- the decision to make;
- its applicability rule (`Always`, or `Relevant when ...`);
- concise options when bounded choices exist;
- one recommended answer, conditional on the branch where necessary;
- a brief explanation of why the decision matters.

Use a shape similar to:

```markdown
### Q7 — Account ownership

**Relevant when:** Q2 is `multi-user`.

Who owns a shared workspace?

- A. The creator
- B. A designated organisation
- C. No single owner

**Recommendation:** B — it survives individual staff changes.
```

Number questions stably across portions; never renumber earlier questions. Do not require an answer to an inactive question. The user may answer a conditional question pre-emptively; retain that answer provisionally and apply it only if its condition becomes true.

## Conditional-Relevance Rules

The decision graph must support both transitions:

1. **Deactivation:** a parent answer makes a displayed child question irrelevant.
2. **Activation:** a parent answer makes a conditional child question relevant and therefore required.

Apply these rules after every answer set:

- Mark a question `active` only when its activation condition is satisfied.
- Mark a question `inactive` when its condition is false; ignore any prior answer in the synthesis while retaining it provisionally in case the branch is reactivated.
- Mark a question `pending` when its condition depends on an unanswered or uncertain parent.
- Require answers only for active questions that materially affect the shared plan.
- When the user changes a parent answer, recompute all descendants rather than treating previous applicability as permanent.
- When `accept all recommendations` is used, recursively apply recommendations to newly activated questions until the graph reaches a stable state.
- If two answers activate incompatible branches, identify the contradiction instead of guessing which answer wins.
- If applicability depends on free text, state the interpretation used and ask a follow-up only when that interpretation materially changes the plan.
- If dependencies form a cycle, combine the decisions or promote one to an explicit root question before presenting the questionnaire.

The complete anticipated graph remains visible in the coverage map. Fully expand only the branch questions that belong in the current portion.

## Revisit Rules

Later answers can change the meaning or validity of earlier answers. Revisit an earlier decision when:

- its stated activation condition becomes false;
- an assumption used in its recommendation is contradicted;
- a new constraint removes the selected option;
- a cross-direction dependency creates an inconsistency;
- the user explicitly changes an ancestor decision.

When revisiting, explain the trigger, show the affected earlier answer, and ask for confirmation or replacement in the next portion. Do not silently rewrite the decision history. Recompute all descendants after the revised answer and update the progress ledger.

## Follow-Up Boundary

The promise is “all reasonably foreseeable lines of inquiry up front,” not “every detailed question in the first message” or “never add another branch.” A branch outside the initial coverage map is allowed only when:

- an active required question was unanswered;
- answers directly contradict each other;
- free text introduces a new requirement or branch;
- an answer is too ambiguous to determine material applicability.

Do not add branches merely to explore optional detail, repeat answered questions, or reopen a settled decision without a revisit trigger. Batch related detailed questions into the next bounded portion.

## Final Synthesis

Produce a compact decision record with:

- the agreed outcome and scope;
- settled decisions;
- recommendations accepted by default;
- assumptions and unresolved decisions;
- branches excluded as inapplicable and the answers that excluded them;
- a readiness verdict: `ready`, `ready with stated assumptions`, or `not ready`.

Ask the user to confirm or correct the synthesis. Confirmation ends the questionnaire session; it does not authorize implementation unless the user explicitly requests it.

## Error Handling

- **Too little initial context:** put a short `Brief` section in Portion 1 and include the remaining anticipated directions in the coverage map rather than starting a separate interview.
- **Questionnaire becomes excessive:** preserve the full coverage map, merge low-impact decisions, prefer outcome-level questions, omit reversible implementation details, and continue in bounded portions. Preserve every material branch.
- **User answers in prose:** map prose to question numbers, show uncertain mappings, and continue without demanding a rigid form.
- **User answers only part of a portion:** update the ledger and return a smaller portion containing only active material omissions before expanding more branches.
- **Evidence conflicts with an answer:** present the conflict and let the user decide; do not silently privilege the repository or the questionnaire response.
- **Underlying plan changes mid-session:** rebuild affected branches and issue one delta questionnaire containing only newly material decisions.

## Validation Strategy

Validate the skill structure with the standard skill validator and test the behavior with representative transcripts:

1. A simple plan with no branches produces a concise single questionnaire.
2. Selecting one option deactivates several child questions.
3. Selecting another option activates a conditional section.
4. Changing a parent answer recomputes descendant applicability.
5. `Accept all recommendations` recursively resolves newly activated recommended branches.
6. Contradictory answers produce a batched clarification rather than an invented resolution.
7. Free text creates an unforeseen branch and produces a small delta questionnaire.
8. Repository evidence answers factual questions before the questionnaire is generated.
9. The final synthesis excludes inactive answers and records excluded branches.
10. The agent stops after confirmation and does not implement the plan.
11. A deliberately narrow initial framing still produces material questions from several independent perspectives.
12. Broad exploration is filtered so low-impact or reversible implementation preferences do not bloat the questionnaire.
13. A large conditional graph is exposed as a concise coverage map and asked in bounded adaptive portions.
14. A later answer invalidates an earlier assumption and correctly triggers an explicit revisit.
15. Question identifiers remain stable across portions and branch-state changes.

Because this session does not authorize sub-agent delegation, forward-testing will use local structural validation and manually inspected transcript fixtures rather than sub-agent pressure tests.

## Success Criteria

- The same repository source installs and runs in both Codex and Claude.
- The initial coverage map contains all reasonably foreseeable lines of inquiry.
- Detailed questions arrive in coherent, bounded, adaptive portions.
- The agent explores the proposal in several genuinely different directions before converging on those questions.
- Conditional questions clearly declare when they become relevant.
- Answers can both activate and deactivate dependent questions.
- Users never need to answer an inapplicable question.
- Follow-ups are batched and limited to material exceptions.
- Later answers can trigger transparent revisits without silently rewriting settled decisions.
- The synthesis accurately separates selected, assumed, unresolved, and excluded decisions.
- The skill never starts implementing the underlying plan without a separate explicit request.
