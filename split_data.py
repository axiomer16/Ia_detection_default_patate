import os
import shutil
import random

# --- CONFIGURATION ---
SOURCE_DIR = "../Entretien Stage"
DATA_DIR = "./data"

# Ratios : 80% Train, 15% Val, 5% Test
TRAIN_RATIO = 0.80
VAL_RATIO   = 0.15

def main():
    # 1. Nettoyage
    if os.path.exists(DATA_DIR):
        print(f" Nettoyage du dossier {DATA_DIR}...")
        shutil.rmtree(DATA_DIR)
        
    for split in ['train', 'val', 'test']:
        os.makedirs(os.path.join(DATA_DIR, 'images', split), exist_ok=True)
        os.makedirs(os.path.join(DATA_DIR, 'labels', split), exist_ok=True)

    # 2. Récupération des fichiers
    # On liste tout le dossier et on garde seulement si ça finit par .bmp
    print(f" Analyse des fichiers dans {SOURCE_DIR}...")
    
    all_files = os.listdir(SOURCE_DIR)
    image_files = []
    
    for filename in all_files:
        # On vérifie l'extension
        if filename.lower().endswith('.bmp'):
            full_path = os.path.join(SOURCE_DIR, filename)
            image_files.append(full_path)

    # 3. Groupement par ID de pomme de terre
    groups = {}
    
    for img_path in image_files:
        filename = os.path.basename(img_path)
        # Extraction de l'ID de la pomme de terre
        potato_id = "_".join(filename.split('_')[:-1])
        
        # Logique manuelle de grouping
        if potato_id not in groups:
            groups[potato_id] = []
        
        groups[potato_id].append(img_path)

    potato_ids = list(groups.keys())
    
    # Mélange
    random.seed(42)
    random.shuffle(potato_ids)
    
    # Calcul des index
    n = len(potato_ids)
    i_train = int(n * TRAIN_RATIO)
    i_val   = i_train + int(n * VAL_RATIO)
    
    splits = {
        'train': potato_ids[:i_train],
        'val':   potato_ids[i_train:i_val],
        'test':  potato_ids[i_val:]
    }

    # Copie des fichiers
    for split_name, ids in splits.items():
        # Dossiers de destination pour ce split (train/val/test)
        dest_img_dir = os.path.join(DATA_DIR, 'images', split_name)
        dest_lbl_dir = os.path.join(DATA_DIR, 'labels', split_name)

        for pid in ids:
            images_src_list = groups[pid]
            
            for img_src_path in images_src_list:
                # --- COPIE DE L'IMAGE ---
                shutil.copy(img_src_path, dest_img_dir)

                # --- COPIE DU LABEL ---
                base_without_ext = os.path.splitext(img_src_path)[0]
                txt_src_path = base_without_ext + ".txt"

                if os.path.exists(txt_src_path):
                    shutil.copy(txt_src_path, dest_lbl_dir)
                else:
                    print(f"Label manquant pour : {os.path.basename(img_src_path)}")

    print("\n Terminé !")

if __name__ == "__main__":
    main()
