# Develop and release plugins

Maintainer reference for `@vhrcgcom`. Use the [feedback guide](../CONTRIBUTING.md) to report an issue or suggest a change.

## Set up local verification

Use Python 3.11 and Make. Activate a virtual environment using the command for your shell. For a POSIX shell:

```sh
python3 -m venv .venv
. .venv/bin/activate
make install
make verify
```

## Add a plugin

1. Create `plugins/<plugin-name>/` and use the [Repository Orientation manifest](../plugins/repository-orientation/plugin.json) as a starting point. Use a matching lowercase kebab-case name, a stable `major.minor.patch` version, and activation keywords that describe when Kiro should offer the plugin.
2. Add at least one [Agent Skill](https://agentskills.io/specification) at `skills/<skill-name>/SKILL.md`. Match its frontmatter name to the folder name and keep that name unique across the marketplace.
3. Run `make generate`, then `make verify`. Verify installation on the clients affected and commit generated files with the plugin. For a removal, delete the plugin directory before regenerating.

| Files | Client or purpose |
| --- | --- |
| `plugins/<name>/plugin.json` | [Agent Plugins 1.0.0](https://agent-plugins.org/specification), including Codex, Copilot, and Kiro |
| `.agents/plugins/marketplace.json`, `plugins/<name>/.codex-plugin/plugin.json` | Codex catalog and compatibility manifest |
| `.claude-plugin/marketplace.json`, `plugins/<name>/.claude-plugin/plugin.json` | Claude Code catalog and manifest, with catalog reuse by Copilot and manifest reuse by Devin |
| `.cursor-plugin/marketplace.json`, `plugins/<name>/.cursor-plugin/plugin.json` | Cursor catalog and manifest |
| `plugins/<name>/gemini-extension.json` | Gemini CLI extension manifest |

The generator creates the catalogs and compatibility manifests for skills-based plugins. Changes such as MCP servers, hooks, and client-specific components need explicit manifest wiring and testing in the clients that will load them. Keep those changes in the generator where they affect generated files. `make verify` checks the source metadata, skill frontmatter, and exact generated output without accessing the network.

## Test and release

- Validate Claude Code with `claude plugin validate .` and `claude plugin validate plugins/repository-orientation`. Test with a local marketplace checkout before trying the remote.
- Follow the [installation guide](install.md) for each affected client. Confirm that the plugin appears and the expected skill loads. Run `make verify` and include the results in the pull request.
- Bump the affected plugin's version when changing its contents. Update the [changelog](../CHANGELOG.md). After **Required CI** passes, squash-merge to `main`. Git-backed installs track the configured branch unless pinned.
- The GitHub repository is the distribution source. Public directory listings are separate vendor submissions. See [OpenAI submissions](https://developers.openai.com/plugins/deploy/submission), [Cursor publishing](https://cursor.com/marketplace/publish), and [Gemini release requirements](https://geminicli.com/docs/extensions/releasing/).
