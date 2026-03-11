# Add Meta Skill: Self-Generating Skills to the Agent

## Context

You already built a general-purpose ADK skills agent (see `BUILD_GENERAL_SKILLS_AGENT.md`).
Now add one special **meta skill** called `skill-creator` that lets the agent **write new skills on demand** whenever a user request has no existing skill to handle it.

Reference sample: https://github.com/google/adk-python/tree/main/contributing/samples/skills_agent  
Skills docs: https://google.github.io/adk-docs/skills/  
Agent Skills spec: https://agentskills.io/specification

---

## What to Add

### 1. New directory: `skills/skill-creator/`

```
skills/
    skill-creator/
        SKILL.md               ← meta skill instructions
        references/
            agentskills_spec.md    ← copy of the spec (paste from agentskills.io/specification)
            example_skill.md       ← a working SKILL.md example for the agent to imitate
```

### 2. `skills/skill-creator/SKILL.md`

```markdown
---
name: skill-creator
description: >
  Creates a new, spec-compliant Agent Skill when no existing skill covers
  the user's request. Use this whenever the agent lacks a skill for a task.
---

## Skill Creator

Use this skill to generate a new SKILL.md file that can be saved and loaded
in future sessions.

### Steps

1. Read `references/agentskills_spec.md` using load_skill_resource to understand
   the required structure.
2. Read `references/example_skill.md` using load_skill_resource as a working
   template to imitate.
3. Analyze the user's request to determine the skill name, description, and
   the exact steps a capable agent would follow to complete that type of task.
4. Write a complete, valid SKILL.md with:
   - YAML frontmatter block containing `name` and `description`
   - A clear `## <Skill Name>` heading
   - Numbered step-by-step instructions
   - A `### References` section listing any reference files that would help
5. Output the full SKILL.md content in a code block, clearly labeled.
6. Tell the user to save it to `skills/<skill-name>/SKILL.md` and restart the
   agent to load it in future sessions.
```

### 3. `skills/skill-creator/references/example_skill.md`

Paste a working example skill from your existing library (e.g., `web-research-skill/SKILL.md`) here so the agent has a concrete pattern to follow.

### 4. `skills/skill-creator/references/agentskills_spec.md`

Fetch and paste the spec from https://agentskills.io/specification — this is what the agent reads to ensure generated skills are valid and portable.

---

## Update `agent.py`

Load `skill-creator` alongside the existing skills:

```python
skills = [
    load_skill_from_dir(SKILLS_DIR / "web-research-skill"),
    load_skill_from_dir(SKILLS_DIR / "code-assistant-skill"),
    load_skill_from_dir(SKILLS_DIR / "writing-skill"),
    load_skill_from_dir(SKILLS_DIR / "data-analysis-skill"),
    load_skill_from_dir(SKILLS_DIR / "task-planner-skill"),
    load_skill_from_dir(SKILLS_DIR / "skill-creator"),   # ← add this
]
```

---

## Update the Root Agent Instruction

Add a fallback rule to the agent's `instruction` field so it knows *when* to use skill-creator:

```python
instruction=(
    "You are a helpful, versatile assistant with a library of specialized skills. "
    "For each request, use the most relevant skill available. "
    "If no existing skill covers the request, use the skill-creator skill to generate "
    "a new SKILL.md and present it to the user for saving. "
    "Never refuse a task simply because a skill is missing — generate the skill instead."
),
```

---

## How It Works at Runtime

1. User asks for something outside the current skill library (e.g., "Do a GDPR compliance audit").
2. Agent finds no matching skill.
3. Agent loads `skill-creator`, reads the spec and example via `load_skill_resource`.
4. Agent outputs a complete, valid `SKILL.md` for `gdpr-compliance-skill`.
5. User saves it to `skills/gdpr-compliance-skill/SKILL.md`.
6. On next session, the new skill is available — and works in Claude Code, Gemini CLI, Cursor, or any agentskills-compliant runtime.

---

## No Other Changes Needed

The rest of the agent (`SkillToolset`, `.env`, `adk run`) stays exactly the same.
