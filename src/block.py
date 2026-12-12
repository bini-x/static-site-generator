from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def block_to_block_type(markdown: str) -> BlockType:
    if markdown.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING
    lines = markdown.split("\n")
    if len(lines) > 1 and lines[0].startswith("```") and lines[-1].endswith("```"):
        return BlockType.CODE
    if all(l.startswith(">") for l in lines):
        return BlockType.QUOTE
    if all(l.startswith("- ") for l in lines):
        return BlockType.UNORDERED_LIST
    counter = 1
    for _, l in enumerate(lines):
        if not l.startswith(f"{counter}. "):
            return BlockType.PARAGRAPH
        counter += 1
    return BlockType.ORDERED_LIST
