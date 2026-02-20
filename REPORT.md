# RAPPORT TECHNIQUE : Détection de défauts sur pommes de terre

**Candidat :** Raphaël VERY    

---

## 1. Contexte et Objectifs

L'objectif de ce projet est de développer un modèle d'intelligence artificielle capable de détecter et classifier des défauts internes sur des tranches de pommes de terre pour un usage industriel.

Le modèle doit identifier trois classes spécifiques :
*   **0 : Verdissement** (Altération de couleur due à la chlorophylle et solanine).
*   **1 : Endommagement interne** (Noircissement, chocs, taches internes).
*   **2 : Morsure et Galerie** (Attaques de nuisibles, trous physiques).

---

## 2. Stratégie de Préparation des Données


### Le Problème du "Data Leakage"
Les pommes de terre sont découpées en plusieurs tranches. Si nous répartissons les images aléatoirement, la tranche N°1 d'une pomme de terre pourrait se retrouver dans l'ensemble d'entraînement et la tranche N°2 de la *même* pomme de terre dans l'ensemble de test. Le modèle "tricherait" en reconnaissant la forme de la pomme de terre plutôt que le défaut.

### La Solution Mise en Œuvre (`split_data.py`)
J'ai développé un script qui regroupe les images par **identifiant unique de pomme de terre** avant de faire la répartition.
*   **Méthode :** Extraction de l'ID depuis le nom de fichier (ex: `potato_42_slice_1.bmp` -> ID `potato_42`).
*   **Répartition :** Une pomme de terre entière (et toutes ses tranches) appartient soit au Train, soit au Val, soit au Test.

**Répartition des datasets :**
*   **Train (80%) :** Pour l'apprentissage des poids du modèle.
*   **Val (15%) :** Pour ajuster les hyperparamètres pendant l'entraînement.
*   **Test (5%) :** Pour l'évaluation finale totalement inédite.

---

## 3. Choix Technologiques et Entraînement

### Modèle
J'ai choisi l'architecture **YOLOv11 Nano (`yolo11n.pt`)** et l'utilisation de la bibliothèque **ultralytics**.

### Hyperparamètres et Augmentations (`train.py`)
Pour rendre le modèle robuste aux variations de position des pommes de terre sur un convoyeur, j'ai appliqué des augmentations d'images agressives :

*   **Rotation (`degrees=180`) :** Les pommes de terre peuvent arriver dans n'importe quel sens.
*   **Miroirs (`flipud`, `fliplr`) :** Symétrie verticale et horizontale.
*   **Mosaic (`1.0`) :** Combine 4 images en une pour forcer le modèle à détecter des objets plus petits et dans des contextes variés.
*   **HSV (`hsv_h=0.015`) :** J'ai volontairement gardé la variation de teinte (Hue) très faible pour ne pas fausser la détection du "Verdissement", qui est basée sur la couleur.

**Configuration d'entraînement :**
*   **Epochs :** 50 .
*   **Patience :** 10 (Arrêt automatique si le modèle ne progresse plus pour éviter le sur-apprentissage).
*   **Image Size :** 640px.

---

## 4. Résultats et Métriques

Les métriques détaillées (matrices de confusion, superposition des détections) sont générées automatiquement par YOLO à la fin de l'entraînement.

Vous pouvez les consulter dans le dossier :
`runs/inference_results/`

*   **Matrice de confusion :** Permet de voir si le modèle confond (Exemple: les "Morsures" avec les "Endommagements internes").

* **Superposition des détections(iou) :** Permet d'ajuster la tolérance de la superposition des cadres de detection (Exemple: Dans l’image PDT24787_0, plusieurs zones de verdissement apparaissaient presque au même endroit. Ce paramètre permet alors de conserver un seul cadre.)

Si les résultats montrent une confusion entre les classes, cela provient probablement de la similitude visuelle entre certaines taches sombres (dommages) et les trous profonds (galeries).

**Lien de téléchargement (SwissTransfer) :** https://www.swisstransfer.com/d/29f5734e-2a70-47a6-9ebe-492bf7eca9bd