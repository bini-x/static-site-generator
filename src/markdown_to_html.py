from block_markdown import markdown_to_blocks
from block import block_to_block_type, BlockType
from htmlnode import HTMLNode, ParentNode
from inline_markdown import text_to_textnodes
from textnode import TextNode, TextType, text_node_to_html_node


def text_to_children(text):
    result = []
    l = text_to_textnodes(text)
    for t in l:
        result.append(text_node_to_html_node(t))
    return result


def markdown_to_html_node(md):
    blocks = markdown_to_blocks(md)
    nodes = []
    for block in blocks:
        block_type = block_to_block_type(block)
        if block_type == BlockType.PARAGRAPH:
            content = block.replace("\n", " ")
            node = ParentNode("p", text_to_children(content))
            nodes.append(node)
        elif block_type == BlockType.HEADING:
            counter = 0
            for char in block:
                if char == "#":
                    counter += 1
                else:
                    break
            node = ParentNode(f"h{counter}", text_to_children(block[counter + 1 :]))
            nodes.append(node)
        elif block_type == BlockType.CODE:
            stripped_block = block[4:-3]
            node = ParentNode(
                "pre",
                [
                    ParentNode(
                        "code",
                        [
                            text_node_to_html_node(
                                TextNode(stripped_block, TextType.TEXT)
                            )
                        ],
                    )
                ],
            )
            nodes.append(node)
        elif block_type == BlockType.QUOTE:
            l = []
            lines = block.split("\n")
            for line in lines:
                stripped_l = line.lstrip(">").strip()
                l.append(stripped_l)
            content = " ".join(l)
            node = ParentNode("blockquote", text_to_children(content))
            nodes.append(node)
        elif block_type == BlockType.UNORDERED_LIST:
            nodes_list = []
            l = []
            lines = block.split("\n")
            for line in lines:
                stripped_l = line[2:]
                l.append(stripped_l)
            for i in l:
                pnode = ParentNode("li", text_to_children(i))
                nodes_list.append(pnode)
            node = ParentNode("ul", nodes_list)
            nodes.append(node)
        elif block_type == BlockType.ORDERED_LIST:
            nodes_list = []
            l = []
            lines = block.split("\n")
            for line in lines:
                stripped_l = line.split(". ", 1)
                l.append(stripped_l)
            for i in l:
                pnode = ParentNode("li", text_to_children(i[1]))
                nodes_list.append(pnode)
            node = ParentNode("ol", nodes_list)
            nodes.append(node)
    return ParentNode("div", nodes)
