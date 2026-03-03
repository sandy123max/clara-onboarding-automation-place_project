def get_empty_schema(account_id, company_name):
    return {
        "account_id": account_id,
        "company_name": company_name,
        "business_hours": {
            "days": [],
            "start": None,
            "end": None,
            "timezone": None
        },
        "office_address": None,
        "services_supported": [],
        "emergency_definition": [],
        "emergency_routing_rules": {},
        "non_emergency_routing_rules": {},
        "call_transfer_rules": {
            "timeout_seconds": None,
            "retry_count": None,
            "fallback_message": None
        },
        "integration_constraints": [],
        "after_hours_flow_summary": "",
        "office_hours_flow_summary": "",
        "questions_or_unknowns": [],
        "notes": ""
    }