import json
import re

with open("data/tickets.json", "r") as f:
    tickets = json.load(f)


def extract_ticket_id(query):
    """
    Extract ticket ID like T-2003 from query
    """
    match = re.search(r"T-\d+", query.upper())

    if match:
        return match.group()

    return None


def find_ticket(ticket_id):

    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            return ticket

    return None


def get_urgent_open_tickets():

    results = []

    for t in tickets:
        if t["priority"] == "urgent" and t["status"] == "open":
            results.append(t)

    return results


def get_unassigned_tickets():

    results = []

    for t in tickets:
        if t["assigned_to"] is None and t["status"] == "open":
            results.append(t)

    return results


def handle_ticket_query(query):

    q = query.lower()

    # urgent tickets
    if "urgent" in q:
        urgent = get_urgent_open_tickets()

        if not urgent:
            return "No urgent open tickets."

        answer = "Urgent open tickets:\n"

        for t in urgent:
            answer += f"{t['ticket_id']} ({t['customer_name']})\n"

        return answer

    # unassigned tickets
    if "unassigned" in q:
        unassigned = get_unassigned_tickets()

        if not unassigned:
            return "No unassigned tickets."

        answer = "Unassigned tickets:\n"

        for t in unassigned:
            answer += f"{t['ticket_id']} ({t['customer_name']})\n"

        return answer

    # specific ticket lookup
    ticket_id = extract_ticket_id(query)

    if not ticket_id:
        return "Please specify a ticket ID like T-2003."

    ticket = find_ticket(ticket_id)

    if not ticket:
        return "Ticket not found."

    agent = ticket["assigned_to"] if ticket["assigned_to"] else "Unassigned"

    return (
        f"Ticket {ticket_id} is {ticket['status']} "
        f"with priority {ticket['priority']} "
        f"and assigned to {agent}."
    )