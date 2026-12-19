
MOCK_TICKETS = {
    "T-1001": {
        "status": "In Progress",
        "category": "Technical Support"
    },
    "T-1002": {
        "status": "Resolved",
        "category": "Account Support"
    }
}


def get_ticket_status(ticket_id):
    ticket = MOCK_TICKETS.get(ticket_id)

    if ticket is None:
        return {
            "success": False,
            "message": "Ticket not found"
        }

    return {
        "success": True,
        "ticket_id": ticket_id,
        "status": ticket["status"],
        "category": ticket["category"]
    }


def search_faq(query):
    faqs = {
        "password": "You can reset your password from account settings.",
        "login": "Check your username and password.",
        "account": "Contact support for account-related issues."
    }

    for keyword, answer in faqs.items():
        if keyword in query.lower():
            return {
                "success": True,
                "answer": answer
            }

    return {
        "success": False,
        "message": "No matching FAQ found"
    }


def create_support_ticket(category, description):
    return {
        "success": True,
        "ticket_id": "T-1003",
        "category": category,
        "description": description,
        "status": "Created"
    }
