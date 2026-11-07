from textnode import TextNode, TextType


def main():
    obj = TextNode("text", TextType.LINK, "www.ex.com")
    print(obj)


main()
