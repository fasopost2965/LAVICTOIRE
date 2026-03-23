import os
import re

# New Preloader HTML
new_preloader_txt = """            <div class="txt-loading">
                <span data-text-preloader="L" class="letters-loading">
                    L
                </span>
                <span data-text-preloader="A" class="letters-loading">
                    A
                </span>
                <span data-text-preloader=" " class="letters-loading">
                    &nbsp;
                </span>
                <span data-text-preloader="V" class="letters-loading">
                    V
                </span>
                <span data-text-preloader="I" class="letters-loading">
                    I
                </span>
                <span data-text-preloader="C" class="letters-loading">
                    C
                </span>
                <span data-text-preloader="T" class="letters-loading">
                    T
                </span>
                <span data-text-preloader="O" class="letters-loading">
                    O
                </span>
                <span data-text-preloader="I" class="letters-loading">
                    I
                </span>
                <span data-text-preloader="R" class="letters-loading">
                    R
                </span>
                <span data-text-preloader="E" class="letters-loading">
                    E
                </span>
            </div>"""

directory = r"c:\laragon\www\La Victoire V4.0"

for filename in os.listdir(directory):
    if filename.endswith(".html"):
        file_path = os.path.join(directory, filename)
        
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        pattern = re.compile(r'<div class="txt-loading">.*?</div>', re.DOTALL)
        
        if pattern.search(content):
            print(f"Updating preloader to 'LA VICTOIRE' in {filename}...")
            new_content = pattern.sub(new_preloader_txt, content)
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(new_content)
        else:
            # print(f"Preloader text container not found in {filename}")
            pass

print("Preloader fix 'LA VICTOIRE' complete!")
