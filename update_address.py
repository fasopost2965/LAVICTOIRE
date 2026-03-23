import os
import glob

base_dir = r'c:\laragon\www\La Victoire V4.0'

# Real address from la-victoire (5).html source
old_addresses = [
    "Campus La Victoire,\nTétouan, Maroc",
    "Campus La Victoire,<br>Tétouan, Maroc",
    "Campus La Victoire,<br>\n                                                     Tétouan, Maroc",
    "Campus La Victoire,<br>\r\nTétouan, Maroc",
    "Campus La Victoire,<br>\r\n                                                     Tétouan, Maroc",
    "Campus La Victoire,\n                                                     Tétouan, Maroc",
]
real_address_text = "Rue Yassima, en face de la\nPharmacie Bakkali,\nTétouan 93000, Maroc"
real_address_html = "Rue Yassima, en face de la<br>Pharmacie Bakkali,<br>Tétouan 93000, Maroc"
real_address_plain = "Rue Yassima, Pharmacie Bakkali, Tétouan 93000, Maroc"

# Old map URL (the generic Tetouan one we put)
old_map_url = 'https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3334.3!2d-5.37!3d35.57!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0xd0b4294e9085e3f%3A0x5c7a9b2c2a2e2700!2sT%C3%A9touan%2C%20Morocco!5e0!3m2!1sfr!2sma!4v1711066800000!5m2!1sfr!2sma'
# New map URL pointing to the correct street (from the source file)
new_map_url = 'https://maps.google.com/maps?q=Rue%20Yassima%20Pharmacie%20Bakkali%20Tetouan%2093000%20Maroc&t=&z=15&ie=UTF8&iwloc=&output=embed'

html_files = glob.glob(os.path.join(base_dir, '*.html'))

total_files = 0
for filepath in html_files:
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    original = content
    
    # Replace addresses (various formats)
    content = content.replace("Campus La Victoire,\nTétouan, Maroc", real_address_html)
    content = content.replace("Campus La Victoire,<br>Tétouan, Maroc", real_address_html)
    content = content.replace("Campus La Victoire,<br>\nTétouan, Maroc", real_address_html)
    content = content.replace("Campus La Victoire,<br>\r\nTétouan, Maroc", real_address_html)
    content = content.replace("Campus La Victoire,\r\nTétouan, Maroc", real_address_html)
    content = content.replace(">Campus La Victoire,\r\n                                                     Tétouan, Maroc<", 
                              f">{real_address_html}<")
    content = content.replace(">Campus La Victoire,\n                                                     Tétouan, Maroc<", 
                              f">{real_address_html}<")
    # For plain text addresses (header top-bar, offcanvas)
    content = content.replace(">Tétouan, Maroc<", ">Tétouan 93000, Maroc<")
    # location text for the offcanvas sidebar contact (the <h4> location box)
    content = content.replace("<h4>\n                                         Tétouan, Maroc\n                                     </h4>",
                              "<h4>Rue Yassima,<br>Pharmacie Bakkali,<br>Tétouan 93000, Maroc</h4>")
    content = content.replace("<h4>\n                                     Tétouan, Maroc\n                                 </h4>",
                              "<h4>Rue Yassima,<br>Pharmacie Bakkali,<br>Tétouan 93000, Maroc</h4>")
    
    # Replace the old map embed URL
    content = content.replace(old_map_url, new_map_url)
    
    if content != original:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated: {os.path.basename(filepath)}")
        total_files += 1

print(f"\nDone! Updated {total_files} files.")
