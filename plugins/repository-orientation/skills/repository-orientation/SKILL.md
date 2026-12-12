---
name: repository-orientation
description: Map an unfamiliar repository before changing it. Use when asked for a codebase walkthrough, project onboarding, or where to find the entry points and local checks.
---

# Repository orientation

1. Read the root README and any repository instructions that apply to the requested area. Inspect top-level directories, package manifests or build files, and CI workflows.
2. Identify the main entry points and the directories responsible for the behavior the user asked about. Cross-check important claims against the source or configuration and cite relative file paths.
3. Find the documented setup and verification commands. Report the commands as documented and distinguish observed requirements from inferences. Ask before running commands that install prerequisites or alter files if the user only requested a walkthrough.
4. Return a short overview of the repository's purpose, the entry points, the relevant checks, and any open questions. Keep this workflow read-only.
