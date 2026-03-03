import json
import os
from patch_engine import apply_patch
from agent_generator import generate_agent_spec

def load_file(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def run_onboarding():
    account_id = "ben_electric"
    company_name = "Ben's Electric Solutions"

  
    v1_path = f"outputs/accounts/{account_id}/v1/memo.json"
    onboarding_path = f"data/{account_id}/ben_onboarding.txt"

    with open(v1_path, "r") as f:
        v1_data = json.load(f)

    
    onboarding_transcript = load_file(onboarding_path)

  
    updated_data, changes = apply_patch(
        v1_data,
        onboarding_transcript,
        account_id,
        company_name
    )

    
    v2_path = f"outputs/accounts/{account_id}/v2"
    os.makedirs(v2_path, exist_ok=True)

    with open(f"{v2_path}/memo.json", "w") as f:
        json.dump(updated_data, f, indent=4)


    agent_spec = generate_agent_spec(updated_data)
    agent_spec["version"] = "v2"

    with open(f"{v2_path}/agent_spec.json", "w") as f:
        json.dump(agent_spec, f, indent=4)


    with open(f"{v2_path}/changes.json", "w") as f:
        json.dump(changes, f, indent=4)

    print("✅ v2 + changelog generated successfully!")

if __name__ == "__main__":
    run_onboarding()