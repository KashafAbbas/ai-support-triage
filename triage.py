import json


with open("data/tickets.json") as f:
    tickets = json.load(f)


def score_ticket(ticket):
    """
    Assigns a priority score to each ticket.
    """

    score = 0

    if ticket["priority"] == "urgent":
        score += 5

    elif ticket["priority"] == "high":
        score += 3

    if ticket["status"] == "open":
        score += 2

    return score


def rank_tickets():

    scored = []

    for t in tickets:

        s = score_ticket(t)

        scored.append((s, t))

    scored.sort(reverse=True)

    return scored[:5]