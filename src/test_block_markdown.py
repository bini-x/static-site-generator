import unittest

from block_markdown import markdown_to_blocks
from block import BlockType, block_to_block_type


class TestBlockMarkdown(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_heading_block(self):
        md = [
            """# This is a heading""",
            """### Another heading""",
            """#### Another heading""",
            """##### Another heading""",
            """###### Another heading""",
        ]
        expected = BlockType.HEADING
        for m in md:
            self.assertEqual(block_to_block_type(m), expected)

    def test_code_block(self):
        md = """```This
        is
        a CODE```"""
        expected = BlockType.CODE
        self.assertEqual(block_to_block_type(md), expected)

    def test_quote_block(self):
        md = """>This
>is
>a QUOTE"""
        expected = BlockType.QUOTE
        self.assertEqual(block_to_block_type(md), expected)

    def test_unordered_list_block(self):
        md = """- This
- is
- an Unordered list"""
        expected = BlockType.UNORDERED_LIST
        self.assertEqual(block_to_block_type(md), expected)

    def test_ordered_list_block(self):
        md = """1. This
2. is
3. an Ordered list"""
        expected = BlockType.ORDERED_LIST
        self.assertEqual(block_to_block_type(md), expected)

    def test_paragraph_block(self):
        md = """This is a Paragraph"""
        expected = BlockType.PARAGRAPH
        self.assertEqual(block_to_block_type(md), expected)
