# Install plugins

The examples use the **Repository Orientation** plugin. After installation, open a new session and ask the agent to use Repository Orientation to map the current repository. Each client chooses its own invocation syntax and permission model.

Git-backed installs require read access to the private Codegress repository. If a client cannot fetch it, clone it with your GitHub credentials and use the local checkout where the client supports that option.

```sh
git clone https://github.com/codegress-com/agent-plugins.git
```

## Codex

Follow the [CLI quick start](../README.md#install-repository-orientation) or register a checkout with `codex plugin marketplace add /path/to/agent-plugins`. In Codex in the ChatGPT desktop app, open the Plugins Directory, select **Codegress Agent Plugins**, and install **Repository Orientation**. Restart the app if you just added a source. The upstream [developer commands](https://learn.chatgpt.com/docs/developer-commands?surface=cli#codex-plugin) and [marketplace guide](https://developers.openai.com/plugins/build/plugins#build-your-own-curated-plugin-list) describe the two surfaces.

Refresh a Git-backed source with `codex plugin marketplace upgrade codegress-agent-plugins`. List the available and installed plugins with `codex plugin list --marketplace codegress-agent-plugins --available --json`.

## Claude Code

Follow the [CLI quick start](../README.md#install-repository-orientation) or register a checkout with `claude plugin marketplace add /path/to/agent-plugins`. In a Claude Code session, run `/repository-orientation:repository-orientation`. Use `claude plugin marketplace update codegress-agent-plugins` and `claude plugin update repository-orientation@codegress-agent-plugins` for updates. [Claude Code marketplace guide](https://code.claude.com/docs/en/plugins/create-marketplace)

## GitHub Copilot CLI and VS Code

Copilot reads the Claude marketplace catalog and the portable plugin manifest. Follow the [CLI quick start](../README.md#install-repository-orientation) or register a checkout with `copilot plugin marketplace add /path/to/agent-plugins`. In VS Code, open **Agent Customizations**, choose **Browse**, and use **Add Marketplace** with `codegress-com/agent-plugins` or the local repository URI. Select the Copilot harness, then install **Repository Orientation**. VS Code also discovers plugins already installed in Copilot CLI. [Copilot CLI reference](https://docs.github.com/en/copilot/reference/copilot-cli-reference/cli-plugin-reference) · [VS Code guide](https://code.visualstudio.com/docs/agent-customization/agent-plugins)

## Cursor and Grok Build

Import the repository URL from the client's plugin marketplace settings when your account or team allows Git-backed marketplaces. For local editor testing, copy the complete `plugins/repository-orientation/` directory to `~/.cursor/plugins/local/repository-orientation/` and reload the editor. In Grok Build's Terminal UI, you can load the checkout with `grok --plugin-dir /path/to/agent-plugins/plugins/repository-orientation`. [Cursor plugin repository](https://github.com/cursor/plugins) · [Grok Build editor plugins](https://docs.grok.com/build/agents-window/plugins) · [Grok Build Terminal UI plugins](https://docs.grok.com/build/features/skills-plugins-marketplaces)

## Devin CLI

Install the plugin subdirectory from GitHub with `devin plugins install 'codegress-com/agent-plugins#plugins/repository-orientation'`. For a private checkout on your machine, use `devin plugins install --local /path/to/agent-plugins/plugins/repository-orientation`. The plugin uses Devin's Claude manifest compatibility. [Devin plugins](https://docs.devin.ai/cli/extensibility/plugins/overview)

## Gemini CLI

From the repository checkout, install the plugin as an extension. Each plugin directory has the `gemini-extension.json` required at an extension root.

```sh
gemini extensions install ./plugins/repository-orientation
gemini extensions list
```

Restart Gemini CLI and run `/skills list` to check discovery. Update the checkout before running `gemini extensions update repository-orientation`. Direct Git or Gemini gallery distribution requires an extension root in the distribution repository or release archive. [Gemini extension reference](https://geminicli.com/docs/extensions/reference/) · [Gemini release guide](https://geminicli.com/docs/extensions/releasing/)

## Kiro

In the Kiro IDE, open **Powers → Add Custom Power → Import power from a folder** and select `plugins/repository-orientation/` from the checkout. Kiro reads the portable `plugin.json` and uses its keywords to activate the power. For a project skill in Kiro CLI, use the directory method below. [Kiro power installation](https://kiro.dev/docs/powers/installation/) · [Kiro CLI skills](https://kiro.dev/docs/cli/skills/)

## OpenCode, Amp, Cline, Pi, and other skills clients

Copy the whole skill directory from the checkout into the project where you want to use it. The example runs from that project's root and assumes the catalog is cloned next to the project. Set `skill_target=.cline/skills` for Cline or `skill_target=.kiro/skills` for Kiro.

```sh
skill_target=.agents/skills
mkdir -p "$skill_target"
cp -R ../agent-plugins/plugins/repository-orientation/skills/repository-orientation "$skill_target/"
```

Use the directory documented by your client. This method installs the skill files only. Copy the updated directory again when you want a newer version. [OpenCode](https://opencode.ai/docs/skills/) · [Amp](https://ampcode.com/docs/customize/skills) · [Cline](https://github.com/cline/cline/blob/main/docs/customization/skills.mdx) · [Pi](https://docs.pi.dev/latest/skills) · [Agent Skills specification](https://agentskills.io/specification)
