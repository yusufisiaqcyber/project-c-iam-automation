import glob
import json
import sys


def check_policy_file(filepath):
    with open(filepath, "r") as f:
        data = json.load(f)

    violations = []
    for stmt in data.get("Statement", []):
        if stmt.get("Effect") != "Allow":
            continue

        actions = stmt.get("Action", [])
        if isinstance(actions, str):
            actions = [actions]
        if "*" in actions:
            violations.append(f"Wildcard Action '*' found in {filepath}")

        resources = stmt.get("Resource", [])
        if isinstance(resources, str):
            resources = [resources]
        if "*" in resources:
            violations.append(f"Wildcard Resource '*' found in {filepath}")

    return violations


if __name__ == "__main__":
    # Scan all JSON policies in policies/ and any file passed as an argument
    files_to_scan = sys.argv[1:] if len(sys.argv) > 1 else glob.glob("policies/**/*.json", recursive=True)
    all_violations = []

    for file in files_to_scan:
        all_violations.extend(check_policy_file(file))

    if all_violations:
        for v in all_violations:
            print(f"❌ SECURITY BLOCK: {v}")
        sys.exit(1)

    print("✅ Policy assertion passed: No wildcard permissions found.")

