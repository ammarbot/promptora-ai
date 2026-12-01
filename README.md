# Promptora AI — Community Edition

Free multilingual prompt and context engineering skill by Ammar Mohammed. Version 3.2.0. [العربية](README_AR.md)

## Use
- Download or clone this repository. For a skill-aware host, import `skills/promptora-ai/` using its supported skill installation mechanism.
- For any chat assistant, attach `SKILL.md` and optionally `references/handbook.md`, then ask it to apply the skill to your task.
- For plugin import, use this repository archive if your host supports the included `.codex-plugin/plugin.json` manifest. Host acceptance is not yet verified.

## Examples
- Turn my idea into a professional prompt.
- Debug my prompt and preserve its constraints.
- Design an agent workflow with approval gates.
- حوّل فكرتي إلى أمر احترافي.

## Contents
500 parameterized templates and 200 proposed acceptance cases in the handbook. These are not empirical performance results. No external services or credentials are required by the skill itself.

## License
Apache-2.0; see LICENSE and NOTICE. Contributions are welcome through issues and pull requests. See CONTRIBUTING.md.

## Validation
Run `python3 tests/validate.py` from the repository root. This checks structure, not model behavior. Public marketplace approval and runtime tests remain pending.

## Installation packages
Extract the release ZIP before uploading its contents to GitHub. For a compatible plugin importer, upload the full release ZIP directly. For skill-only import, use the separate skill ZIP. Availability varies by host and account; public directory listing is not implied.
