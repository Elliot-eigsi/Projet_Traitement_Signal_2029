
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

# Paramètres des tests

amplitudes = [0.3, 0.6, 1.2]

frequence = 5
debut = 60
fin = 120

for amplitude in amplitudes:

    ofc_fault = np.zeros(N)
    ofc_amplitude = np.zeros(N)
    ofc_frequency = np.zeros(N)

    masque = (temps >= debut) & (temps < fin)

    temps_local = temps[masque] - debut

    # Création de la panne

    ofc_amplitude[masque] = amplitude
    ofc_frequency[masque] = frequence

    ofc_fault[masque] = (
        amplitude
        * np.sin(2 * np.pi * frequence * temps_local)
    )

    signal = np.clip(
        signal_normal + gust_signal + ofc_fault,
        -30,
        30
    )

    ofc_flag = (ofc_amplitude > 0).astype(int)

    nom_fichier = f"test_amplitude_{amplitude}.csv"

    creer_csv(
        signal,
        nom_fichier,
        ofc_flag,
        ofc_fault,
        ofc_amplitude,
        ofc_frequency
    )

    print(f"Test amplitude {amplitude} terminé.")
