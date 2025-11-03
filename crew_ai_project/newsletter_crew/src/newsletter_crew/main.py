#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from .crew_ai_project import NewsletterCrew

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# This main file is intended to be a way for you to run your
# crew locally, so refrain from adding unnecessary logic into this file.
# Replace with inputs you want to test with, it will automatically
# interpolate any tasks and agents information

def run():
    """
    Run the crew.
    """
    inputs = {
        'topic': 'AI LLMs',
        'current_year': str(datetime.now().year)
    }

    try:
        NewsletterCrew().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "topic": "AI LLMs",
        'current_year': str(datetime.now().year)
    }
    try:
        NewsletterCrew().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        NewsletterCrew().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic": "AI LLMs",
        "current_year": str(datetime.now().year)
    }

    try:
        NewsletterCrew().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")

def run_with_trigger():
    """
    Run the crew with trigger payload.
    """
    import json

    if len(sys.argv) < 2:
        raise Exception("No trigger payload provided. Please provide JSON payload as argument.")

    try:
        trigger_payload = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        raise Exception("Invalid JSON payload provided as argument")

    inputs = {
        "crewai_trigger_payload": trigger_payload,
        "topic": "",
        "current_year": ""
    }

    try:
        result = NewsletterCrew().crew().kickoff(inputs=inputs)
        return result
    except Exception as e:
        raise Exception(f"An error occurred while running the crew with trigger: {e}")









def extract_scores(markdown_text: str):
    """
    Look for numeric scores inside the Quality Score section of the LLM output.
    Example expected lines:
      - Grammar: 9/10
      - Clarity: 8/10
      - Readability: 9/10
    """
    pattern = r"Grammar:\s*(\d+)/10.*?Clarity:\s*(\d+)/10.*?Readability:\s*(\d+)/10"
    match = re.search(pattern, markdown_text, flags=re.IGNORECASE | re.DOTALL)
    if match:
        g, c, r = map(int, match.groups())
        avg = round((g + c + r) / 3, 2)
        return g, c, r, avg
    return None, None, None, None





def run_proofreader(topic: str, draft: str):
    """Run the grammar reviewer and print numeric scores at the end."""
    c = NewsletterCrew()
    crew = c.crew_for_proofread()
    print(f"🔍 Running grammar review for topic: {topic}\n")
    result = crew.kickoff(inputs={"topic": topic, "draft": draft})

    print("\n--- FULL REVIEW REPORT ---\n")
    print(result)

    g, c_, r, avg = extract_scores(result)
    print("\n===============================")
    if g:
        print(f"🧾 QUALITY SCORES (out of 10)")
        print(f"Grammar     : {g}/10")
        print(f"Clarity     : {c_}/10")
        print(f"Readability : {r}/10")
        print(f"✅ Average   : {avg}/10")
    else:
        print("⚠️ No numeric scores detected — make sure your agent always outputs them "
              "in a 'Quality Score' section (Grammar:/Clarity:/Readability:).")
    print("===============================\n")
    return result


if __name__ == "__main__":
    topic = "Salesforce Automation Newsletter"
    draft = """
# Smart Automation in Salesforce

Salesforce continue's to push it's automation capabilities, making repetetive tasks easyer and faster.
Admins can now leverage Flow Orchestrator and Copilot to automate end-to-end workflows.

This week we breakdown three examples from real companies and share common pitfalls.
"""
    run_proofreader(topic, draft)

