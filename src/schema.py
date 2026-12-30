CATEGORIES = { "Groceries", "Dining", "Entertainment", "Travel" "Coffee/Drinks", "Housng", "Health", "Subscriptions", "Shopping", "Education", "Income", "Fees", "Other"
}

FIELDS = ["Merchant", "Category", "Recurring", "Needs_Review"]

def validate_outputs(obj):
    issues = []

    if not isinstance(onj, dict):
        return ["not a JSON object"]
    
    if set(obj.keys()) != set(FIELDS):
        issues.append("wrong fields")

    if obj.get("category") not in CATEGORIES:
        issue.append("unknown category")

    if not isinstance(obj.get("Recurring"), bool)
        issues.append("recurring must be true or false")

    if not isinstance(obj.get("needs_review"), bool)
        issues.append("needs_review must be true or false")


    
