import json

def parse_query(q: str):
    """Parse the query string and map to appropriate function with parameters."""
    import re

    q_lower = q.lower()

    # Pattern 1: Ticket Status
    ticket_pattern = r"status of ticket (\d+)"
    match = re.search(ticket_pattern, q_lower)
    if match:
        ticket_id = int(match.group(1))
        return {
            "name": "get_ticket_status",
            "arguments": json.dumps({"ticket_id": ticket_id})
        }

    # Pattern 2: Meeting Scheduling
    meeting_pattern = r"schedule a meeting on ([\d-]+) at ([\d:]+) in (room [a-z]|[a-z]+ room)"
    match = re.search(meeting_pattern, q_lower)
    if match:
        date = match.group(1)
        time = match.group(2)
        meeting_room = match.group(3)
        if meeting_room.startswith("room "):
            meeting_room = "Room " + meeting_room.split()[-1].upper()
        return {
            "name": "schedule_meeting",
            "arguments": json.dumps({"date": date, "time": time, "meeting_room": meeting_room})
        }

    # Pattern 3: Expense Balance
    expense_pattern = r"expense balance for employee (\d+)"
    match = re.search(expense_pattern, q_lower)
    if match:
        employee_id = int(match.group(1))
        return {
            "name": "get_expense_balance",
            "arguments": json.dumps({"employee_id": employee_id})
        }

    # Pattern 4: Performance Bonus
    bonus_pattern = r"performance bonus for employee (\d+) for (\d{4})"
    match = re.search(bonus_pattern, q_lower)
    if match:
        employee_id = int(match.group(1))
        current_year = int(match.group(2))
        return {
            "name": "calculate_performance_bonus",
            "arguments": json.dumps({"employee_id": employee_id, "current_year": current_year})
        }

    # Pattern 5: Office Issue Reporting
    issue_pattern = r"office issue (\d+) for the ([a-z]+) department"
    match = re.search(issue_pattern, q_lower)
    if match:
        issue_code = int(match.group(1))
        department = match.group(2).capitalize()
        return {
            "name": "report_office_issue",
            "arguments": json.dumps({"issue_code": issue_code, "department": department})
        }

    return {
        "name": "unknown",
        "arguments": json.dumps({"error": "Could not parse query"})
    }

# Test cases
test_queries = [
    "What is the status of ticket 83742?",
    "Schedule a meeting on 2025-02-15 at 14:00 in Room A.",
    "Show my expense balance for employee 10056.",
    "Calculate performance bonus for employee 10056 for 2025.",
    "Report office issue 45321 for the Facilities department."
]

print("Testing Query Parser\n" + "="*60)
for query in test_queries:
    result = parse_query(query)
    print(f"\nQuery: {query}")
    print(f"Result: {json.dumps(result, indent=2)}")
    print("-"*60)
