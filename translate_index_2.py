import os

file_path = r'c:\laragon\www\La Victoire V4.0\index-2.html'
with open(file_path, 'r', encoding='utf-8') as f:
    text = f.read()

replacements = {
    # Classes Section
    "Our Classes": "Nos Ateliers & Événements",
    "Nurturing  &amp; <span>Young Minds</span> – with <br class=\"d-none d-lg-block\"> Love & Learning": "Épanouissement &amp; <span>Créativité</span> – avec <br class=\"d-none d-lg-block\"> Amour & Apprentissage",
    "Jan 16, 2024": "16 Janv, 2026",
    "6391 Elgin St. Celina, USA": "Campus La Victoire",
    "Last Day of School end of Year Picnic": "Pique-nique de fin d'année",
    "Spring Garden Exploration Week for Children": "Semaine d'exploration nature",
    "Color Day Creative Festival With Creative Design": "Festival créatif de la journée des couleurs",
    "Get Ticket": "S'inscrire",
    "(10 Review)": "(10 Avis)",
    
    # Choose Us Section
    "Why Choose Us": "Pourquoi Nous Choisir",
    "Learn How to  Learning Our <span>Childrern</span> Effectively": "Un cadre d'apprentissage  <span>Idéal</span> pour l'épanouissement",
    "Dolor sit amet, consectetur adipiscing elit. Nibh ullamcorper felis arcu elementum. Viverra lectus nullam sagittis nunc imperdiet leo felis.": "Notre approche globale de l'éducation en maternelle valorise le bien-être, l'éveil et l'apprentissage à travers le jeu et l'ouverture sur le monde.",
    "Expert Teachers": "Professeurs Expérimentés",
    "Online Classes": "Approche Bilingue",
    "Affordable Prices": "Cadre Sécurisé",
    "More Programs": "Activités Périscolaires",
    
    # Testimonial Section
    "Testimonials": "Témoignages",
    "What Our Clients <span>Says</span> About us": "Ce que les <span>Parents</span> disent de nous",
    "Parent": "Parent d'élève",
    "Manager": "Directrice",
    "Design": "Design",
    "Ronald Richards": "Fatima Zahra",
    "Kathryn Murphy": "Amine",
    "Esther Howard": "Salma",
    "Eleanor Pena": "Yasmine",
    "Dolor sit amet, consectetur adipiscing elit. Nibh ullamcorper felis arcu elementum. Viverra lectus nullam sagittis nunc imperdiet leo felis. Ultrices mauris vitae cum bibendum Dolor sit amet, consectetur adipiscing elit.  Dolor sit amet, consectetur adipiscing elit.": "Une très belle école, avec une direction à l'écoute et des maîtresses très impliquées. L'évolution de notre enfant est remarquable depuis qu'il a rejoint La Victoire.",
    
    # Team Section
    "Our Teachers": "Notre Équipe",
    "Meet Our <span>Professional</span> Best Instructor": "Découvrez notre <span>équipe</span> pédagogique dédiée",
    
    # CTA Section / Global
    "Start Learning": "Pré-inscription",
    "Online Admission": "S'inscrire en ligne",
    "Learn More": "En savoir plus",
    "Read More Us": "Découvrir plus"
}

for old_str, new_str in replacements.items():
    text = text.replace(old_str, new_str)

with open(file_path, 'w', encoding='utf-8') as f:
    f.write(text)

print(f'{file_path} translated successfully')
