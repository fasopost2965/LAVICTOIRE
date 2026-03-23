import os
import re

# Paths to the index files
files = [
    r"c:\laragon\www\La Victoire V4.0\index.html",
    r"c:\laragon\www\La Victoire V4.0\index-2.html",
    r"c:\laragon\www\La Victoire V4.0\index-3.html",
    r"c:\laragon\www\La Victoire V4.0\index-4.html",
    r"c:\laragon\www\La Victoire V4.0\index-5.html"
]

# Stylized Logo for Header (Dark text)
logo_header = '<div class="logo-text" style="font-weight: 700; font-size: 24px; color: #6754E9; line-height: 1.1;">La Victoire<br><span style="font-size: 12px; font-weight: 400; color: #8DBA12; text-transform: uppercase; letter-spacing: 1px;">École Privée</span></div>'

# Stylized Logo for Footer (White text)
logo_footer = '<div class="logo-text" style="font-weight: 700; font-size: 24px; color: #FFFFFF; line-height: 1.1;">La Victoire<br><span style="font-size: 11px; font-weight: 400; color: #8DBA12; text-transform: uppercase;">École Privée</span></div>'

replacements = [
    # Logos
    (r'<img src="assets/img/logo/black-logo.svg" alt="logo-img">', logo_header),
    (r'<img src="assets/img/logo/black-logo.svg" alt="img">', logo_header),
    (r'<img src="assets/img/footer/Logo.svg" alt="logo-image">', logo_footer),
    (r'<img src="assets/img/footer/Logo2.svg" alt="img">', logo_footer),
    (r'<img src="assets/img/footer/Logo3.svg" alt="img">', logo_footer),
    
    # Text Localizations
    (r'>Categories<', '>Cycles<'),
    (r'placeholder="Search Here...">', 'placeholder="Rechercher...">'),
    (r'placeholder="Search...">', 'placeholder="Rechercher...">'),
    (r'<h4>Shopping cart</h4>', '<h4>Panier</h4>'),
    (r'>Subtotal:</h4>', '>Sous-total:</h4>'),
    (r'> view cart</a>', '> Voir le panier</a>'),
    (r'> checkout</a>', '> Commander</a>'),
    (r'>Loading</p>', '>Chargement</p>'),
    (r'data-text-preloader="K"', 'data-text-preloader="L"'),
    (r'data-text-preloader="I"', 'data-text-preloader="A"'),
    (r'data-text-preloader="D"', 'data-text-preloader="V"'),
    (r'data-text-preloader="Z"', 'data-text-preloader="I"'),
    (r'data-text-preloader="A"', 'data-text-preloader="C"'),
    (r'>K</span>', '>L</span>'),
    (r'>I</span>', '>A</span>'),
    (r'>D</span>', '>V</span>'),
    (r'>Z</span>', '>I</span>'),
    (r'>A</span>', '>C</span>'),
]

for file_path in files:
    if not os.path.exists(file_path):
        print(f"Skipping {file_path} (not found)")
        continue
        
    print(f"Processing {file_path}...")
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
        
    for pattern, replacement in replacements:
        content = re.sub(pattern, replacement, content)
        
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

print("Global branding applied!")
