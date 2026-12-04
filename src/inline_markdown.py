import re
from textnode import TextNode, TextType


def split_nodes_delimiter(
    old_nodes: list[TextNode], delimiter: str, text_type: TextType
) -> list[TextNode]:
    nl = []
    for on in old_nodes:
        if on.text_type is not TextType.TEXT:
            nl.append(on)
            continue
        pieces = on.text.split(delimiter)
        if len(pieces) % 2 == 0:
            raise Exception("Invalid Markdown syntax")
        for i, p in enumerate(pieces):
            if p == "":
                continue
            if i % 2 == 0:
                tp = TextNode(p, TextType.TEXT)
            else:
                tp = TextNode(p, text_type)
            nl.append(tp)

    return nl


def extract_markdown_images(text):
    image = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return image


def extract_markdown_links(text):
    url = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return url
