import streamlit as st
import numpy as np
import pandas as pd

# =============================================================================
# 1. CONFIGURATION DE LA PAGE ET STYLE GRAPHIQUE
# =============================================================================
st.set_page_config(
    page_title="Système de Gestion des Notes",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Petit ajustement CSS pour rendre l'interface encore plus propre
st.markdown("""
    <style>
    .main { padding-top: 2rem; }
    .stButton>button { width: 100%; border-radius: 8px; font-weight: bold; }
    </style>
    """, unsafe_allow_html = True)

# =============================================================================
# 2. BARRE LATÉRALE (SIDEBAR) : CONFIGURATION DE L'AMPHITHÉÂTRE
# =============================================================================
st.sidebar.header("⚙️ Configuration Globale")
st.sidebar.write("Définissez la taille de votre promotion ici.")

# Sécurisation des entrées pour n (étudiants) et m (matières)
n = st.sidebar.number_input(
    "Nombre d'étudiants dans l'amphi :", 
    min_value=1, 
    max_value=100, 
    value=2, 
    step=1
)

m = st.sidebar.number_input(
    "Nombre de matières évaluées :", 
    min_value=1, 
    max_value=20, 
    value=2, 
    step=1
)

st.sidebar.divider()
st.sidebar.info("💡 **VibeCoding Tip** : Modifiez les chiffres ci-dessus pour adapter automatiquement les formulaires au centre !")

# =============================================================================
# 3. ZONE CENTRALE : TITRE ET PRESENTATION
# =============================================================================
st.title("🎓 Système de Gestion des Notes & Appréciations")
st.subheader("Propulsé par Python & Streamlit — Par Benjo")
st.write("Ce programme collecte les données d'une promotion, calcule les moyennes pondérées et génère les statistiques de la classe.")

st.divider()

# =============================================================================
# 4. ÉTAPE 1 : CONFIGURATION DES MATIÈRES ET DES COEFFICIENTS
# =============================================================================
st.header("📋 1. Paramétrage des Matières")
st.write("Entrez le nom et le coefficient de chaque matière.")

liste_matiere = []
liste_coefficient = []

# Génération dynamique des champs pour les matières à l'aide de colonnes
cols_matieres = st.columns(m)

for index_mat in range(m):
    with cols_matieres[index_mat]:
        st.markdown(f"#### 📖 Matière n°{index_mat + 1}")
        
        # Saisie sécurisée du nom de la matière
        nom_mat = st.text_input(
            f"Nom de la matière {index_mat + 1} :", 
            value=f"Matière {index_mat + 1}", 
            key=f"nom_mat_{index_mat}"
        )
        liste_matiere.append(nom_mat)
        
        # Saisie sécurisée du coefficient de la matière
        coef_mat = st.number_input(
            f"Coefficient pour {nom_mat} :", 
            min_value=1, 
            max_value=20, 
            value=2, 
            step=1, 
            key=f"coef_mat_{index_mat}"
        )
        liste_coefficient.append(coef_mat)

# Conversion de la liste de coefficients en tableau NumPy pour les calculs futurs
liste_coefficient_array = np.array(liste_coefficient)

st.divider()

# =============================================================================
# 5. ÉTAPE 2 : COLLECTE DES NOMS ET DES NOTES DES ÉTUDIANTS
# =============================================================================
st.header("👤 2. Registre des Étudiants & Notes")
st.write("Remplissez l'identité des étudiants et insérez leurs notes respectives.")

noms_etudiants = []
toutes_les_notes_classe = []

# Boucle principale pour générer un formulaire web par étudiant
for index_etu in range(n):
    st.markdown(f"### 🎯 Étudiant n°{index_etu + 1}")
    
    # Zone de saisie pour le nom de l'étudiant
    nom_etu = st.text_input(
        f"Nom complet de l'étudiant n°{index_etu + 1} :", 
        value=f"Étudiant {index_etu + 1}", 
        key=f"nom_etu_{index_etu}"
    )
    noms_etudiants.append(nom_etu)
    
    # Création de sous-colonnes dynamiques pour insérer les notes des matières
    cols_notes = st.columns(m)
    notes_de_cet_etudiant = []
    
    for index_mat in range(m):
        with cols_notes[index_mat]:
            # Saisie sécurisée des notes avec limites strictes entre 0.0 et 20.0
            note = st.number_input(
                f"Note de {nom_etu} en {liste_matiere[index_mat]} :",
                min_value=0.0,
                max_value=20.0,
                value=10.0,
                step=0.5,
                key=f"note_{index_etu}_{index_mat}"
            )
            notes_de_cet_etudiant.append(note)
            
    # Stockage de la liste de notes de cet étudiant dans notre matrice générale
    toutes_les_notes_classe.append(notes_de_cet_etudiant)
    st.markdown("---")

# =============================================================================
# 6. ÉTAPE 3 : ENGINE DE CALCUL ET AFFICHAGE DES RÉSULTATS
# =============================================================================
st.header("📊 3. Résultats de la Session")

# Bouton déclencheur pour lancer les calculs analytiques
if st.button("🚀 Calculer les moyennes et générer le rapport"):
    
    somme_coefficients = np.sum(liste_coefficient_array)
    moyennes_calculées = []
    appreciations = []
    
    st.success("Calculs terminés avec succès !")
    
    # Structure de mise en page pour afficher les fiches de résultats individuelles
    st.subheader("📄 Fiches de résultats individuelles")
    
    for i in range(n):
        notes_eleve_array = np.array(toutes_les_notes_classe[i])
        
        # Algorithme de calcul de la moyenne pondérée à l'aide de NumPy
        produit_pondéré = notes_eleve_array * liste_coefficient_array
        moyenne_ponderee = np.sum(produit_pondéré) / somme_coefficients
        moyennes_calculées.append(moyenne_ponderee)
        
        # Algorithme d'attribution automatique des appréciations
        if moyenne_ponderee >= 16:
            appreciation = "Excellent travail, félicitations !"
            status = "success"
        elif moyenne_ponderee >= 14:
            appreciation = "Très bien, continuez ainsi."
            status = "info"
        elif moyenne_ponderee >= 12:
            appreciation = "Assez bien. Des efforts à poursuivre."
            status = "info"
        elif moyenne_ponderee >= 10:
            appreciation = "Passable. Travail juste suffisant."
            status = "warning"
        else:
            appreciation = "Insuffisant. Doit redoubler d'efforts."
            status = "error"
            
        appreciations.append(appreciation)
        
        # Rendu visuel propre sous forme de boîte d'affichage Streamlit
        with st.expander(f"🔍 Rapport détaillé : {noms_etudiants[i].upper()}"):
            col_fiche1, col_fiche2 = st.columns(2)
            with col_fiche1:
                st.metric(label="Moyenne Générale", value=f"{round(moyenne_ponderee, 2)} / 20")
            with col_fiche2:
                if status == "success": st.success(appreciation)
                elif status == "info": st.info(appreciation)
                elif status == "warning": st.warning(appreciation)
                else: st.error(appreciation)
                
            # Affichage rapide de ses notes dans un petit tableau de données
            data_perso = {"Matière": liste_matiere, "Note": toutes_les_notes_classe[i]}
            st.table(pd.DataFrame(data_perso))

    # -------------------------------------------------------------------------
    # 7. STATISTIQUES GENERALES DE L'AMPHITHEÂTRE
    # -------------------------------------------------------------------------
    st.divider()
    st.subheader("📈 Vue d'ensemble de la Promotion")
    
    # Calcul de la moyenne de la classe avec NumPy
    moyenne_classe = np.mean(moyennes_calculées)
    
    col_stat1, col_stat2, col_stat3 = st.columns(3)
    with col_stat1:
        st.metric(label="Moyenne Globale de l'Amphi", value=f"{round(moyenne_classe, 2)} / 20")
    with col_stat2:
        st.metric(label="Meilleure Moyenne", value=f"{round(np.max(moyennes_calculées), 2)} / 20")
    with col_stat3:
        st.metric(label="Note la plus basse", value=f"{round(np.min(moyennes_calculées), 2)} / 20")

    # Génération d'un tableau DataFrame global propre à l'aide de Pandas
    st.markdown("#### 📋 Tableau Récapitulatif Global")
    tableau_global = pd.DataFrame({
        "Nom de l'Étudiant": [nom.upper() for nom in noms_etudiants],
        "Moyenne Pondérée": [round(moy, 2) for moy in moyennes_calculées],
        "Appréciation": appreciations
    })
    
    # Affichage du tableau interactif sur l'interface web
    st.dataframe(tableau_global, use_container_width=True)
    
else:
    st.info("ℹ️ Cliquez sur le bouton ci-dessus pour générer les rapports et analyser les moyennes après vos saisies.")