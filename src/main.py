import sys
from copystatic import copystatic
from generatepage import generate_pages_recursive


def main():
    basepath = "/"
    if len(sys.argv) > 1:
        basepath = sys.argv[1]
    copystatic("static/", "docs/")
    generate_pages_recursive("content/", "template.html", "docs/", basepath)


main()
