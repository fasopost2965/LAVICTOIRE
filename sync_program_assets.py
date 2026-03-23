import os
import re

def sync_program_assets():
    contact_path = r'c:\laragon\www\La Victoire V4.0\contact.html'
    index_path = r'c:\laragon\www\La Victoire V4.0\index.html'
    program_path = r'c:\laragon\www\La Victoire V4.0\program.html'

    # Read Contact Header
    with open(contact_path, 'r', encoding='utf-8') as f:
        contact_content = f.read()
    
    header_match = re.search(r'<!-- Header Section Start -->.*?<!-- Search Start -->', contact_content, re.DOTALL)
    if not header_match:
        print("Could not find header in contact.html")
        return
    correct_header = header_match.group(0)

    # Read Index Footer
    with open(index_path, 'r', encoding='utf-8') as f:
        index_content = f.read()
    
    footer_match = re.search(r'<!-- Footer Section Start -->.*?</footer>', index_content, re.DOTALL)
    if not footer_match:
        print("Could not find footer in index.html")
        return
    correct_footer = footer_match.group(0)

    # Read Program Page
    with open(program_path, 'r', encoding='utf-8') as f:
        program_content = f.read()

    # Replace Header
    program_content = re.sub(r'<!-- Header Section Start -->.*?<!-- Search Start -->', correct_header, program_content, flags=re.DOTALL)
    
    # Replace Footer
    program_content = re.sub(r'<!-- footer Section start -->.*?</footer>', correct_footer, program_content, flags=re.DOTALL | re.IGNORECASE)
    program_content = re.sub(r'<!-- Footer Section Start -->.*?</footer>', correct_footer, program_content, flags=re.DOTALL | re.IGNORECASE)

    # Fix Breadcrumb and specific content if needed
    # Ensure navigation active class is on 'Programmes'
    program_content = program_content.replace('<li><a href="program.html">Nos Cycles</a></li>', '<li class="active"><a href="program.html">Nos Cycles</a></li>')
    # Since we copied header from contact, we might need to adjust the active link
    program_content = program_content.replace('<li><a href="contact.html">Contact</a></li>', '<li><a href="contact.html">Contact</a></li>') # just placeholder for check

    # Final touch: ensure the page title is correct
    program_content = re.sub(r'<title>.*?</title>', '<title>Nos Programmes - La Victoire</title>', program_content)

    with open(program_path, 'w', encoding='utf-8') as f:
        f.write(program_content)

    print(f"Successfully synced header and footer to {program_path}")

if __name__ == "__main__":
    sync_program_assets()
