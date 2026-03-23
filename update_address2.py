import os
import glob

base_dir = r'c:\laragon\www\La Victoire V4.0'
html_files = glob.glob(os.path.join(base_dir, '*.html'))

total_files = 0
for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original = content
    
    # Replace in offcanvas location (the <h4> with just city text)
    content = content.replace(
        "                                        Tétouan, Maroc",
        "                                        Rue Yassima,\n                                        Pharmacie Bakkali,\n                                        Tétouan 93000, Maroc"
    )
    # Replace in header top-bar (the <li> location text)
    content = content.replace(
        "                            Tétouan, Maroc",
        "                            Rue Yassima, Pharmacie Bakkali, Tétouan 93000"
    )
    # Replace in footer contact blocks
    content = content.replace(
        'href="#">Campus La Victoire,<br> Tétouan, Maroc</a>',
        'href="#">Rue Yassima, en face de la<br>Pharmacie Bakkali,<br>Tétouan 93000, Maroc</a>'
    )
    content = content.replace(
        '<h3>Campus La Victoire <br> Tétouan, Maroc</h3>',
        '<h3>Rue Yassima, en face de la<br>Pharmacie Bakkali,<br>Tétouan 93000, Maroc</h3>'
    )
    # In contact.html footer
    content = content.replace(
        "                                                    Tétouan, Maroc</p>",
        "                                                    Tétouan 93000, Maroc</p>"
    )
    
    if content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated: {os.path.basename(filepath)}")
        total_files += 1

print(f"\nDone! Updated {total_files} files.")
