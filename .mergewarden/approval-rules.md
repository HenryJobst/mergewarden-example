# Approval rules

MergeWarden reads this file from the base branch, never from the working tree: a change cannot loosen the rules it is judged by. Merge the file into the base branch before you rely on it.

A rule is a list item: `- ID (Plan, Code): text`. The parenthesis says what a hit demands: `Plan` the approval of the plan, `Code` the approval of the change; without a parenthesis both apply. With `Paths: pattern, …` after a semicolon the rule hits mechanically as soon as a changed file matches. A line that starts otherwise is prose and is not read.

Example of a path rule (in prose, so it does not apply): `- APPROVAL-90 (Code; Paths: backend/migrations/, frontend/src/auth/): migrations and sign-in`

Independent of this file, changes to instructions for agents, to CI and deployment and to dependencies always need a code approval; that is built in.

- APPROVAL-01 (Plan, Code): Authentication, sessions, permissions, credentials or tokens
- APPROVAL-02 (Code): Database migrations and changes to the data model
- APPROVAL-03 (Plan, Code): Removing or restricting existing functionality, including hiding support or diagnostic tools or limiting a flow to administrators
- APPROVAL-04 (Code): Webhooks and the check of their signatures
- APPROVAL-05 (Code): Changes to the approval or review logic itself
- APPROVAL-06 (Code; Paths: .claude/, .mcp.json, opencode.json, .cursor/, .vscode/settings.json, .vscode/tasks.json, .devcontainer/, .devcontainer.json, .gemini/, GEMINI.md, .codex/, .windsurf/, .windsurfrules, .continue/, .roo/, .roomodes, .clinerules, .cline/, .kiro/, .cursorrules, .zed/, AGENTS.md, AGENTS.*.md, CLAUDE.md, CLAUDE.*.md, CONTRIBUTING.md, CONTRIBUTING.*.md, CODEOWNERS): Files that give an agent tools or rights
