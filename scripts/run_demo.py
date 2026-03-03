import json
import os
from extractor import extract_from_transcript
from agent_generator import generate_agent_spec

def load_transcript(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()

def run_demo():
    transcript_path = "data/ben_electric/ben_demo.txt"
    account_id = "ben_electric"
    company_name = "Ben's Electric Solutions"

    transcript = load_transcript(transcript_path)
    memo = extract_from_transcript(transcript, account_id, company_name)
    agent_spec = generate_agent_spec(memo)

    output_path = f"outputs/accounts/{account_id}/v1"
    os.makedirs(output_path, exist_ok=True)

    with open(f"{output_path}/memo.json", "w") as f:
        json.dump(memo, f, indent=4)

    with open(f"{output_path}/agent_spec.json", "w") as f:
        json.dump(agent_spec, f, indent=4)

    print("✅ v1 generated successfully!")

if __name__ == "__main__":
    run_demo()