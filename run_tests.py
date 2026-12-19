
from engine.test_engine import execute_all_tests


print("AGENT RELIABILITY TEST HARNESS")
print("--------------------------------")

results = execute_all_tests()

total = len(results)
passed = sum(r["passed"] for r in results)
failed = total - passed

print("\nTEST RESULTS")
print("--------------------------------")

for result in results:
    status = "PASS" if result["passed"] else "FAIL"
    print(result["test_name"], ":", status)

    if not result["passed"]:
        print("Expected Tool:", result["expected_tool"])
        print("Actual Tool:", result["actual_tool"])
        print("Expected Arguments:", result["expected_arguments"])
        print("Actual Arguments:", result["actual_arguments"])
        print("------------------------")

print("\nSUMMARY")
print("--------------------------------")
print("Total Tests:", total)
print("Passed:", passed)
print("Failed:", failed)

if total:
    accuracy = (passed / total) * 100
    print("Success Rate:", round(accuracy, 2), "%")
