# Andy's Agent Skills

Portable skills for use across coding agents and machines.

## Questionnaire Me

`questionnaire-me` stress-tests a plan or design by mapping the decision space up front, then asking detailed questions in adaptive portions. Answers can activate, deactivate, or trigger a revisit of dependent questions.

### Install globally for Codex

```bash
npx skills add andrewlee07/skills --skill questionnaire-me -g -a codex --copy -y
```

### Install globally for Claude Code

```bash
npx skills add andrewlee07/skills --skill questionnaire-me -g -a claude-code --copy -y
```

### Install for both

```bash
npx skills add andrewlee07/skills --skill questionnaire-me -g -a codex -a claude-code --copy -y
```

Verify with:

```bash
npx skills ls -g -a codex -a claude-code
```

## Attribution

`questionnaire-me` is inspired by Matt Pocock's MIT-licensed [`grill-me`](https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me) and [`grilling`](https://github.com/mattpocock/skills/tree/main/skills/productivity/grilling) skills. It changes the interaction model from a one-question-at-a-time interview to an up-front coverage map with adaptive questionnaire portions.

### Third-party notice

Copyright (c) Matt Pocock

The upstream `grill-me` and `grilling` work is licensed under the MIT License.

## License

MIT
