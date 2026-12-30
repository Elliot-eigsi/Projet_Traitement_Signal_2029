
import numpy as np

from generation_signaux import (
    N,
    temps,
    generer_signal_normal,
    generer_rafales,
    creer_csv
)


# Signal normal et rafales

signal_normal = generer_signal_normal()
gust_flag, gust_signal = generer_rafales()


# Fréquences à tester

frequences = [2, 5, 8]

amplitude = 0.6

debut = 60
fin = 120

for frequence in frequences:

    # Initialisation des données de panne

    ofc_fault = np.zeros(N)
    ofc_amplitude = np.zeros(N)
    ofc_frequency = np.zeros(N)

    # Définition de la période de panne

    masque = (temps >= debut) & (temps < fin)

    temps_local = temps[masque] - debut

    # Création de l'oscillation

    ofc_amplitude[masque] = amplitude
    ofc_frequency[masque] = frequence

    ofc_fault[masque] = (
        amplitude
        * np.sin(2 * np.pi * frequence * temps_local)
    )

    # Création du signal final

    signal = np.clip(
        signal_normal + gust_signal + ofc_fault,
        -30,
        30
    )

    ofc_flag = (ofc_amplitude > 0).astype(int)

    # Nom du fichier CSV

    nom_fichier = f"test_ofc_{frequence}Hz.csv"

    # Création du CSV

    creer_csv(
        signal,
        nom_fichier,
        ofc_flag,
        ofc_fault,
        ofc_amplitude,
        ofc_frequency
    )

    print(f"Test à {frequence} Hz terminé.")
