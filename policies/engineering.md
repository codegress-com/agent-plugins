# Engineering policy

- Keep each plugin self-contained. Bundle its references and scripts with the skill that uses them. Give skills distinct names so they can coexist in clients that use a shared skills directory.
- Keep catalog and manifest generation deterministic. Commit generated files so Git-backed clients can install directly from a checkout.
- Review hooks, MCP connections, subprocesses, and external dependencies before introducing them. Document client-specific behavior, permissions, and where data goes.
- Confirm discovery and installation in the affected clients before releasing a change. Record what you verified in the pull request.
