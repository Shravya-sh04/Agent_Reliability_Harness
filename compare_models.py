from engine.test_engine import execute_all_tests

MODELS = [
    "qwen2.5:3b",
    "llama3.2:3b"
]

comparison = {}

for model in MODELS:
    print("\n" + "=" * 50)
    print(f"TESTING MODEL: {model}")
    print("=" * 50)

    results = execute_all_tests(model)

    total = len(results)
    passed = sum(1 for result in results if result["passed"])
    failed = total - passed

    accuracy = (passed / total * 100) if total else 0

    comparison[model] = {
        "total": total,
        "passed": passed,
        "failed": failed,
        "accuracy": accuracy
    }

print("\n\n========== MODEL COMPARISON ==========")

for model, result in comparison.items():
    print(f"\nModel: {model}")
    print(f"Total tests: {result['total']}")
    print(f"Passed: {result['passed']}")
    print(f"Failed: {result['failed']}")
    print(f"Accuracy: {result['accuracy']:.2f}%")

print("\n========== COMPARISON COMPLETED ==========")
