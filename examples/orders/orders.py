def serialize(status):
    return {"status": status if status in ("paid", "pending") else "unknown"}
