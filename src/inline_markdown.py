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


def extract_markdown_links(text):
    url = re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return url


def extract_markdown_images(text):
    image = re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)
    return image


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    nl = []
    for on in old_nodes:
        if on.text_type is not TextType.TEXT:
            nl.append(on)
            continue
        links = extract_markdown_links(on.text)
        if len(links) == 0:
            nl.append(on)
            continue
        txt = on.text
        for anchor_text, url in links:
            sections = txt.split(f"[{anchor_text}]({url})", 1)
            link_node = TextNode(anchor_text, TextType.LINK, url)
            text_node = TextNode(sections[0], TextType.TEXT)
            if text_node.text != "":
                nl.append(text_node)
            nl.append(link_node)
            txt = sections[1]
        tail_node = TextNode(txt, TextType.TEXT)
        if tail_node.text != "":
            nl.append(tail_node)
    return nl


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    nl = []
    for on in old_nodes:
        if on.text_type is not TextType.TEXT:
            nl.append(on)
            continue
        links = extract_markdown_images(on.text)
        if len(links) == 0:
            nl.append(on)
            continue
        txt = on.text
        for anchor_text, url in links:
            sections = txt.split(f"![{anchor_text}]({url})", 1)
            link_node = TextNode(anchor_text, TextType.IMAGE, url)
            text_node = TextNode(sections[0], TextType.TEXT)
            if text_node.text != "":
                nl.append(text_node)
            nl.append(link_node)
            txt = sections[1]
        tail_node = TextNode(txt, TextType.TEXT)
        if tail_node.text != "":
            nl.append(tail_node)
    return nl


def text_to_textnodes(txt):
    text_node = TextNode(txt, TextType.TEXT)
    filtrated = split_nodes_link(
        split_nodes_image(split_nodes_delimiter([text_node], "**", TextType.BOLD))
    )

    italics = split_nodes_delimiter(filtrated, "_", TextType.ITALIC)
    code = split_nodes_delimiter(italics, "`", TextType.CODE)

    return code
