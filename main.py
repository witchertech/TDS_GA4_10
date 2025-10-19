from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
import re
import json

app = FastAPI()

# Enable CORS for all origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Pre-defined function signatures (for reference)
# get_ticket_status(ticket_id: int)
# schedule_meeting(date: str, time: str, meeting_room: str)
# get_expense_balance(employee_id: int)
# calculate_performance_bonus(employee_id: int, current_year: int)
# report_office_issue(issue_code: int, department: str)

def format_department_name(dept: str) -> str:
    """Format department name with proper capitalization."""
    # Common abbreviations that should be all caps
    abbreviations = ["it", "hr", "pr", "qa", "rd"]

    if dept.lower() in abbreviations:
        return dept.upper()
    else:
        return dept.capitalize()

def parse_query(q: str):
    """Parse the query string and map to appropriate function with parameters."""

    q_lower = q.lower()

    # Pattern 1: Ticket Status
    # "What is the status of ticket 83742?"
    ticket_pattern = r"status of ticket (\d+)"
    match = re.search(ticket_pattern, q_lower)
    if match:
        ticket_id = int(match.group(1))
        return {
            "name": "get_ticket_status",
            "arguments": json.dumps({"ticket_id": ticket_id})
        }

    # Pattern 2: Meeting Scheduling
    # "Schedule a meeting on 2025-02-15 at 14:00 in Room A."
    meeting_pattern = r"schedule a meeting on ([\d-]+) at ([\d:]+) in (.+?)(?:\.|$)"
    match = re.search(meeting_pattern, q_lower)
    if match:
        date = match.group(1)
        time = match.group(2)
        meeting_room = match.group(3).strip()
        # Capitalize room name properly (e.g., "room a" -> "Room A")
        if meeting_room.startswith("room "):
            meeting_room = "Room " + meeting_room.split()[-1].upper()
        return {
            "name": "schedule_meeting",
            "arguments": json.dumps({"date": date, "time": time, "meeting_room": meeting_room})
        }

    # Pattern 3: Expense Balance
    # "Show my expense balance for employee 10056."
    expense_pattern = r"expense balance for employee (\d+)"
    match = re.search(expense_pattern, q_lower)
    if match:
        employee_id = int(match.group(1))
        return {
            "name": "get_expense_balance",
            "arguments": json.dumps({"employee_id": employee_id})
        }

    # Pattern 4: Performance Bonus
    # "Calculate performance bonus for employee 10056 for 2025."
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
    # "Report office issue 45321 for the Facilities department."
    # Also matches: "Report office issue 63333 for IT"
    issue_pattern = r"office issue (\d+) for (?:the )?([a-z]+)(?: department)?"
    match = re.search(issue_pattern, q_lower)
    if match:
        issue_code = int(match.group(1))
        department = format_department_name(match.group(2))
        return {
            "name": "report_office_issue",
            "arguments": json.dumps({"issue_code": issue_code, "department": department})
        }

    # If no pattern matches
    return {
        "name": "unknown",
        "arguments": json.dumps({"error": "Could not parse query"})
    }

@app.get("/")
def root():
    return {"message": "FastAPI Function Mapper - Use /execute?q=<query>"}

@app.get("/execute")
def execute(q: str = Query(..., description="Natural language query to execute")):
    """
    Execute endpoint that maps natural language queries to function calls.
    """
    result = parse_query(q)
    return result
