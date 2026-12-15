def extract_title(markdown):
    lines = markdown.split("\n")
    for line in lines:
        if line.startswith("# "):
            heading = line[2:]
            return heading.strip()
    raise Exception("No heading")
