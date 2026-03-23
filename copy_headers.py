import sys
import os

def process_file(source_path, target_path):
    with open(source_path, 'r', encoding='utf-8') as f:
        src = f.read()
    
    if not os.path.exists(target_path):
        print(f"File {target_path} not found.")
        return

    with open(target_path, 'r', encoding='utf-8') as f:
        tgt = f.read()

    # Extract header from src
    hero_marker = '<!-- Hero Section Start -->'
    if hero_marker not in src or hero_marker not in tgt:
        print(f'Error: hero_marker not found in {target_path}')
        return
    
    src_header = src.split(hero_marker)[0]
    tgt_hero_and_rest = hero_marker + tgt.split(hero_marker)[1]
    
    # Extract footer from src
    footer_start_marker = '<!-- Footer Section Start -->'
    footer_end_marker = '</footer>'
    
    if footer_start_marker not in src or footer_end_marker not in src:
        print('Error: footer markers not found in src')
        return
        
    src_foot_split = src.split(footer_start_marker)
    if len(src_foot_split) < 2:
        print('Error parsing footer in src')
        return
    src_footer_inner = src_foot_split[1].split(footer_end_marker)[0]
    src_footer = footer_start_marker + src_footer_inner + footer_end_marker
    
    # Extract footer from tgt
    # In index-2, the marker might be slightly different. Let's rely on finding `</footer>` 
    # and the preceding comment if possible, else just look for `<footer`
    tgt_footer_start_marker = '<!-- Footer Area Start -->'
    if tgt_footer_start_marker not in tgt_hero_and_rest:
        tgt_footer_start_marker = '<!-- Footer Section Start -->'
    
    if tgt_footer_start_marker not in tgt_hero_and_rest:
        print(f'Warning: footer comment not found in {target_path}, attempting to use <footer class="footer-section">')
        tgt_footer_start_marker = '<footer class="footer-section">'
    
    if tgt_footer_start_marker not in tgt_hero_and_rest or footer_end_marker not in tgt_hero_and_rest:
        print(f'Error: footer markers not found in tgt {target_path}')
        return
        
    tgt_before_footer = tgt_hero_and_rest.split(tgt_footer_start_marker)[0]
    tgt_after_footer = tgt_hero_and_rest.split(footer_end_marker)[1]
    
    new_tgt = src_header + tgt_before_footer + src_footer + tgt_after_footer
    
    with open(target_path, 'w', encoding='utf-8') as f:
        f.write(new_tgt)
    print(f'Successfully updated {target_path}')

base_dir = r'.'
src_file = os.path.join(base_dir, 'index.html')

for i in [2, 3, 4, 5]:
    process_file(src_file, os.path.join(base_dir, f'index-{i}.html'))
