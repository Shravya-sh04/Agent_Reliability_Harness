
import time
from engine.runner import run_agent_test
from engine.validator import validate_arguments
from engine.evaluator import evaluate_test_case
from engine.scenario_loader import load_scenarios
from database.db import initialize_db, save_run


def execute_all_tests(model="qwen2.5:3b"):
    initialize_db()

    scenarios = load_scenarios()
    results = []

    total = len(scenarios)

    print(f"\nTotal tests: {total}", flush=True)

    for index, scenario in enumerate(scenarios, 1):
        print(
            f"\nRunning test {index}/{total}: {scenario['name']}",
            flush=True
        )

        start_time = time.time()

        response = run_agent_test(
            scenario["prompt"],
            model
        )

        elapsed = round(time.time() - start_time, 2)

        if not response["success"]:
            actual_tool = None
            actual_arguments = {}
            validation = {"valid": False}
        else:
            actual_tool = response["tool_name"]
            actual_arguments = response["arguments"]

            if actual_tool:
                validation = validate_arguments(
                    actual_tool,
                    actual_arguments
                )
            else:
                validation = {"valid": False}

        evaluation = evaluate_test_case(
            scenario["expected_tool"],
            scenario["expected_arguments"],
            actual_tool,
            actual_arguments,
            validation
        )

        result = {
            "test_name": scenario["name"],
            "model": model,
            "expected_tool": scenario["expected_tool"],
            "actual_tool": actual_tool,
            "expected_arguments": scenario["expected_arguments"],
            "actual_arguments": actual_arguments,
            "passed": evaluation["passed"],
            "details": evaluation
        }

        save_run(result)
        results.append(result)

        print(
            f"Result: {'PASS' if evaluation['passed'] else 'FAIL'}"
            f" | Time: {elapsed}s",
            flush=True
        )

    print("\nAll tests completed!", flush=True)

    return results
