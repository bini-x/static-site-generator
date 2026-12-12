def markdown_to_blocks(markdown: str) -> list[str]:
    r = []
    blocks = markdown.split("\n\n")
    for b in blocks:
        stripped_b = b.strip()
        if stripped_b == "":
            continue
        r.append(stripped_b)
    return r
