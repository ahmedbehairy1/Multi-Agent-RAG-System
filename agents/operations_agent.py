from tools.operations import (
    check_table_availability,
    book_table,
    get_today_special,
    check_loyalty_points
)


def operations_agent(query, last_user_msg=""):
    query = query.lower()

    data = {
        "name": "Customer",
        "date": "tomorrow",
        "time": "8 PM",
        "branch": "Downtown",
        "user_id": "001"
    }

    #booking
    if "book" in query or "reserve" in query or "table" in query:
        return book_table(
            data["name"],
            data["date"],
            data["time"],
            data["branch"]
        )

    #booking follow-up
    if "people" in query or query.startswith("for"):
        if "book" in last_user_msg or "table" in last_user_msg:
            return book_table(
                data["name"],
                data["date"],
                data["time"],
                data["branch"]
            )

    #check availability
    if "available" in query:
        return check_table_availability(
            data["date"],
            data["time"],
            data["branch"]
        )

    #special
    if "special" in query:
        return get_today_special(data["branch"])

    #loyalty
    if "loyalty" in query or "points" in query:
        return check_loyalty_points(data["user_id"])

    return "Operation not recognized."