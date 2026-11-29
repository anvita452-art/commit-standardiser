def standardise(text):
    text = text.strip().lower()
    if "fix" in text or "bug" in text:
        t = "fix"
    elif "add" in text or "new" in text:
        t = "feat"
    elif "readme" in text or "doc" in text:
        t = "docs"
    else:
        t = "chore"
    return t + ": " + text

print(standardise(input("Describe your change: ")))