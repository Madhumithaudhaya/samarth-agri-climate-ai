
def parse_question(q):
    q=q.lower()
    if "compare" in q and "rainfall" in q:
        return "compare_rain"
    if "top" in q and "crop" in q:
        return "top_crops"
    return None
