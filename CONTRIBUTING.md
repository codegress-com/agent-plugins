# Report issues and share feedback

Search existing issues before opening one. Write in English and remove credentials, customer data, and private repository contents from examples. [Existing issues](https://github.com/codegress-com/agent-plugins/issues)

| What you need | What to include |
| --- | --- |
| [Ask a question](https://github.com/codegress-com/agent-plugins/issues/new?template=question.yml) | What you are trying to do and where you got stuck |
| [Report a problem](https://github.com/codegress-com/agent-plugins/issues/new?template=bug.yml) | Agent and plugin versions, reproduction steps, and the expected and actual results |
| [Suggest an improvement](https://github.com/codegress-com/agent-plugins/issues/new?template=feature.yml) | The problem, the target clients, and what a better outcome would let you do |

For security issues, follow the [security reporting instructions](SECURITY.md).

## Maintainer workflow

Start from `main` on a topic branch and open a pull request. Run `make verify` and record installation checks on any affected clients. Update the guides when installation or behavior changes. Wait for **Required CI** before squash-merging. See [development](docs/development.md) and the [engineering policy](policies/engineering.md).
