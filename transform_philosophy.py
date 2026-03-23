import os
import re

def transform_history():
    file_path = r'c:\laragon\www\La Victoire V4.0\history.html'
    if not os.path.exists(file_path):
        print(f"Error: {file_path} not found.")
        return

    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update Title and Breadcrumb
    content = content.replace('<title>La Victoire - Ecole Privée</title>', '<title>Projet Pédagogique - La Victoire</title>')
    content = content.replace('<li>Our History</li>', '<li>Projet Pédagogique</li>')
    content = content.replace('<h1 class="char-animation">Our History</h1>', '<h1 class="char-animation">Projet Pédagogique</h1>')

    # 2. Update Header/Top info
    content = content.replace('Kindergarten is an early childhood educational environment', 'Un environnement éducatif d\'excellence pour l\'épanouissement de vos enfants')
    content = content.replace('Learn More', 'En savoir plus')

    # 3. Update "Work Process" Section (Vie de l'école)
    content = content.replace('<h2>Home-like environment</h2>', '<h2>Cadre Bienveillant</h2>')
    content = content.replace('<h2>Safety and security</h2>', '<h2>Sécurité & Sérénité</h2>')
    content = content.replace('<h2>Quality educators</h2>', '<h2>Équipe Qualifiée</h2>')
    content = content.replace('<h2>Play to learn</h2>', '<h2>Apprendre par le Jeu</h2>')
    
    # Generic description for these items
    content = content.replace('<h2>Cadre Bienveillant</h2>\n                                <p>Dolor sit amet, adipiscing elit. Nibh ullamcorper arcu elementum.</p>', 
                             '<h2>Cadre Bienveillant</h2>\n                                <p>Un espace chaleureux et stimulant, conçu pour un épanouissement naturel.</p>')
    content = content.replace('<h2>Sécurité & Sérénité</h2>\n                                <p>Dolor sit amet, adipiscing elit. Nibh ullamcorper arcu elementum.</p>', 
                             '<h2>Sécurité & Sérénité</h2>\n                                <p>Vidéosurveillance et suivi GPS pour une tranquillité d\'esprit totale.</p>')
    content = content.replace('<h2>Équipe Qualifiée</h2>\n                                <p>Dolor sit amet, adipiscing elit. Nibh ullamcorper arcu elementum.</p>', 
                             '<h2>Équipe Qualifiée</h2>\n                                <p>Des éducatrices passionnées et formées aux meilleures pédagogies.</p>')
    content = content.replace('<h2>Apprendre par le Jeu</h2>\n                                <p>Dolor sit amet, adipiscing elit. Nibh ullamcorper arcu elementum.</p>', 
                             '<h2>Apprendre par le Jeu</h2>\n                                <p>Le jeu est au cœur de nos apprentissages pour cultiver la curiosité.</p>')

    # 4. Update "Why Choose Us"
    content = content.replace('<span class="sub-title wow fadeInUp" data-wow-delay=".3s">Why Choose Us</span>', '<span class="sub-title wow fadeInUp" data-wow-delay=".3s">Pourquoi Nous Choisir</span>')
    content = content.replace('Where Every <span>Little Step </span> <br> Leads to Big Discoveries', 'Chaque <span>petit pas</span> <br> mène à de grandes découvertes')
    content = content.replace('<h3 class="mb-2">Early Learning</h3>', '<h3 class="mb-2">Apprentissage Précoce</h3>')
    content = content.replace('<h4 class="title">Creativity</h4>', '<h4 class="title">Créativité</h4>')
    content = content.replace('<h4 class="title">Experiences</h4>', '<h4 class="title">Expériences</h4>')
    content = content.replace('Start Your Learning', 'Inscrivez votre enfant')

    # 5. Transform Timeline into "Nos 4 Piliers"
    content = content.replace('<span class="sub-title wow fadeInUp">About Us</span>', '<span class="sub-title wow fadeInUp">Notre Approche</span>')
    content = content.replace('Safe, Fun & <span>Educational</span> – Just <br> What Your Child Needs', 'Une éducation <span>innovante</span> <br> centrée sur l\'enfant')
    
    # Text under title
    old_text = 'Lorem ipsum dolor sit amet, porro quisquam est, qui dolorem ipsum quia <br class="d-none d-xl-block"> dolor sit amet, consectetur, adipisci velit, sed quia non numquam eius <br class="d-none d-xl-block"> modi tempora incidunt.'
    new_text = 'Notre projet repose sur une vision moderne de l\'enseignement, alliant <br class="d-none d-xl-block"> tradition, valeurs et innovation technologique pour préparer au mieux <br class="d-none d-xl-block"> les citoyens de demain.'
    content = content.replace(old_text, new_text)

    # Box 1: 2016 -> Trilinguisme
    content = content.replace('<h2>2016</h2>\n                                <h3>Grainfarmers Formed</h3>', '<h2>Pilier 1</h2>\n                                <h3>Trilinguisme Naturel</h3>')
    content = content.replace('Ultrices sagittis orci a scelerisque purus semper eget duis at. Sollicitu nibh sit amet.', 'Immersion quotidienne en Français, Arabe et Anglais pour une ouverture au monde dès le plus jeune âge.', 1)

    # Box 2: 2018 -> Digital
    content = content.replace('<h2>2018</h2>\n                                <h3>Start of Agriculture</h3>', '<h2>Pilier 2</h2>\n                                <h3>Innovation & Digital</h3>')
    content = content.replace('Ultrices sagittis orci a scelerisque purus semper eget duis at. Sollicitu nibh sit amet.', 'Écrans LCD, Tableaux interactifs et initiation à l\'outil informatique dans chaque classe.', 1)

    # Box 3: 2022 -> Éveil
    content = content.replace('<h2>2022</h2>\n                                <h3>Open Our Firm</h3>', '<h2>Pilier 3</h2>\n                                <h3>Éveil Artistique</h3>')
    content = content.replace('Ultrices sagittis orci a scelerisque purus semper eget duis at. Sollicitu nibh sit amet.', 'Ateliers de dessin, arts plastiques et éveil musical pour stimuler la créativité.', 1)

    # Box 4: 2025 -> Accompagnement
    content = content.replace('<h2>2025</h2>\n                                <h3>Farm Remodelacion</h3>', '<h2>Pilier 4</h2>\n                                <h3>Accompagnement</h3>')
    content = content.replace('Ultrices sagittis orci a scelerisque purus semper eget duis at. Sollicitu nibh sit amet.', 'Un suivi individualisé et un encadrement rigoureux pour assurer la réussite de chaque élève.', 1)

    # 6. FAQ Section
    content = content.replace('<span class="sub-title wow fadeInUp">Our FAQ’s</span>', '<span class="sub-title wow fadeInUp">FAQ - La Victoire</span>')
    content = content.replace('Frequently <span>Asked</span> <br> Questions About La Victoire Kindargarten', 'Les Réponses à vos <span>Questions</span> <br> sur l\'école La Victoire')
    
    # FAQ Q1
    content = content.replace('1. What age group do you accept?', '1. Quels âges sont acceptés à l\'école ?')
    content = content.replace('Consectetur adipiscing elit. Nibh ullamcorper felis arcu elementum. Viverra lectus nullam sagittis nunc imperdiet.', 
                             'Nous accueillons les enfants de la Crèche (dès 3 mois) jusqu' + "'" + 'au CM6 pour le cycle Primaire.', 1)
    
    # FAQ Q2
    content = content.replace('2. What are your school hours?', '2. Quels sont les horaires de l\'école ?')
    content = content.replace('Consectetur adipiscing elit. Nibh ullamcorper felis arcu elementum. Viverra lectus nullam sagittis nunc imperdiet.', 
                             'L' + "'" + 'école accueille les élèves de 08h00 à 16h30. Une garderie est disponible le matin et le soir.', 1)
    
    # FAQ Q3
    content = content.replace('3. Do you provide meals and snacks?', '3. Proposez-vous une restauration ?')
    content = content.replace('Consectetur adipiscing elit. Nibh ullamcorper felis arcu elementum. Viverra lectus nullam sagittis nunc imperdiet.', 
                             'Oui, nous avons une cantine équilibrée et un "Mini-Shop" pour les goûters sains durant les pauses.', 1)
    
    # FAQ Q4
    content = content.replace('4. Is your staff certified and trained?', '4. Le personnel est-il qualifié ?')
    content = content.replace('Consectetur adipiscing elit. Nibh ullamcorper felis arcu elementum. Viverra lectus nullam sagittis nunc imperdiet.', 
                             'Toutes nos éducatrices sont diplômées et suivent régulièrement des formations aux nouvelles méthodes pédagogiques.', 1)

    # Update Footer Branding (La Victoire)
    content = content.replace('modinatheme', 'La Victoire')
    content = content.replace('KIDZA', 'LA VICTOIRE')

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print("Transformation of history.html to Philosophy page complete!")

if __name__ == "__main__":
    transform_history()
