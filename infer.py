from ultralytics import YOLO
import os

def run_inference(source_folder):
    
    # Chemin vers le modèle entraîné
    model_path = os.path.join('artifacts', 'best.pt') 
    
    if not os.path.exists(model_path):
        print(f"Erreur : Modèle introuvable à {model_path}")
        return

    print(f"Chargement du modèle depuis {model_path}...")
    model = YOLO(model_path)

    print(f"Inférence sur les images de : {source_folder}")
    
    results = model.predict(
        source=source_folder, 
        save=True, 
        save_txt=True,
        iou=0.2,  # Ajustement de la superposition des boîtes englobantes pour la détection des défauts
        project='runs', 
        name='inference_results',
        exist_ok=True
    )

    print(f"Résultats sauvegardés dans {os.path.join('runs', 'inference_results')}")

if __name__ == '__main__':
    run_inference('data/images/test')