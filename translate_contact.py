import os

file_path = r'c:\laragon\www\La Victoire V4.0\contact.html'
with open(file_path, 'r', encoding='utf-8') as f:
    text = f.read()

replacements = [
    # Preloader
    ("Loading", "Chargement"),
    # Offcanvas header
    ("Hello There!", "Bonjour !"),
    ("Lorem ipsum dolor sit amet consectetur adipisicing elit. Animi natus quasi sunt eum ducimus.", 
     "Bienvenue à La Victoire. N'hésitez pas à nous contacter pour toute information."),
    ("Contact Us", "Contactez-nous"),
    ("Call Us", "Téléphone"),
    ("+49 (03) 9834 939 99", "06 38 91 53 02"),
    ('href="tel:+4903983493999"', 'href="tel:+212638915302"'),
    ('href="tel:+00479394888"', 'href="tel:+212638915302"'),
    ("+00 (47) 939 4888", "06 38 91 53 02"),
    ("Send Email", "Email"),
    ("Chicago 53755 NY, USA", "Tétouan, Maroc"),
    ("Graaf Floriss 22A CH NY", "Tétouan, Maroc"),
    ("Location", "Localisation"),
    ("Start Learning", "Pré-inscription"),
    # Top bar
    ("Kindergarten is an early childhood educational environment", 
     "La Victoire — Un environnement éducatif d'excellence"),
    ("Learn More", "En savoir plus"),
    # Nav categories
    ("Categories", "Cycles"),
    ("outerwear", "Maternelle"),
    ("baby-clothing", "Primaire"),
    ("dresses-skirts", "Soutien Scolaire"),
    # Nav links
    (">Home<", ">Accueil<"),
    ("Home 01", "Général"),
    ("Home 02", "Maternelle"),
    ("Home 03", "Primaire"),
    ("Home 04", "Numérique"),
    (">Pages<", ">L'École<"),
    ("About Us", "Notre Philosophie"),
    ("Teachers", "Enseignants"),
    ("Our Teachers", "Notre Équipe"),
    ("Teacher Details", "Profil Enseignant"),
    ("Event", "Événements"),
    ("Our Event", "Agenda"),
    ("Event Details", "Détail Événement"),
    ("Pricing Plan", "Frais de Scolarité"),
    ("Testimonails", "Témoignages"),
    ("Our History", "Notre Histoire"),
    ("Faqs", "FAQ"),
    ("Comming Soon", "Bientôt disponible"),
    ("404 Error", "Page 404"),
    (">Programs<", ">Programmes<"),
    ("Our Programs", "Nos Cycles"),
    ("Programs Details", "Détails Programmes"),
    ("Blog Gird", "Actualités"),
    ("Blog Standard", "Vie Scolaire"),
    ("Blog Details", "Détail Article"),
    ("Shop Page", "Boutique"),
    ("Shop Details", "Détail Produit"),
    ("Shop Cart", "Panier"),
    ("CheckOut", "Commande"),
    # Search placeholder
    ('placeholder="Search Here..."', 'placeholder="Rechercher..."'),
    # Cart sidebar
    ("Shopping cart", "Panier"),
    ("Baby Bib Pink", ""),
    ("Plastic Roller Mop", ""),
    ("Subtotal:", "Sous-total :"),
    ("$113.00", "0.00 MAD"),
    ('href="shop-cart.html" class="theme-btn mb-2 w-100"> view cart', 'href="#" class="theme-btn mb-2 w-100"> Voir le panier'),
    ('href="checkout.html" class="theme-btn w-100 style-2"> checkout', 'href="#" class="theme-btn w-100 style-2"> Commander'),
    # Breadcrumb
    ('>Home<', '>Accueil<'),
    ("Contact Us", "Contactez-nous"),
    # Contact section
    ("Send Your Message", "Envoyez votre message"),
    ('action="https://modinathemes.com/kidza-html/contact.php"', 'action="contact.php"'),
    (">Name<", ">Nom<"),
    ('placeholder="Your Name"', 'placeholder="Votre nom"'),
    (">Your Email<", ">Email<"),
    ('placeholder="Email Address"', 'placeholder="Votre adresse email"'),
    (">Phone<", ">Téléphone<"),
    ('placeholder="Phone Number"', 'placeholder="Numéro de téléphone"'),
    (">Department<", ">Objet<"),
    ('placeholder="Your department"', 'placeholder="Objet de votre message"'),
    (">Your message<", ">Votre message<"),
    ('placeholder="Your Message..."', 'placeholder="Votre message..."'),
    # Contact info panel
    ("Get In Touch", "Contactez-Nous"),
    ("Contact <span>Us For Help</span>", "Besoin d'une <span>information ?</span>"),
    ("Dolor sit amet, consectetur adipiscing elit. Nibh \n                                 ullamcorper felis arcu elementum..",
     "Notre équipe est disponible du lundi au vendredi pour répondre à toutes vos questions."),
    ("+49 (03) 9834 939 99", "06 38 91 53 02"),
    ("Send Email", "Email"),
    ("2702 Memory Lane Chicago <br> 53755 NY, USA", "Campus La Victoire,<br>Tétouan, Maroc"),
    # Google map - replace with La Victoire location in Tetouan
    ('src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d6678.7619084840835!2d144.9618311901502!3d-37.81450084255415!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x6ad642b4758afc1d%3A0x3119cc820fdfc62e!2sEnvato!5e0!3m2!1sen!2sbd!4v1641984054261!5m2!1sen!2sbd"',
     'src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3334.3!2d-5.37!3d35.57!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0xd0b4294e9085e3f%3A0x5c7a9b2c2a2e2700!2sT%C3%A9touan%2C%20Morocco!5e0!3m2!1sfr!2sma!4v1711066800000!5m2!1sfr!2sma"'),
    # Footer
    ("La Victoire is an early childhood education school where all children, typically aged 4 to 6, begin their learning journey.", 
     "La Victoire est un établissement d'excellence qui accompagne vos enfants de la crèche au primaire."),
    ("Quick Links", "Liens Utiles"),
    ("> Our Programs", "> Nos Cycles"),
    ("> Our Blogs", "> Vie Scolaire"),
    ("> FAQ'S", "> FAQ"),
    ("> Contact Us", "> Contact"),
    ("> 404 Page", "> Page 404"),
    ("Categories", "Coordonnées"),
    ("Address:", "Adresse :"),
    ("Germany — 785 15h Street, Office\n                                                     478 Berlin, De 81566",
     "Campus La Victoire,\n                                                     Tétouan, Maroc"),
    ("Phone:", "Téléphone :"),
    ("+(39) 923 939 488", "06 38 91 53 02"),
    ("Mail Us:", "Email :"),
    ("Newsletter Signup", "Newsletter"),
    ('placeholder="Enter your e-mail"', 'placeholder="Votre adresse email"'),
    ("Get the latest updates and offers for \n                                         business services yearly.",
     "Restez informé des dernières actualités de l'école."),
    ("© All Copyright 2026 by", "© Tous droits réservés 2026 —"),
    ("Terms &amp; Condition", "Mentions légales"),
    ("Privacy Policy", "Politique de confidentialité"),
    # html lang
    ('<html lang="en">', '<html lang="fr">'),
]

count = 0
for old_str, new_str in replacements:
    if old_str in text:
        text = text.replace(old_str, new_str)
        count += 1

# Remove the cart dummy items (keep but empty)
import re
# Empty the cart widget items
text = re.sub(
    r'(<div class="cartmini__widget">).*?(<div class="cartmini__checkout">)',
    r'\1\n            <div class="cartmini__empty text-center" style="padding: 20px 0;"><p>Votre panier est vide.</p></div>\n            \2',
    text, flags=re.DOTALL
)

# Remove the shopping cart button from header
text = text.replace(
    '<button id="openButton" class="cart-icon">\n                                     <i class="fas fa-shopping-cart"></i>\n                                 </button>\n                                 ',
    ''
)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(text)

print(f'Done! Applied {count} replacements to {file_path}')
