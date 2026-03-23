import os
import re

def update_program_page():
    path = r'c:\laragon\www\La Victoire V4.0\program.html'
    if not os.path.exists(path):
        print(f"File not found: {path}")
        return

    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update Header Classes
    content = content.replace('<header class="header-section">', '<header class="header-section header-section-4">')
    content = content.replace('<div id="header-sticky" class="header-1">', '<div id="header-sticky" class="header-1 header-4">')

    # 2. Update Top Bar
    content = re.sub(r'<div class="header-top-wrapper">.*?<p>.*?</p>', 
                     '<div class="header-top-wrapper"><p>L\'excellence éducative dès les premiers pas à Tétouan. <a href="contact.html">Nous Contacter</a></p>', 
                     content, flags=re.DOTALL)
    
    # 3. Update Address in Top Bar
    content = content.replace('Graaf Floriss 22A CH NY', 'Rue Yassima, Tétouan 93000, Maroc')

    # 4. Update Navigation
    nav_html = """<ul>
    <li><a href="index.html">Accueil</a></li>
    <li><a href="about.html">L'École</a></li>
    <li class="active"><a href="program.html">Programmes</a></li>
    <li><a href="index-4.html">Vie Scolaire</a></li>
    <li><a href="contact.html">Contact</a></li>
</ul>"""
    
    # Simple replacement of the main nav structure
    content = re.sub(r'<nav id="mobile-menu">.*?</nav>', f'<nav id="mobile-menu">{nav_html}</nav>', content, flags=re.DOTALL)

    # 5. Update Breadcrumb
    content = content.replace('<li> Our Programs</li>', '<li> Nos Programmes</li>')
    content = content.replace('<h1 class="char-animation">Our Programs</h1>', '<h1 class="char-animation">Nos Programmes</h1>')
    content = content.replace('<a href="index-2.html">Home</a>', '<a href="index.html">Accueil</a>')

    # 6. Update Program Grid Items
    
    # Item 1: Crèche
    item1 = """<div class="col-xl-4 col-lg-6 col-md-6 wow fadeInRight" data-wow-delay=".5s">
    <div class="classes-box-item mt-0 box-shadow">
        <div class="classes-image">
            <img src="assets/img/classes/classes1.jpg" alt="Crèche">
            <div class="date-box">
                <span> <i class="fa-solid fa-baby"></i> 0 - 3 ans</span>
            </div>
        </div>
        <div class="classes-content">
            <div class="location">
                <span><i class="fa-solid fa-heart"></i> Éveil & Bien-être</span>
            </div>
            <h2><a href="program-details.html">Cycle Crèche</a></h2>
            <p>Un environnement sécurisant pour l'éveil sensoriel, la motricité et une première initiation douce aux langues.</p>
            <div class="classes-rate">
                <a href="contact.html" class="border-btn">S'inscrire<i class="icon-arrow-icon"></i></a>
            </div>
        </div>
    </div>
</div>"""

    # Item 2: Maternelle
    item2 = """<div class="col-xl-4 col-lg-6 col-md-6 wow fadeInUp" data-wow-delay=".2s">
    <div class="classes-box-item mt-0 box-shadow active">
        <div class="classes-image">
            <img src="assets/img/classes/classes2.png" alt="Maternelle">
            <div class="date-box">
                <span> <i class="fa-solid fa-child"></i> 3 - 6 ans</span>
            </div>
        </div>
        <div class="classes-content">
            <div class="location">
                <span><i class="fa-solid fa-screen-users"></i> Écrans LCD & Trilinguisme</span>
            </div>
            <h2><a href="program-details.html">Cycle Maternelle</a></h2>
            <p>Développement de l'autonomie et immersion trilingue (Ar/Fr/En). Salles équipées d'écrans LCD pour un éveil interactif.</p>
            <div class="classes-rate">
                <a href="contact.html" class="border-btn active">S'inscrire<i class="icon-arrow-icon"></i></a>
            </div>
        </div>
    </div>
</div>"""

    # Item 3: Primaire
    item3 = """<div class="col-xl-4 col-lg-6 col-md-6 wow fadeInLeft" data-wow-delay=".5s">
    <div class="classes-box-item mt-0 box-shadow">
        <div class="classes-image">
            <img src="assets/img/classes/classes3.jpg" alt="Primaire">
            <div class="date-box">
                <span> <i class="fa-solid fa-graduation-cap"></i> 6 - 12 ans</span>
            </div>
        </div>
        <div class="classes-content">
            <div class="location">
                <span><i class="fa-solid fa-laptop-code"></i> High-Tech & Excellence</span>
            </div>
            <h2><a href="program-details.html">Cycle Primaire</a></h2>
            <p>Excellence académique avec salle informatique, tableux interactifs, connexion internet et vidéo-projecteurs dans chaque classe.</p>
            <div class="classes-rate">
                <a href="contact.html" class="border-btn">S'inscrire<i class="icon-arrow-icon"></i></a>
            </div>
        </div>
    </div>
</div>"""

    # Item 4: Vie Scolaire
    item4 = """<div class="col-xl-4 col-lg-6 col-md-6 wow fadeInRight" data-wow-delay=".7s">
    <div class="classes-box-item mt-0 box-shadow">
        <div class="classes-image">
            <img src="assets/img/classes/classes01.jpg" alt="Vie Scolaire">
            <div class="date-box">
                <span> <i class="fa-solid fa-palette"></i> Ateliers</span>
            </div>
        </div>
        <div class="classes-content">
            <div class="location">
                <span><i class="fa-solid fa-masks-theater"></i> Épanouissement</span>
            </div>
            <h2><a href="program-details.html">Vie Scolaire & Ateliers</a></h2>
            <p>Ateliers artistiques, musique, sport et sorties pédagogiques pour cultiver les talents de chaque enfant.</p>
            <div class="classes-rate">
                <a href="contact.html" class="border-btn">Découvrir<i class="icon-arrow-icon"></i></a>
            </div>
        </div>
    </div>
</div>"""

    # Item 5: Transport
    item5 = """<div class="col-xl-4 col-lg-6 col-md-6 wow fadeInUp" data-wow-delay=".3s">
    <div class="classes-box-item mt-0 box-shadow">
        <div class="classes-image">
            <img src="assets/img/classes/classes02.jpg" alt="Transport">
            <div class="date-box">
                <span> <i class="fa-solid fa-bus"></i> Transport</span>
            </div>
        </div>
        <div class="classes-content">
            <div class="location">
                <span><i class="fa-solid fa-location-crosshairs"></i> Suivi GPS</span>
            </div>
            <h2><a href="program-details.html">Transport Scolaire</a></h2>
            <p>Bus modernes et sécurisés avec accompagnatrices diplômées et suivi GPS en temps réel pour une sécurité maximale.</p>
            <div class="classes-rate">
                <a href="contact.html" class="border-btn">Infos Transport<i class="icon-arrow-icon"></i></a>
            </div>
        </div>
    </div>
</div>"""

    # Item 6: Restauration
    item6 = """<div class="col-xl-4 col-lg-6 col-md-6 wow fadeInLeft" data-wow-delay=".7s">
    <div class="classes-box-item mt-0 box-shadow">
        <div class="classes-image">
            <img src="assets/img/classes/classes03.jpg" alt="Cantine">
            <div class="date-box">
                <span> <i class="fa-solid fa-utensils"></i> Cantine</span>
            </div>
        </div>
        <div class="classes-content">
            <div class="location">
                <span><i class="fa-solid fa-shop"></i> Restauration & Shop</span>
            </div>
            <h2><a href="program-details.html">Cantine & Mini-Shop</a></h2>
            <p>Repas sains et équilibrés préparés avec soin. Notre mini-shop propose des goûters de qualité sélectionnés par l'école.</p>
            <div class="classes-rate">
                <a href="contact.html" class="border-btn">Menu Semaine<i class="icon-arrow-icon"></i></a>
            </div>
        </div>
    </div>
</div>"""

    grid_content = f"""<div class="row g-4">
    {item1}
    {item2}
    {item3}
    {item4}
    {item5}
    {item6}
</div>"""

    # Replace the entire row containing classes
    content = re.sub(r'<div class="row g-4">.*?</div>\s*<div class="pagination-wrap">', 
                     f'{grid_content}\n<div class="pagination-wrap">', 
                     content, flags=re.DOTALL)

    # 7. Update Footer (Simplified replacement for branding)
    content = content.replace('La Victoire is an early childhood education school', 'École La Victoire est un établissement d\'excellence à Tétouan, accompagnant vos enfants de la crèche au primaire.')
    content = content.replace('<h3>Quick Links</h3>', '<h3>Liens Rapides</h3>')
    content = content.replace('<h3>Categories</h3>', '<h3>Contact</h3>')
    content = content.replace('Address:', 'Adresse :')
    content = content.replace('Germany — 785 15h Street, Office<br>\n                                                    478 Berlin, De 81566', 'Rue Yassima, en face de la Pharmacie Bakkali,<br>Tétouan 93000, Maroc')
    
    # Remove Preloader logo text
    content = content.replace('<span data-text-preloader="K" class="letters-loading">', '<span data-text-preloader="V" class="letters-loading">')
    content = content.replace('K\n                    </span>', 'V\n                    </span>')
    # Just remove the rest of KIDZA letters by putting empty spans if needed, or better, replace with LA VICTOIRE
    # But for now, let's keep it simple or remove the whole txt-loading
    
    # 8. Clean up Preloader
    content = re.sub(r'<div class="txt-loading">.*?</div>', '<div class="txt-loading"><span class="letters-loading">LA VICTOIRE</span></div>', content, flags=re.DOTALL)

    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)

    print(f"Successfully updated {path}")

if __name__ == "__main__":
    update_program_page()
