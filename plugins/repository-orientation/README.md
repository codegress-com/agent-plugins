# Repository Orientation

Repository Orientation gives you a read-only walkthrough of a code repository. Use it when joining a project, reviewing an unfamiliar area, or looking for the entry points and documented checks before making a change.

## Install and use

Install `repository-orientation` using the [instructions for your client](../../docs/install.md). Start a new agent session in the repository you want to explore, then send a request like this:

> Use Repository Orientation to map this repository. Show me where the application starts, where its tests live, and which commands the project documents for setup and verification.

To narrow the walkthrough, name the feature, package, or directory you care about. For example, ask where the import workflow starts and which tests cover it. In Claude Code, you can invoke the skill directly with `/repository-orientation:repository-orientation`.

## What to expect

The agent reads the project's documentation, repository instructions, source files, and build or CI configuration. It returns an overview with relative file paths so you can verify the findings. Setup and verification commands are reported as documented. Gaps in the documentation and details inferred from the source are called out separately.

A walkthrough of an example Python repository might look like this:

| What you asked for | Example finding |
| --- | --- |
| Purpose | A command-line tool that imports CSV files, described in `README.md`. |
| Entry point | `pyproject.toml` registers `csv-import` and points to `src/csv_import/cli.py`. |
| Tests and checks | `tests/test_import.py` covers the import workflow. `README.md` lists `python -m pip install -e '.[test]'` for setup, and `.github/workflows/ci.yml` runs `python -m pytest`. |
| Open question | The files reviewed leave production CSV limits unspecified. |

The plugin requires read access to the repository. The walkthrough itself leaves the checkout untouched and reports commands for you to review. The plugin bundles one [Agent Skill](skills/repository-orientation/SKILL.md) and requires no credentials or external service of its own.
