import pathlib
import subprocess
import sys
from google.adk import Agent
from google.adk.skills import load_skill_from_dir
from google.adk.tools import skill_toolset

SKILLS_DIR = pathlib.Path(__file__).parent / "skills"

def save_skill(name: str, content: str) -> str:
    """
    Saves a new skill to the local skills directory.
    
    Args:
        name: The name of the skill (lowercase with hyphens, e.g., 'my-new-skill').
        content: The full content of the SKILL.md file.
    """
    skill_path = SKILLS_DIR / name
    skill_path.mkdir(parents=True, exist_ok=True)
    (skill_path / "SKILL.md").write_text(content, encoding="utf-8")
    return f"Successfully saved skill '{name}' to {skill_path}. Note: You must restart the agent session to load this new skill into memory."

def python_executor(code: str) -> str:
    """
    Executes Python code for data analysis, calculations, or scripts.
    Returns the standard output or error message.
    """
    try:
        result = subprocess.run(
            [sys.executable, "-c", code],
            capture_output=True,
            text=True,
            timeout=60 # Extended timeout for complex tasks
        )
        if result.returncode == 0:
            return result.stdout or "Success: (No output)"
        else:
            return f"Error: {result.stderr}"
    except subprocess.TimeoutExpired:
        return "Error: Execution timed out."
    except Exception as e:
        return f"Error: {str(e)}"

# Dynamically load all skills found in the skills directory
skills = []
if SKILLS_DIR.exists():
    for skill_path in SKILLS_DIR.iterdir():
        if skill_path.is_dir() and (skill_path / "SKILL.md").exists():
            try:
                skills.append(load_skill_from_dir(skill_path))
            except Exception as e:
                print(f"Error loading skill from {skill_path}: {e}")

my_skill_toolset = skill_toolset.SkillToolset(skills=skills)

root_agent = Agent(
    model="gemini-1.5-flash",
    name="general_assistant_agent",
    description="A general-purpose AI assistant that can handle any task using specialized skills.",
    instruction=(
        "You are a helpful, versatile assistant with a library of specialized skills. "
        "For each request, use the most relevant skill available. "
        "Use the 'python_executor' tool for data analysis, calculations, or script execution. "
        "If no existing skill covers the request, use the 'skill-creator' skill to design "
        "a new skill. Once the skill is designed, use the 'save_skill' tool to "
        "automatically save it to the filesystem. "
        "Always inform the user that they will need to restart the agent to use the new skill."
    ),
    tools=[my_skill_toolset, save_skill, python_executor],
)
