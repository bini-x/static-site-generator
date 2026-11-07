import unittest
from textnode import TextNode, TextType


class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

    def test_noeq(self):
        node = TextNode("This is the first text node", TextType.ITALIC)
        node2 = TextNode("This is the second text node", TextType.ITALIC)
        self.assertNotEqual(node, node2)

    def test_url_empty(self):
        node = TextNode("Node", TextType.CODE)
        self.assertIsNone(node.url)


if __name__ == "__main__":
    unittest.main()
