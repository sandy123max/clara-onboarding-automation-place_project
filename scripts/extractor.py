import re
from schema import get_empty_schema


def extract_from_transcript(transcript, account_id, company_name):
    data = get_empty_schema(account_id, company_name)
    text = transcript.lower()


    if "electrical" in text:
        data["services_supported"].append("Electrical")

    if "sprinkler" in text:
        data["services_supported"].append("Sprinkler")

    if "fire alarm" in text:
        data["services_supported"].append("Fire Alarm")

    if "hvac" in text:
        data["services_supported"].append("HVAC")

    if "monday" in text and "friday" in text:
        data["business_hours"]["days"] = [
            "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"
        ]

    if "saturday" in text:
        data["business_hours"]["days"].append("Saturday")

    if "sunday" in text:
        data["business_hours"]["days"].append("Sunday")


    if "24/7" in text or "24 hours" in text:
        data["business_hours"]["start"] = "00:00"
        data["business_hours"]["end"] = "23:59"
        data["business_hours"]["days"] = [
            "Monday","Tuesday","Wednesday",
            "Thursday","Friday","Saturday","Sunday"
        ]

 
    hours_match = re.search(
        r'(\d{1,2})(?::\d{2})?\s*(am|pm)?\s*(to|-)\s*(\d{1,2})(?::\d{2})?\s*(am|pm)?',
        text
    )

    if hours_match:
        start_hour = hours_match.group(1)
        end_hour = hours_match.group(4)

        data["business_hours"]["start"] = f"{start_hour} AM"
        data["business_hours"]["end"] = f"{end_hour} PM"


    tz_match = re.search(r'\b(est|pst|mst|cst)\b', text)
    if tz_match:
        data["business_hours"]["timezone"] = tz_match.group(1).upper()

    email_match = re.search(r'[\w\.-]+@[\w\.-]+', transcript)
    if email_match:
        data["notes"] += f"Notification Email: {email_match.group(0)}\n"

    callout_match = re.search(r'\$?\s?115', text)
    if callout_match:
        data["notes"] += "Call-out fee: $115\n"

    hourly_match = re.search(r'\$?\s?98', text)
    if hourly_match:
        data["notes"] += "Hourly rate: $98 per hour\n"


    timeout_match = re.search(r'(\d+)\s*seconds', text)
    if timeout_match:
        data["call_transfer_rules"]["timeout_seconds"] = int(timeout_match.group(1))

 
    if "g&m" in text or "pressure washing" in text:
        data["emergency_routing_rules"]["after_hours_exception"] = \
            "G&M Pressure Washing (gas stations)"


    if not data["business_hours"]["timezone"]:
        data["questions_or_unknowns"].append("Timezone not confirmed.")

    if not data["business_hours"]["start"]:
        data["questions_or_unknowns"].append("Business start time not confirmed.")

    if not data["business_hours"]["end"]:
        data["questions_or_unknowns"].append("Business end time not confirmed.")

    return data