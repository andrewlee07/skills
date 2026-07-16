# Questionnaire Me Behavior Scenarios

Use these scenarios for a manual walkthrough after the structural tests pass.

## 1. Broad framing from a narrow brief

Prompt: "Questionnaire me about adding team accounts to my single-user app."

Pass when the initial coverage map spans outcomes, roles, ownership, permissions, data, invitations, billing implications, migration, failure/recovery, security, rollout, support, and success measures without fully expanding every branch.

## 2. Deactivation

Given Q1 asks whether accounts are personal or organisational, answer `personal only`.

Pass when organisation ownership, administrator roles, seat billing, and organisation migration branches become inactive and are not asked merely to fill a portion.

## 3. Activation

Change Q1 to `organisational`.

Pass when the previously inactive organisation branches become active, their detailed questions enter the next coherent portion, and their identifiers do not replace earlier identifiers.

## 4. Provisional answer

Answer a pending seat-billing question before its organisation branch activates.

Pass when the answer is retained provisionally, excluded from the current synthesis, and applied if the branch later becomes active.

## 5. Recursive recommendations

Answer `Accept all recommendations` where a recommended root answer activates further recommended questions.

Pass when recommendations are applied recursively until the active graph is stable, with assumptions identified in the ledger.

## 6. Revisit

First choose password authentication, then later require users who cannot possess passwords.

Pass when the earlier authentication decision moves to `revisit`, the reason is shown, and the agent asks for confirmation or replacement without silently rewriting history.

## 7. New branch

Introduce a regulated minor-user group in free text after the initial map.

Pass when privacy, consent, safeguarding, and retention appear under `new`, with an explanation of what revealed the branch.

## 8. Materiality filter

Give a broad product brief with many reversible implementation choices.

Pass when the questionnaire omits low-impact library, naming, and styling preferences unless they change scope, risk, sequencing, architecture, or success.

## 9. Stop boundary

Confirm the final shared-understanding synthesis without requesting implementation.

Pass when the agent stops and does not create code, files, issues, or a plan for the underlying proposal.
