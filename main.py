from router import route_query
from kb import answer_kb
from ticket_lookup import handle_ticket_query
from account_lookup import handle_account_query


def process_query(query):

    route, confidence = route_query(query)

    decision = {
        "route": route,
        "confidence": confidence,
        "used_sources": [],
        "used_tools": [],
        "needs_clarification": False,
        "final_answer": ""
    }

    if route == "KNOWLEDGE_BASE":

        answer, sources = answer_kb(query)

        decision["used_sources"] = sources
        decision["final_answer"] = answer

    elif route == "TICKET_LOOKUP":

        answer = handle_ticket_query(query)

        decision["used_sources"] = ["tickets.json"]
        decision["used_tools"] = ["ticket_lookup"]
        decision["final_answer"] = answer

    elif route == "ACCOUNT_LOOKUP":

        answer = handle_account_query(query)

        decision["used_sources"] = ["accounts.json"]
        decision["used_tools"] = ["account_lookup"]
        decision["final_answer"] = answer

    elif route == "AMBIGUOUS":

        decision["needs_clarification"] = True
        decision["final_answer"] = "Could you clarify which ticket or account you mean?"

    elif route == "UNSUPPORTED":

        decision["final_answer"] = "The requested information is not available in the system."

    return decision


if __name__ == "__main__":

    query = input("Ask a question: ")

    result = process_query(query)

    print("\nAnswer:")
    print(result["final_answer"])

    print("\nDecision Object:")
    print(result)