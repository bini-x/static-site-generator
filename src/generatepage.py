import os
from markdown_to_html import markdown_to_html_node


def extract_title(markdown):
    lines = markdown.split("\n")
    for line in lines:
        if line.startswith("# "):
            heading = line[2:]
            return heading.strip()
    raise Exception("No heading")


def generate_page(from_path, template_path, dest_path):
    print(f"Generating page from {from_path} to {dest_path} using {template_path}")
    with open(from_path, "r") as f:
        content = f.read()
    with open(template_path, "r") as f:
        template_content = f.read()
    content_to_html = markdown_to_html_node(content).to_html()
    title = extract_title(content)
    final_content = template_content.replace("{{ Title }}", title)
    final_content = final_content.replace("{{ Content }}", content_to_html)
    dest_dir = os.path.dirname(dest_path)
    if dest_dir:
        os.makedirs(dest_dir, exist_ok=True)
    with open(dest_path, "w") as f:
        f.write(final_content)
