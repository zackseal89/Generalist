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
6. Use the `save_skill` tool to save the new skill into its own folder in the `skills/` directory.
7. Inform the user that the skill has been successfully saved and that they will need to restart the agent for the new skill to become active.
