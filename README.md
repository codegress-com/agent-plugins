# Codegress Agent Plugins

A Git marketplace for reusable agent plugins and skills from Codegress. Each plugin has one source directory and shares the same skill files across clients.

## Install Repository Orientation

[Repository Orientation](plugins/repository-orientation/README.md) gives you a read-only walkthrough of a code repository, its entry points, and its documented setup and checks.

**Codex CLI**

```sh
codex plugin marketplace add codegress-com/agent-plugins
codex plugin add repository-orientation@codegress-agent-plugins
```

**Claude Code**

```sh
claude plugin marketplace add codegress-com/agent-plugins
claude plugin install repository-orientation@codegress-agent-plugins
```

**GitHub Copilot CLI**

```sh
copilot plugin marketplace add codegress-com/agent-plugins
copilot plugin install repository-orientation@codegress-agent-plugins
```

You need read access to the private GitHub repository. Start a new agent session after installing and ask for a repository orientation.

See the [installation guide](docs/install.md) for VS Code, Cursor, Grok Build, Devin, Gemini CLI, Kiro, OpenCode, and other Agent Skills clients.

## Contribute

Read the [contribution guide](CONTRIBUTING.md) to report an issue or suggest a plugin. The [development guide](docs/development.md) covers authoring, validation, and releases. This repository is licensed under the [MIT License](LICENSE).
