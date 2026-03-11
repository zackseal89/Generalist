# Agent Skill Specification

This document defines the Agent Skills format.

## Directory Structure

A skill is a directory containing at minimum a `SKILL.md` file:

```
skill-name/
└── SKILL.md          # Required
```

You can optionally include additional directories such as `scripts/`, `references/`, and `assets/` to support your skill.

## SKILL.md Format

The `SKILL.md` file must contain YAML frontmatter followed by Markdown content.

### Frontmatter (Required)

```yaml
---
name: skill-name
description: A description of what this skill does and when to use it.
---
```

#### Optional Fields

```yaml
---
name: pdf-processing
description: Extract PDF text, fill forms, merge files. Use when handling PDFs.
license: Apache-2.0
metadata:
  author: example-org
  version: "1.0"
---
```

| Field | Required | Constraints |
| :--- | :--- | :--- |
| `name` | Yes | Max 64 characters. Lowercase letters, numbers, and hyphens only. Must not start or end with a hyphen. |
| `description` | Yes | Max 1024 characters. Non-empty. Describes what the skill does and when to use it. |
| `license` | No | License name or reference to a bundled license file. |
| `compatibility` | No | Max 500 characters. Indicates environment requirements (intended product, system packages, network access, etc.). |
| `metadata` | No | Arbitrary key-value mapping for additional metadata. |
| `allowed-tools` | No | Space-delimited list of pre-approved tools the skill may use. (Experimental) |

### Field Details

#### Name Field
* Must be 1-64 characters.
* May only contain unicode lowercase alphanumeric characters and hyphens (`a-z` and `-`).
* Must not start or end with `-`.
* Must not contain consecutive hyphens (`--`).
* Must match the parent directory name.

#### Description Field
* Must be 1-1024 characters.
* Should describe both what the skill does and when to use it.
* Should include specific keywords that help agents identify relevant tasks.

#### License Field
* Specifies the license applied to the skill.
* Recommended to keep it short (license name or bundled file reference).

#### Compatibility Field
* Must be 1-500 characters if provided.
* Should only be included if the skill has specific environment requirements (e.g., `Requires git, docker, jq`).

#### Metadata Field
* A map from string keys to string values for additional properties.

#### Allowed-Tools Field
* A space-delimited list of tools pre-approved to run (Experimental).

## Body Content

The Markdown body after the frontmatter contains the skill instructions. There are no format restrictions. Recommended sections include:
* Step-by-step instructions
* Examples of inputs and outputs
* Common edge cases

## Optional Directories

### `scripts/`
Contains executable code (Python, Bash, JS, etc.) that agents can run. Scripts should be self-contained and handle errors gracefully.

### `references/`
Contains additional documentation loaded on demand:
* `REFERENCE.md` - Detailed technical reference.
* `FORMS.md` - Form templates or structured data formats.

### `assets/`
Contains static resources like templates, images, or data files.

## Progressive Disclosure

Skills are structured for context efficiency:
1. **Metadata (~100 tokens):** `name` and `description` loaded at startup.
2. **Instructions (< 5000 tokens):** Full `SKILL.md` body loaded when activated.
3. **Resources (as needed):** Files in subdirectories loaded only when required.

## File References

Use relative paths from the skill root:
```markdown
See [the reference guide](references/REFERENCE.md) for details.

Run the extraction script:
scripts/extract.py
```

## Validation

Use the `skills-ref` library to validate:
```bash
skills-ref validate ./my-skill
```
