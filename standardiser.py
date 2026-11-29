FILLER = ["the", "a", "an", "i", "we", "was", "were", "is", "to", "in", "of", "and", "that", "this", "also", "so", "my", "where"]
ACTIONS = ["fix", "fixed", "add", "added", "create", "created", "update", "updated", "wrote"]

def get_type(text):
    if "fix" in text or "bug" in text or "error" in text:
        return "fix"
    if "add" in text or "new" in text or "create" in text:
        return "feat"
    if "readme" in text or "doc" in text:
        return "docs"
    if "test" in text:
        return "test"
    return "chore"

def summarise(text):
    words = text.replace(".", " ").replace(",", " ").split()
    keep = []
    for w in words:
        if w not in FILLER and w not in ACTIONS:
            keep.append(w)
    return " ".join(keep[:6])

def standardise(text):
    text = text.strip().lower()
    return get_type(text) + ": " + summarise(text)

print(standardise(input("Describe your change: ")))