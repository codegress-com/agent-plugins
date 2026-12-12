# Agent Plugins repository instructions

- Keep shared plugin metadata in `plugins/<name>/plugin.json` and skill files under that plugin's `skills/` directory.
- Run `make generate` after changing plugin metadata, then run `make verify`. Commit the generated catalogs and compatibility manifests alongside their sources.
- Update the compatibility guide when adding a distribution path or changing which components a client loads.
- Follow the [engineering policy](policies/engineering.md) and [development guide](docs/development.md).
