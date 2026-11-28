import os
from PIL import Image, ImageDraw
from fpdf import FPDF
from fpdf.enums import XPos, YPos

# ==========================================
# 1. STRUCTURE DU PDF (STRICTEMENT 2 PAGES)
# ==========================================
class PDFTechnicalDoc(FPDF):
    def header(self):
        self.set_font("Helvetica", "B", 10)
        self.set_text_color(40, 40, 40)
        self.cell(0, 8, "ASSISTANT DE MAINTENANCE - DIAGNOSTIC & PANNES", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="L")
        self.set_draw_color(200, 200, 200)
        self.line(10, 18, 200, 18)
        self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(128, 128, 128)
        self.cell(0, 10, f"Page {self.page_no()}/{{nb}} - Base de Connaissances Assistant", align="C")

def create_pdf(filename, title, category, p1_sections, p2_sections, image_path):
    pdf = PDFTechnicalDoc()
    pdf.alias_nb_pages()
    
    # PAGE 1 : Titre, Image réelle du problème et Description
    pdf.add_page()
    pdf.set_auto_page_break(auto=False)

    pdf.set_font("Helvetica", "B", 14)
    pdf.set_text_color(180, 0, 0) 
    pdf.multi_cell(0, 8, title)
    
    pdf.set_font("Helvetica", "B", 10)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 6, f"Famille cible : {category}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(3)

    # Insertion de l'image spécifique au problème (ou image par défaut si absente)
    if not os.path.exists(image_path):
        image_path = "default_panne.png" # Image de secours si l'image spécifique manque

    if os.path.exists(image_path):
        pdf.image(image_path, x=15, w=180)
        pdf.ln(6)

    for sec_title, sec_content in p1_sections:
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_text_color(0, 51, 102)
        pdf.cell(0, 7, sec_title, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        
        pdf.set_font("Helvetica", "", 10)
        pdf.set_text_color(30, 30, 30)
        pdf.multi_cell(0, 5, sec_content)
        pdf.ln(3)

    # PAGE 2 : Solutions et Procédures de Réparation
    pdf.add_page()

    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(0, 51, 102)
    pdf.cell(0, 8, "Plan de Resolution & Actions Correctives", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.ln(4)

    for sec_title, sec_content in p2_sections:
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_text_color(180, 0, 0)
        pdf.cell(0, 7, sec_title, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        
        pdf.set_font("Helvetica", "", 10)
        pdf.set_text_color(30, 30, 30)
        pdf.multi_cell(0, 5, sec_content)
        pdf.ln(4)

    pdf.output(filename)

# ==========================================
# 2. CRÉATION D'UNE IMAGE DE SECOURS PAR DÉFAUT
# ==========================================
def create_default_image():
    img_path = "default_panne.png"
    if not os.path.exists(img_path):
        img = Image.new('RGB', (800, 350), color=(240, 240, 240))
        d = ImageDraw.Draw(img)
        d.rectangle([15, 15, 785, 335], outline=(150, 0, 0), width=3)
        d.text((50, 150), "PHOTO REELLE DU PROBLEME (A remplacer par votre image)", fill=(150, 0, 0))
        img.save(img_path)

# ==========================================
# 3. BASE DE DONNÉES AVEC ASSOCIATION D'IMAGES
# ==========================================
def build_full_corpus():
    pannes_db = [
        ("Absence totale d'alimentation - Voyant éteint", "Câble secteur ou carte d'alimentation grillée suite à une surtension.", "1. Tester le câble sur une autre prise.\n2. Vérifier le fusible interne.\n3. Remplacer la carte d'alimentation.", "panne_alim.png"),
        ("Surchauffe critique et arrêt automatique", "Filtre à air obstrué ou ventilateur bloqué par de la poussière.", "1. Nettoyer ou remplacer le filtre à air.\n2. Dépoussiérer les pales du ventilateur.\n3. S'assurer d'un espace de dégagement de 50cm.", "panne_surchauffe.png"),
        ("Image floue / Impossible de faire la mise au point", "Présence de condensation ou rayure profonde sur la lentille principale.", "1. Nettoyer l'optique avec un produit microfibre adapté.\n2. Remplacer le bloc optique si la lentille est fissurée.", "panne_flou.png"),
        ("Déformation géométrique excessive (Effet Trapèze)", "Mauvais positionnement physique de l'appareil face à la surface.", "1. Ajuster l'inclinaison physique.\n2. Activer la correction Keystone numérique dans le menu OSD.", "panne_trapeze.png"),
        ("Dominante de couleur anormale (Teinte jaune/verte)", "Roue chromatique (DLP) endommagée ou lampe en fin de vie.", "1. Vérifier le connecteur de la roue de couleurs.\n2. Remplacer le module lampe principal.", "panne_couleur.png"),
        ("Message 'Aucun Signal' sur la source HDMI", "Câble défectueux ou incompatibilité de résolution HDCP.", "1. Essayer un autre câble HDMI certifié.\n2. Réinitialiser la résolution de l'ordinateur source.", "panne_signal.png"),
        ("Absence de son sur les haut-parleurs intégrés", "Volume réglé à zéro ou carte audio interne défectueuse.", "1. Vérifier le menu Mute/Volume du projecteur.\n2. Tester la sortie Jack audio externe.", "panne_son.png"),
        ("Bruit anormal et vibrations excessives du boîtier", "Ventilateur endommagé ou corps étranger dans le châssis.", "1. Ouvrir le capot de protection.\n2. Retirer l'obstruction ou remplacer le ventilateur défectueux.", "panne_bruit.png"),
        ("Télécommande infrarouge complètement inopérante", "Piles usées ou capteur IR frontal obstrué/cassé.", "1. Changer les piles de la télécommande.\n2. Vérifier la visibilité du récepteur infrarouge.", "panne_telecommande.png"),
        ("Échec de la calibration tactile (Projecteur Interactif)", "Câble USB tactile déconnecté ou miroir UST sale.", "1. Rebrancher le câble USB de liaison.\n2. Nettoyer délicatement le miroir de renvoi sphérique.", "panne_tactile.png"),
        ("Coupures intermittentes de l'affichage vidéo", "Port HDMI dessoudé ou surchauffe du processeur graphique.", "1. Refixer la carte mère.\n2. Remplacer le connecteur HDMI endommagé.", "panne_coupure.png"),
        ("Explosion ou claquage prématuré de la lampe", "Surtension électrique ou fin de cycle thermique atteinte.", "1. Installer un régulateur de tension.\n2. Remplacer le bloc lampe d'origine et réinitialiser le compteur.", "panne_lampe.png"),
        ("Lignes verticales parasites sur toute l'image", "Nappe de liaison de la matrice LCD/DMD endommagée.", "1. Reconnecter la nappe interne.\n2. Remplacer la matrice d'affichage défectueuse.", "panne_lignes.png"),
        ("Blocage complet du système (Erreur Firmware planté)", "Corruption de la mémoire Flash lors d'une mise à jour.", "1. Flasher à nouveau le firmware via le port USB de service.\n2. Remplacer la puce mémoire principale.", "panne_firmware.png"),
        ("Perte de connexion réseau Wi-Fi / RJ45", "Module réseau défectueux ou configuration IP incorrecte.", "1. Réinitialiser les paramètres réseau.\n2. Remplacer le dongle Wi-Fi propriétaire.", "panne_reseau.png"),
        ("Présence de taches sombres permanentes sur l'image", "Brûlure de la matrice polarisante interne ou poussière interne.", "1. Nettoyer les polariseurs optiques.\n2. Remplacer le panneau LCD défectueux.", "panne_taches.png"),
        ("Vitesse excessive des ventilateurs au démarrage", "Sonde thermique défectueuse signalant une fausse alerte", "1. Mettre à jour le firmware.\n2. Remplacer la sonde de température défectueuse.", "panne_ventilo.png"),
        ("Impossibilité d'éteindre l'appareil par la télécommande", "Boîtier de commande frontal en court-circuit.", "1. Débrancher le panneau de commande tactile.\n2. Remplacer la nappe de boutons.", "panne_bouton.png"),
        ("Châssis fissuré suite à une chute accidentelle", "Dommage structurel externe nécessitant un remplacement", "1. Transférer les composants dans une coque de boîtier de rechange.", "panne_chassis.png"),
        ("Erreur critique du capteur de luminosité automatique", "Capteur optique obstrué par de la saleté ou débranché.", "1. Nettoyer la cellule photoélectrique.\n2. Réinitialiser les réglages usine.", "panne_capteur.png")
    ]

    corpus = []
    count = 1
    cat = "Projecteur"

    for panne_titre, cause, solution, img_name in pannes_db:
        doc_img_file = f"{cat.lower()}_{img_name}"
        
        doc = {
            "id": f"DOC-{count:02d}",
            "category": cat,
            "title": f"Fiche Diagnostic {count:02d} : {panne_titre} ({cat})",
            "image": doc_img_file,
            "p1_sections": [
                ("1. Description de la Panne / Symptome", f"L'equipement presente un dysfonctionnement critique de type : '{panne_titre}'. Cette anomalie perturbe l'exploitation normale du materiel de type {cat} sur site."),
                ("2. Cause Racine Identifiee", cause),
                ("3. Consignes de Securite Avant Intervention", "Il est imperatif de debrancher l'appareil du secteur et d'attendre au moins 45 minutes pour dissiper toute chaleur residuelle avant toute manipulation technique.")
            ],
            "p2_sections": [
                ("4. Outils et Pieces de Rechange Requis", "Tournevis cruculaire, multimètre de contrôle, bombe à air sec, kit de nettoyage optique et pièces d'origine certifiées constructeur."),
                ("5. Plan d'Action Corrective (Step-by-Step)", solution),
                ("6. Controle de Validation Post-Reparation", "Realiser un test en charge d'une duree minimale de 20 minutes, verifier l'absence de voyants d'alerte et consigner l'intervention dans le carnet de maintenance.")
            ]
        }
        corpus.append(doc)
        count += 1

    return corpus

# ==========================================
# 4. EXÉCUTION DU SCRIPT
# ==========================================
if __name__ == "__main__":
    output_dir = "corpus_pdf_pannes"
    os.makedirs(output_dir, exist_ok=True)
    
    create_default_image()
    full_corpus = build_full_corpus()
    
    print(f"🔄 Generation de {len(full_corpus)} documents PDF pour les projecteurs...")
    
    for item in full_corpus:
        filepath = os.path.join(output_dir, f"{item['id']}_{item['category']}.pdf")
        create_pdf(filepath, item['title'], item['category'], item['p1_sections'], item['p2_sections'], item['image'])
        print(f"✅ Genere avec image [{item['image']}]: {filepath}")
        
    print(f"\n🎉 Terminé ! Les PDF des projecteurs sont dans '{output_dir}'.")