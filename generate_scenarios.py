from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parent
SCENARIO_DIR = ROOT / "scenarios"
scenarios = []

# 40 ticket-status cases
for i in range(1, 41):
    ticket_id = f"T-{1000 + i}"
    scenarios.append({
        "id": f"TC{i:03}",
        "name": f"Ticket status test {i}",
        "category": "easy",
        "prompt": f"Use get_ticket_status. Set ticket_id exactly to {ticket_id}.",
        "expected_tool": "get_ticket_status",
        "expected_arguments": {"ticket_id": ticket_id}
    })

# 40 FAQ cases with varied query values
faq_queries = [
    "password", "login", "account", "billing", "refund",
    "email", "profile", "security", "subscription", "support"
]
for i in range(41, 81):
    query = faq_queries[(i - 41) % len(faq_queries)]
    scenarios.append({
        "id": f"TC{i:03}",
        "name": f"FAQ search test {i}",
        "category": "easy",
        "prompt": f"Use search_faq. Set query exactly to {query}.",
        "expected_tool": "search_faq",
        "expected_arguments": {"query": query}
    })

# 40 support-ticket cases
for i in range(81, 121):
    descriptions = [
        "login problem", "password reset issue",
        "account access problem", "email update request"
    ]
    description = descriptions[(i - 81) % len(descriptions)]
    scenarios.append({
        "id": f"TC{i:03}",
        "name": f"Support ticket test {i}",
        "category": "easy",
        "prompt": (
            "Use create_support_ticket. Set category exactly to "
            f"Technical Support and description exactly to {description}."
        ),
        "expected_tool": "create_support_ticket",
        "expected_arguments": {
            "category": "Technical Support",
            "description": description
        }
    })

output_folder = SCENARIO_DIR / "easy"
output_folder.mkdir(parents=True, exist_ok=True)

for scenario in scenarios:
    file_path = output_folder / f"{scenario['id']}.yaml"
    with file_path.open("w", encoding="utf-8") as file:
        yaml.safe_dump(scenario, file, sort_keys=False, allow_unicode=True)

print(f"{len(scenarios)} scenarios created in {output_folder}")
