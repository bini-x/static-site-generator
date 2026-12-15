import unittest

from generatepage import extract_title


class TestGeneratePage(unittest.TestCase):
    def test_extract_title(self):
        md = """
# Heading
Example
One
        """
        expected = "Heading"
        extracted_title = extract_title(md)
        self.assertEqual(extracted_title, expected)

    def test_extract_title_not_first_line(self):
        md = """
Example
# Heading  
One
        """
        expected = "Heading"
        extracted_title = extract_title(md)
        self.assertEqual(extracted_title, expected)

    def test_extract_title_no_heading(self):
        md = """
Example
Heading
One
        """
        self.assertRaises(Exception, extract_title, md)

    def test_extract_title_fake_heading(self):
        md = """
Example
## Heading
One
        """
        self.assertRaises(Exception, extract_title, md)

    def test_extract_title_heading_after_fake_heading(self):
        md = """
Example
## Fake Heading
# Heading
One
        """
        expected = "Heading"
        extracted_title = extract_title(md)
        self.assertEqual(extracted_title, expected)

    def test_extract_title_two_headings(self):
        md = """
Example
# First Heading
# Second Heading
One
        """
        expected = "First Heading"
        extracted_title = extract_title(md)
        self.assertEqual(extracted_title, expected)
