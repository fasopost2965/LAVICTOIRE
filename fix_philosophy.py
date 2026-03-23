import os

def fix_philosophy_pillars():
    file_path = r'c:\laragon\www\La Victoire V4.0\history.html'
    if not os.path.exists(file_path):
        print(f"Error: {file_path} not found.")
        return

    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # The pillars now all have the same "Trilinguisme" text. 
    # We need to skip the first and replace the 2nd, 3rd, 4th.
    duplicated_text = 'Immersion quotidienne en Français, Arabe et Anglais pour une ouverture au monde dès le plus jeune âge.'
    
    # We replace them one by one, but since the first one is actually correct, 
    # we need to be careful. The first occurrence is in Pilier 1. 
    # We want to keep it.
    
    # Let's replace only the 2nd, 3rd and 4th occurrences.
    # An easy way is to replace the first with a placeholder, then do the rest, then restore.
    placeholder = "KEEP_THIS_PILIER_1"
    content = content.replace(duplicated_text, placeholder, 1)
    
    # Now the first "Immersion..." is the one in Pilier 2
    content = content.replace(duplicated_text, 'Écrans LCD, Tableaux interactifs et initiation à l\'outil informatique dans chaque classe.', 1) # Pilier 2
    content = content.replace(duplicated_text, 'Ateliers de dessin, arts plastiques et éveil musical pour stimuler la créativité.', 1) # Pilier 3
    content = content.replace(duplicated_text, 'Un suivi individualisé et un encadrement rigoureux pour assurer la réussite de chaque élève.', 1) # Pilier 4
    
    # Restore Pilier 1
    content = content.replace(placeholder, duplicated_text)

    # 1. Update Title and Breadcrumb (just to be safe and ensure everything is correct)
    content = content.replace('<title>La Victoire - Ecole Privée</title>', '<title>Projet Pédagogique - La Victoire</title>')
    content = content.replace('<li>Our History</li>', '<li>Projet Pédagogique</li>')
    content = content.replace('<h1 class="char-animation">Our History</h1>', '<h1 class="char-animation">Projet Pédagogique</h1>')

    # FAQ Section check (just in case they weren't replaced)
    if '1. What age group do you accept?' in content:
        content = content.replace('1. What age group do you accept?', '1. Quels âges sont acceptés à l\'école ?')
        content = content.replace('Consectetur adipiscing elit. Nibh ullamcorper felis arcu elementum. Viverra lectus nullam sagittis nunc imperdiet.', 
                                'Nous accueillons les enfants de la Crèche (dès 3 mois) jusqu' + "'" + 'au CM6 pour le cycle Primaire.', 1)
        content = content.replace('2. What are your school hours?', '2. Quels sont les horaires de l\'école ?')
        content = content.replace('Consectetur adipiscing elit. Nibh ullamcorper felis arcu elementum. Viverra lectus nullam sagittis nunc imperdiet.', 
                                'L' + "'" + 'école accueille les élèves de 08h00 à 16h30. Une garderie est disponible le matin et le soir.', 1)
        content = content.replace('3. Do you provide meals and snacks?', '3. Proposez-vous une restauration ?')
        content = content.replace('Consectetur adipiscing elit. Nibh ullamcorper felis arcu elementum. Viverra lectus nullam sagittis nunc imperdiet.', 
                                'Oui, nous avons une cantine équilibrée et un "Mini-Shop" pour les goûters sains durant les pauses.', 1)
        content = content.replace('4. Is your staff certified and trained?', '4. Le personnel est-il qualifié ?')
        content = content.replace('Consectetur adipiscing elit. Nibh ullamcorper felis arcu elementum. Viverra lectus nullam sagittis nunc imperdiet.', 
                                'Toutes nos éducatrices sont diplômées et suivent régulièrement des formations aux nouvelles méthodes pédagogiques.', 1)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print("Fixed Philosophy pillars in history.html!")

if __name__ == "__main__":
    fix_philosophy_pillars()
