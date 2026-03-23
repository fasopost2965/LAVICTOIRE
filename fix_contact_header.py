import os

base_dir = r'c:\laragon\www\La Victoire V4.0'

with open(os.path.join(base_dir, 'index.html'), 'r', encoding='utf-8') as f:
    src = f.read()

with open(os.path.join(base_dir, 'contact.html'), 'r', encoding='utf-8') as f:
    tgt = f.read()

# Extract everything up to (and including) the hero/breadcrumb marker 
# For contact.html: content starts after the sidebar section  
# We'll replace from start to '<!-- Breadcrumb Section start -->'
breadcrumb_marker = '<!-- Breadcrumb Section start -->'
hero_marker = '<!-- Hero Section Start -->'

# In index.html the header ends just before '<!-- Hero Section Start -->'
src_header = src.split(hero_marker)[0]

# In contact.html, replace from start to <!-- Breadcrumb Section start -->
if breadcrumb_marker in tgt:
    tgt_rest = breadcrumb_marker + tgt.split(breadcrumb_marker)[1]
    new_tgt = src_header + tgt_rest
    with open(os.path.join(base_dir, 'contact.html'), 'w', encoding='utf-8') as f:
        f.write(new_tgt)
    print('contact.html header replaced successfully')
else:
    print('Breadcrumb marker not found in contact.html')
