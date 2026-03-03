import copy
from extractor import extract_from_transcript


def apply_patch(v1_data, onboarding_transcript, account_id, company_name):
    updated_data = copy.deepcopy(v1_data)
    changes = []

    onboarding_data = extract_from_transcript(
        onboarding_transcript,
        account_id,
        company_name
    )

    for key in onboarding_data:

        if key == "questions_or_unknowns":
            old_list = set(v1_data.get(key, []))
            new_list = set(onboarding_data.get(key, []))

            removed = old_list - new_list
            added = new_list - old_list

            if removed or added:
                updated_data[key] = list(new_list)

                for item in removed:
                    changes.append({
                        "field": "questions_or_unknowns.removed",
                        "value": item
                    })

                for item in added:
                    changes.append({
                        "field": "questions_or_unknowns.added",
                        "value": item
                    })

            continue

      
        if isinstance(onboarding_data[key], dict):

            for subkey in onboarding_data[key]:
                new_val = onboarding_data[key][subkey]
                old_val = v1_data.get(key, {}).get(subkey)

                if new_val and new_val != old_val:
                    updated_data[key][subkey] = new_val

                    changes.append({
                        "field": f"{key}.{subkey}",
                        "old": old_val,
                        "new": new_val
                    })

        else:
            new_val = onboarding_data[key]
            old_val = v1_data.get(key)

            if new_val and new_val != old_val:
                updated_data[key] = new_val

                changes.append({
                    "field": key,
                    "old": old_val,
                    "new": new_val
                })

    return updated_data, changes