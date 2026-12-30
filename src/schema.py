CATEGORIES = {
    "groceries", "dining", "coffee", "transit", "housing", "utilities",
    "subscriptions", "shopping", "health", "entertainment", "travel",
    "education", "income", "transfer", "fees", "other",
}

FIELDS = ["merchant", "category", "recurring", "needs_review"]

def validate_output(obj):
    issues = []

    if not isinstance(obj, dict):
        return ["not a JSON object"]
    
    if set(obj.keys()) != set(FIELDS):
        issues.append("wrong fields")

    if obj.get("category") not in CATEGORIES:
        issues.append("unknown category")

    if not isinstance(obj.get("recurring"), bool):
        issues.append("recurring must be true or false")

    if not isinstance(obj.get("needs_review"), bool):
        issues.append("needs_review must be true or false")

    merchant = obj.get("merchant")
    if merchant is not None and not isinstance(merchant, str):
        issues.append("merchant must be text or null")

    return issues
    
    
