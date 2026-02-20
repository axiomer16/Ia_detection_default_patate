import os
import sys

# Ajout du répertoire parent pour importer infer.py
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from infer import run_inference

def main():
    print("\n" + "="*80)
    print("   DÉMONSTRATION DE DÉTECTION IA de maleformations sur pommes de terre")
    print("="*80)
    print("Ce script va lancer l'analyse sur le dossier de test.\n")

    dossier_images = os.path.join('data', 'images', 'test')

    if not os.path.exists(dossier_images):
        print(f"    Attention : Le dossier '{dossier_images}' n'existe pas.")
        return

    print(f"  Démarrage du moteur d'inférence...")
    print(f"  Dossier cible : {dossier_images}")
    print("-" * 80)
    
    try:
        run_inference(dossier_images)
    except Exception as e:
        print(f"\n  Une erreur est survenue pendant l'analyse : {e}")
        return

    path_resultat = os.path.join('runs', 'inference_results')

    print("-" * 80)
    print("\n  ANALYSE TERMINÉE AVEC SUCCÈS")
    print(f"  Vous pouvez ouvrir et retrouver tout les images dans le dossier : {path_resultat}")
    print("="*80)

if __name__ == "__main__":
    main()
