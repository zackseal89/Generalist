# Build a General-Purpose ADK Skills Agent

## Overview

Your task is to build a **general-purpose AI assistant agent** using Google's Agent Development Kit (ADK) that leverages the **Skills** system to handle any type of task. This is inspired by the official [`skills_agent`](https://github.com/google/adk-python/tree/main/contributing/samples/skills_agent) sample, but generalized to support any domain rather than a single use case (e.g., just weather).

---

## Key References

| Resource | URL |
|---|---|
| Official Skills docs | https://google.github.io/adk-docs/skills/ |
| skills_agent sample | https://github.com/google/adk-python/tree/main/contributing/samples/skills_agent |
| Agent Skill specification | https://agentskills.io/specification |
| ADK LLM Agents | https://google.github.io/agents/llm-agents/ |
| ADK Custom Tools | https://google.github.io/tools-custom/function-tools/ |
| ADK Multi-agent systems | https://google.github.io/agents/multi-agents/ |
| Full ADK Python API reference | https://google.github.io/api-reference/python/ |
| ADK llms.txt (for AI coding) | https://google.github.io/llms.txt |
| ADK llms-full.txt (full context) | https://google.github.io/llms-full.txt |

> **Tip:** Feed `llms-full.txt` into your context window for the most up-to-date API details.

---

## What to Build

### Goal
A single root `LlmAgent` that uses `SkillToolset` to dynamically load domain-specific skills on demand. The agent should be capable of handling **any task category** by routing to the appropriate skill.

### Suggested Skill Domains to Start With
- `web-research-skill` — search and summarize information
- `code-assistant-skill` — write, explain, and debug code
- `writing-skill` — draft emails, reports, blog posts
- `data-analysis-skill` — analyze structured data or CSV content
- `task-planner-skill` — break down goals into actionable steps

Each skill is self-contained and follows the ADK Skill specification directory structure.

---

## Project Structure

```
general_skills_agent/
    agent.py               # Root agent definition
    __init__.py
    .env                   # GOOGLE_API_KEY or Vertex AI credentials
    skills/
        web-research-skill/
            SKILL.md
            references/
                search_tips.md
        code-assistant-skill/
            SKILL.md
            references/
                languages.md
                patterns.md
        writing-skill/
            SKILL.md
            references/
                tone_guide.md
        data-analysis-skill/
            SKILL.md
            references/
                analysis_patterns.md
        task-planner-skill/
            SKILL.md
```

---

## How Skills Work (ADK Skills System)

Skills are structured in 3 levels:

- **L1 — Metadata** (SKILL.md frontmatter): Used for skill discovery. Contains `name` and `description`.
- **L2 — Instructions** (SKILL.md body): Loaded when the skill is triggered. Contains step-by-step instructions for the agent.
- **L3 — Resources** (subdirectories): Loaded on demand.
  - `references/` — extra Markdown files (guides, API docs, workflows)
  - `assets/` — templates, schemas, examples
  - `scripts/` — executable scripts *(not yet supported — known limitation)*

> The ADK Skills feature is **experimental** as of v1.25.0. Script execution is not yet supported.

---

## Core Code Pattern

### `agent.py`

```python
import pathlib
from google.adk import Agent
from google.adk.skills import load_skill_from_dir
from google.adk.tools import skill_toolset

SKILLS_DIR = pathlib.Path(__file__).parent / "skills"

# Load all skills
skills = [
    load_skill_from_dir(SKILLS_DIR / "web-research-skill"),
    load_skill_from_dir(SKILLS_DIR / "code-assistant-skill"),
    load_skill_from_dir(SKILLS_DIR / "writing-skill"),
    load_skill_from_dir(SKILLS_DIR / "data-analysis-skill"),
    load_skill_from_dir(SKILLS_DIR / "task-planner-skill"),
]

my_skill_toolset = skill_toolset.SkillToolset(skills=skills)

root_agent = Agent(
    model="gemini-2.5-flash",
    name="general_assistant_agent",
    description="A general-purpose AI assistant that can handle any task using specialized skills.",
    instruction=(
        "You are a helpful, versatile assistant. "
        "Analyze the user's request, identify the most relevant skill, "
        "and use it to complete the task thoroughly. "
        "If multiple skills are needed, apply them in sequence. "
        "Always explain what you're doing and provide high-quality results."
    ),
    tools=[my_skill_toolset],
)
```

### Example SKILL.md (for `web-research-skill`)

```markdown
---
name: web-research-skill
description: Search and summarize information from the web on any topic.
---

## Web Research Skill

Use this skill when the user asks for current information, facts, comparisons,
or summaries about any topic.

### Steps
1. Identify the core question or topic from the user's request.
2. Break it down into 2–3 focused search queries.
3. Synthesize results into a clear, structured summary.
4. Cite sources where relevant.
5. Highlight any uncertainties or gaps in the available information.
```

---

## Inline Skill Alternative (code-defined)

For skills you want to define dynamically in code rather than files:

```python
from google.adk.skills import models

writing_skill = models.Skill(
    frontmatter=models.Frontmatter(
        name="writing-skill",
        description="Draft professional written content such as emails, reports, and blog posts.",
    ),
    instructions=(
        "Step 1: Identify the type of content (email, report, blog post, etc.). "
        "Step 2: Determine the audience and tone. "
        "Step 3: Use the 'references/tone_guide.md' for tone guidance. "
        "Step 4: Draft the content with a clear structure. "
        "Step 5: Review for clarity and polish."
    ),
    resources=models.Resources(
        references={
            "tone_guide.md": (
                "- Professional emails: formal, concise, action-oriented.\n"
                "- Blog posts: conversational, informative, engaging.\n"
                "- Reports: structured, objective, data-backed."
            ),
        },
    ),
)
```

---

## Installation & Setup

```bash
# Install ADK (stable)
pip install google-adk

# Or install latest dev version
pip install git+https://github.com/google/adk-python.git@main

# Set up environment
cp .env.example .env
# Add your GOOGLE_API_KEY or configure Vertex AI credentials
```

### `.env` example
```
GOOGLE_API_KEY=your_key_here
# OR for Vertex AI:
# GOOGLE_CLOUD_PROJECT=your_project
# GOOGLE_CLOUD_LOCATION=us-central1
```

---

## Running the Agent

```bash
# Interactive CLI
adk run general_skills_agent/

# Web UI (browser)
adk web
# Then open the provided URL and select the agent from the dropdown

# API server
adk api_server
```

---

## Optional: Add Standard Tools Alongside Skills

The root agent can also have regular function tools in addition to skills:

```python
from google.adk.tools import google_search

root_agent = Agent(
    ...
    tools=[
        my_skill_toolset,
        google_search,           # built-in Google Search
    ],
)
```

---

## Optional: Multi-Agent Architecture

For more advanced task handling, consider a coordinator + sub-agents pattern:

```python
from google.adk.agents import SequentialAgent

research_then_write = SequentialAgent(
    name="research_and_write",
    agents=[research_agent, writing_agent]
)
```

Reference: https://google.github.io/agents/multi-agents/

---

## Testing

Run locally with the ADK dev UI to test each skill interactively. Try prompts like:
- `"Research the latest trends in renewable energy"`
- `"Write me a professional email declining a meeting"`
- `"Help me write a Python function to parse JSON"`
- `"Plan a 3-month roadmap for launching a product"`

---

## Known Limitations to Be Aware Of

- The `scripts/` directory inside skills is **not yet executable** — do not rely on it.
- The Skills feature is marked **experimental** in ADK v1.25.0+.
- Skills are optimized for Gemini models; behavior with other models may vary.

---

## Summary

| What | How |
|---|---|
| Framework | Google ADK (`google-adk`) |
| Agent type | `LlmAgent` (via `Agent` class) |
| Skills loading | `load_skill_from_dir()` or `models.Skill()` |
| Skills packaging | `SkillToolset` |
| Skill spec | `SKILL.md` with frontmatter + body + `references/` |
| Model | `gemini-2.5-flash` (recommended) |
| Run locally | `adk run` or `adk web` |
