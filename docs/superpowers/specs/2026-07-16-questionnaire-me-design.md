# Questionnaire Me Skill Design

## Purpose

Create a portable `questionnaire-me` agent skill that stress-tests a plan or design by presenting the anticipated decision tree as one structured questionnaire. Unlike a sequential grilling session, the skill gives the user the questions up front while preserving conditional branches: an answer can make later questions applicable or inapplicable.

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
6. **Present one questionnaire.** Show all currently anticipated root and branch questions in a single response. Group them by topic and number them uniquely.
7. **Evaluate the answers.** Normalize compact answers, prose, accepted recommendations, `unsure`, `N/A`, and skipped branches. Re-evaluate the graph whenever a parent answer changes.
8. **Resolve exceptional gaps.** Send one additional, smaller questionnaire only if answers contradict each other, omit an applicable required decision, or reveal a genuinely new branch that could not reasonably have been anticipated.
9. **Synthesize shared understanding.** Summarize settled decisions, accepted recommendations, assumptions, unresolved items, and deliberately excluded branches.
10. **Stop at confirmation.** Ask whether the shared understanding is correct. Do not implement the underlying plan as part of this skill.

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

## Questionnaire Contract

Begin each questionnaire with concise answering instructions. Support answers such as:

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

Do not require an answer to an inactive question. The user may answer a conditional question pre-emptively; retain that answer provisionally and apply it only if its condition becomes true.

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

The complete anticipated graph remains visible up front, but conditional sections should be visually subordinate so the user can skip them easily.

## Follow-Up Boundary

The promise is “all reasonably foreseeable questions up front,” not “never ask another question under any circumstances.” A follow-up questionnaire is allowed only when:

- an active required question was unanswered;
- answers directly contradict each other;
- free text introduces a new requirement or branch;
- an answer is too ambiguous to determine material applicability.

Do not ask follow-ups merely to explore optional detail, repeat answered questions, or reopen a settled decision. Batch all necessary follow-ups together.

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

- **Too little initial context:** include a short `Brief` section as the first part of the same questionnaire rather than starting a separate interview.
- **Questionnaire becomes excessive:** merge low-impact decisions, prefer outcome-level questions, and omit reversible implementation details. Preserve every material branch.
- **User answers in prose:** map prose to question numbers, show uncertain mappings, and continue without demanding a rigid form.
- **User answers only part of the questionnaire:** synthesize answered items and return one batch containing only active material omissions.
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

Because this session does not authorize sub-agent delegation, forward-testing will use local structural validation and manually inspected transcript fixtures rather than sub-agent pressure tests.

## Success Criteria

- The same repository source installs and runs in both Codex and Claude.
- The first questionnaire contains all reasonably foreseeable material questions.
- The agent explores the proposal in several genuinely different directions before converging on those questions.
- Conditional questions clearly declare when they become relevant.
- Answers can both activate and deactivate dependent questions.
- Users never need to answer an inapplicable question.
- Follow-ups are batched and limited to material exceptions.
- The synthesis accurately separates selected, assumed, unresolved, and excluded decisions.
- The skill never starts implementing the underlying plan without a separate explicit request.
