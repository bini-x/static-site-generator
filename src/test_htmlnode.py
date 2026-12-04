import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode
from textnode import TextType, text_node_to_html_node, TextNode


class TestHTMLNode(unittest.TestCase):
    def test_props_to_html(self):
        node = HTMLNode("p", "Hi", None, {"class": "paragraph"})
        expected_value = ' class="paragraph"'
        self.assertEqual(node.props_to_html(), expected_value)

    def test_props_to_html_two_attributes(self):
        node = HTMLNode("p", "Hi", None, {"class": "paragraph", "id": "p1"})
        expected_value = ' class="paragraph" id="p1"'
        self.assertEqual(node.props_to_html(), expected_value)

    def test_props_to_html_no_props(self):
        node = HTMLNode(
            "p",
            "Hi",
            None,
        )
        expected_value = ""
        self.assertEqual(node.props_to_html(), expected_value)

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_with_props(self):
        node = LeafNode(
            "a",
            "Click me!",
            {"href": "example.com", "target": "_blank", "class": "link"},
        )
        expected_value = (
            '<a href="example.com" target="_blank" class="link">Click me!</a>'
        )

        self.assertEqual(node.to_html(), expected_value)

    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )

    def test_text(self):
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")
