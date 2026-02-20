from ultralytics import YOLO

def train_model():
    model = YOLO('yolo11n.pt')

    try:
        results = model.train(
            data='data/data.yaml', # Fichier de configuration des données
            epochs=50,          # Ajustable selon le temps disponible (30-100)
            imgsz=640,          # Taille standard
            patience=10,        # Arrêt prématuré si pas d'amélioration
            project='artifacts_yolo', # Dossier de sortie
            name='pdt_detect',   # du nom du sous-dossier de sortie
            exist_ok=True,
            
            # Augmentations pour améliorer la robustesse
            degrees=180,        # Rotation +/- 180°
            flipud=0.5,         # Retournement vertical
            fliplr=0.5,         # Retournement horizontal
            hsv_h=0.015,        # Légère variation de teinte (attention à ne pas fausser le verdissement)
            mosaic=1.0          # Mélange d'images pour la robustesse
        )
        print("Entraînement terminé avec succès.")
        
        
    except Exception as e:
        print(f"Erreur durant l'entraînement : {e}")

if __name__ == '__main__':
    train_model()
