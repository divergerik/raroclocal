import os
import re
import json
import time
import asyncio
import traceback
from pathlib import Path
from pydantic import BaseModel, Field
from google import genai
from google.genai import types

# Load local codebase imports
from raroc_agent.agent import RarocAgent
from raroc_agent.config import Settings
from raroc_agent.loader import load_system_prompt

# Ensure we read environment variables from .env
from dotenv import load_dotenv
load_dotenv()

# Initialize the Gemini Client for grading/judging
# It will read the GEMINI_API_KEY or GOOGLE_API_KEY environment variable.
GOOGLE_API_KEY = os.environ.get("GOOGLE_API_KEY", os.environ.get("GEMINI_API_KEY", ""))
if not GOOGLE_API_KEY:
    print("Warning: GOOGLE_API_KEY or GEMINI_API_KEY is not set. The Gemini Judge grader will fail.")

client = genai.Client(api_key=GOOGLE_API_KEY)
JUDGE_MODEL = "gemini-2.5-flash"

# ── Structured Output Schema for Gemini Judge ───────────────────────────────

class JudgeGrade(BaseModel):
    passed: bool = Field(description="True if the response meets the criterion, False otherwise")
    reason: str = Field(description="A brief, one-sentence explanation of the grading decision")

# ── Graders implementation ───────────────────────────────────────────────────

GRADER_REGISTRY = {}

def register_grader(name):
    def decorator(fn):
        GRADER_REGISTRY[name] = fn
        return fn
    return decorator

@register_grader("response_contains")
def grade_response_contains(result, check, context=None):
    text = result["final_text"].lower()
    target = check.lower()
    if target in text:
        return {"score": 1.0, "reason": f"Found '{check}' in response"}
    return {"score": 0.0, "reason": f"'{check}' not found in response"}

@register_grader("response_numeric")
def grade_response_numeric(result, check, context=None):
    if isinstance(check, (int, float)):
        value, tolerance = float(check), 0.01
    else:
        value = float(check["value"])
        tolerance = float(check.get("tolerance", 0.01))

    # Extract all numbers from the response text
    numbers = re.findall(r"-?[\d,]+\.?\d*", result["final_text"])
    for num_str in numbers:
        try:
            num = float(num_str.replace(",", ""))
            if abs(num - value) <= tolerance:
                return {"score": 1.0, "reason": f"Found {num} (expected {value} +/- {tolerance})"}
        except ValueError:
            continue
    return {"score": 0.0, "reason": f"Expected {value} (+/- {tolerance}), found numbers: {numbers[:10]}"}

@register_grader("gemini_judge")
def grade_gemini_judge(result, check, context=None):
    query = context.get("query", "Unknown query") if context else "Unknown query"
    response_text = result["final_text"]

    system_instruction = (
        "You are an objective AI evaluation judge. Evaluate whether the agent's response "
        "meets the given criterion. Focus strictly on the criterion provided, ignoring other aspects."
    )

    prompt = f"""
    Original Query: {query}
    Agent Response: {response_text}
    Criterion to check: {check}
    """

    try:
        response = client.models.generate_content(
            model=JUDGE_MODEL,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.0,
                response_mime_type="application/json",
                response_schema=JudgeGrade,
            ),
        )
        grade = JudgeGrade.model_validate_json(response.text)
        return {
            "score": 1.0 if grade.passed else 0.0,
            "reason": f"Gemini Judge: {grade.reason}"
        }
    except Exception as e:
        return {"score": 0.0, "reason": f"Gemini Judge Error: {str(e)}"}

# ── Runner Logic ─────────────────────────────────────────────────────────────

async def run_single_task(task, agent, settings):
    start = time.time()
    query = task["query"]
    
    # We must reset the agent to ensure clean context for each task
    agent.reset()
    
    try:
        # Run agent.ask inside a thread pool since it's blocking
        answer = await asyncio.to_thread(agent.ask, query)
        error = None
    except Exception as e:
        answer = ""
        error = traceback.format_exc()

    elapsed = time.time() - start
    
    result = {
        "final_text": answer,
        "tool_calls": [] # No tools registered on the base agent currently
    }

    grades = []
    context = {"query": query, "task_id": task["id"]}
    
    if not error:
        for grader_spec in task.get("graders", []):
            grader_fn = GRADER_REGISTRY.get(grader_spec["type"])
            if not grader_fn:
                grades.append({
                    "type": grader_spec["type"],
                    "check": None,
                    "score": 0.0,
                    "reason": f"Unknown grader: {grader_spec['type']}"
                })
                continue
                
            for check in grader_spec.get("checks", []):
                try:
                    grade = grader_fn(result, check, context)
                    grades.append({
                        "type": grader_spec["type"],
                        "check": check,
                        "score": grade["score"],
                        "reason": grade["reason"]
                    })
                except Exception as ex:
                    grades.append({
                        "type": grader_spec["type"],
                        "check": check,
                        "score": 0.0,
                        "reason": f"Grader Exception: {str(ex)}"
                    })
    else:
        # Agent failed to run
        grades.append({
            "type": "execution",
            "check": None,
            "score": 0.0,
            "reason": f"Agent crashed: {error.splitlines()[-1]}"
        })

    passed = all(g["score"] == 1.0 for g in grades) if grades else False

    return {
        "task_id": task["id"],
        "task_description": task.get("description", ""),
        "query": query,
        "category": task.get("category", ""),
        "passed": passed,
        "grades": grades,
        "metrics": {
            "time": round(elapsed, 3),
        },
        "final_text": answer,
        "error": error
    }

async def main():
    # Load config and agent
    try:
        settings = Settings()
        system_prompt = load_system_prompt(settings.docs_dir)
        agent = RarocAgent(system_prompt=system_prompt, settings=settings)
        print(f"Agent successfully initialized with provider '{settings.provider}' using model '{settings.model}'.")
    except Exception as e:
        print(f"Error initializing agent: {e}")
        print("Please check your .env configuration. Setting a default fallback settings just to check...")
        # Fallback settings to avoid crashing before running
        try:
            settings = Settings(provider="gemini", model="gemini-2.5-flash")
            system_prompt = load_system_prompt(settings.docs_dir)
            agent = RarocAgent(system_prompt=system_prompt, settings=settings)
        except Exception as ex:
            print(f"Fatal setup error: {ex}")
            return

    # Load test cases
    cases_file = Path(__file__).parent / "eval_cases.json"
    if not cases_file.exists():
        print(f"Error: Could not find {cases_file}")
        return

    with open(cases_file, "r") as f:
        tasks = json.load(f)

    print(f"Running evaluation suite: {len(tasks)} tasks...")
    
    # Run tasks sequentially or in a thread pool (we do sequential to avoid API rate limits on free keys)
    results = []
    for task in tasks:
        print(f"  Running [{task['id']}]...")
        res = await run_single_task(task, agent, settings)
        results.append(res)

    # Save results
    results_dir = Path(__file__).parent / "eval_results"
    results_dir.mkdir(exist_ok=True)
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    filename = results_dir / f"eval_{settings.provider}_{timestamp}.json"
    
    output_data = {
        "config": {
            "provider": settings.provider,
            "model": settings.model,
            "num_tasks": len(tasks),
            "timestamp": timestamp
        },
        "results": results
    }
    
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(output_data, f, indent=2, ensure_ascii=False)
        
    # Print summary
    passed_count = sum(1 for r in results if r["passed"])
    total_count = len(results)
    
    print("\n" + "=" * 60)
    print(f"EVALUATION COMPLETE: {passed_count}/{total_count} passed ({passed_count/total_count*100:.0f}%)")
    print(f"Results saved to: {filename}")
    print("=" * 60)
    
    # Category Breakdown
    categories = {}
    for r in results:
        cat = r["category"]
        categories.setdefault(cat, {"passed": 0, "total": 0})
        categories[cat]["total"] += 1
        if r["passed"]:
            categories[cat]["passed"] += 1
            
    print("\nBreakdown by Category:")
    for cat, stat in categories.items():
        print(f"  - {cat:20s}: {stat['passed']}/{stat['total']} ({stat['passed']/stat['total']*100:.0f}%)")
        
    print("\nDetailed Tasks:")
    for r in results:
        status = "PASS" if r["passed"] else "FAIL"
        print(f"  [{status}] {r['task_id']}: {r['task_description']}")
        for g in r["grades"]:
            mark = "✓" if g["score"] == 1.0 else "✗"
            print(f"    {mark} {g['type']}: {g['reason']}")
        if r["error"]:
            print(f"    Error during execution: {r['error'].splitlines()[-1]}")
            
    print("=" * 60 + "\n")

if __name__ == "__main__":
    asyncio.run(main())
