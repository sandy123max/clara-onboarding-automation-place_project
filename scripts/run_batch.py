import os
import json
from extractor import extract_from_transcript
from patch_engine import apply_patch
from agent_generator import generate_agent_spec

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DATA_DEMO = os.path.join(BASE_DIR, "data", "demo")
DATA_ONBOARDING = os.path.join(BASE_DIR, "data", "onboarding")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs", "accounts")


def ensure_dir(path):
    if not os.path.exists(path):
        os.makedirs(path)


def process_demo_files():
    print("Processing Demo Files...")

    for file in os.listdir(DATA_DEMO):
        if not file.endswith(".txt"):
            continue

        account_id = file.replace(".txt", "")
        company_name = account_id.replace("_", " ").title()

        demo_path = os.path.join(DATA_DEMO, file)

        with open(demo_path, "r", encoding="utf-8") as f:
            transcript = f.read()

        memo = extract_from_transcript(transcript, account_id, company_name)
        agent_spec = generate_agent_spec(memo, version="v1")

        v1_path = os.path.join(OUTPUT_DIR, account_id, "v1")
        ensure_dir(v1_path)

        with open(os.path.join(v1_path, "memo.json"), "w") as f:
            json.dump(memo, f, indent=4)

        with open(os.path.join(v1_path, "agent_spec.json"), "w") as f:
            json.dump(agent_spec, f, indent=4)

        print(f"Generated v1 for {account_id}")


def process_onboarding_files():
    print("Processing Onboarding Files...")

    for file in os.listdir(DATA_ONBOARDING):
        if not file.endswith(".txt"):
            continue

        account_id = file.replace(".txt", "")
        company_name = account_id.replace("_", " ").title()

        onboarding_path = os.path.join(DATA_ONBOARDING, file)

        with open(onboarding_path, "r", encoding="utf-8") as f:
            onboarding_transcript = f.read()

        v1_memo_path = os.path.join(OUTPUT_DIR, account_id, "v1", "memo.json")

        if not os.path.exists(v1_memo_path):
            print(f"Skipping {account_id}, no v1 found.")
            continue

        with open(v1_memo_path, "r") as f:
            v1_data = json.load(f)

        updated_data, changes = apply_patch(
            v1_data,
            onboarding_transcript,
            account_id,
            company_name
        )

        agent_spec_v2 = generate_agent_spec(updated_data, version="v2")

        v2_path = os.path.join(OUTPUT_DIR, account_id, "v2")
        ensure_dir(v2_path)

        with open(os.path.join(v2_path, "memo.json"), "w") as f:
            json.dump(updated_data, f, indent=4)

        with open(os.path.join(v2_path, "agent_spec.json"), "w") as f:
            json.dump(agent_spec_v2, f, indent=4)

        with open(os.path.join(v2_path, "changes.json"), "w") as f:
            json.dump(changes, f, indent=4)

        print(f"Generated v2 for {account_id}")


if __name__ == "__main__":
    ensure_dir(OUTPUT_DIR)
    process_demo_files()
    process_onboarding_files()
    print("Batch processing complete.")