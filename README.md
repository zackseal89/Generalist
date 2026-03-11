# General-Purpose AI Assistant Agent

This is a general-purpose AI assistant built using Google's Agent Development Kit (ADK).
It uses a skills-based architecture to handle a wide range of tasks, including web research,
coding assistance, writing, data analysis, and task planning.

## Features

- **Skills-Based Architecture**: Dynamically loads specialized skills on demand.
- **Web Research Skill**: Search and summarize information from the web.
- **Code Assistant Skill**: Write, explain, and debug code.
- **Writing Skill**: Draft professional emails, reports, and blog posts.
- **Data Analysis Skill**: Analyze structured data and CSV content.
- **Task Planner Skill**: Break down goals into actionable steps.
- **Skill Creator (Meta Skill)**: Generates new, spec-compliant skills when a task is not covered by existing ones.

## Getting Started

### Prerequisites

- Python 3.10+
- Google API Key or Vertex AI credentials

### Installation

1. Install the ADK (stable version):
   ```bash
   pip install google-adk
   ```

2. Clone this repository and navigate to the project root.

3. Set up the environment:
   ```bash
   cp general_skills_agent/.env.example .env
   # Add your GOOGLE_API_KEY to the .env file
   ```

### Running the Agent

You can run the agent in different ways:

- **Interactive CLI**:
  ```bash
  adk run general_skills_agent/
  ```

- **Web UI**:
  ```bash
  adk web
  # Open the provided URL in your browser and select 'general_assistant_agent'
  ```

- **API Server**:
  ```bash
  adk api_server
  ```
