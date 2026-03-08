import json

with open("data/accounts.json", "r") as f:
    accounts = json.load(f)


def find_account(query):

    q = query.lower()

    for account in accounts:
        if account["customer_name"].lower() in q:
            return account

    return None


def get_low_health_accounts():

    results = []

    for a in accounts:
        if a["health_score"] < 50:
            results.append(a)

    return results


def handle_account_query(query):

    q = query.lower()

    if "low health" in q:

        accounts_low = get_low_health_accounts()

        answer = "Accounts with low health scores:\n"

        for a in accounts_low:
            answer += f"{a['customer_name']} (health score: {a['health_score']})\n"

        return answer

    account = find_account(query)

    if not account:
        return "Account not found."

    return (
        f"{account['customer_name']} is on the {account['plan']} plan. "
        f"The renewal date is {account['renewal_date']}. "
        f"They currently have {account['open_ticket_count']} open tickets "
        f"and a health score of {account['health_score']}."
    )