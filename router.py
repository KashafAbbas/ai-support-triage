# router.py

def route_query(query):

    q = query.lower()

    # Ticket related queries
    if "ticket" in q or "t-" in q or "urgent" in q or "unassigned" in q:
        return "TICKET_LOOKUP", 0.9

    # Knowledge base queries
    elif (
        "refund" in q
        or "rate limit" in q
        or "integration" in q
        or "security" in q
        or "api" in q
        or "upgrade" in q
    ):
        return "KNOWLEDGE_BASE", 0.8

    # Account queries
    elif (
        "plan" in q
        or "renew" in q
        or "health" in q
        or "customer" in q
        or "account" in q
    ):
        return "ACCOUNT_LOOKUP", 0.85

    # Ambiguous queries
    elif len(q.split()) <= 3:
        return "AMBIGUOUS", 0.6

    else:
        return "UNSUPPORTED", 0.5