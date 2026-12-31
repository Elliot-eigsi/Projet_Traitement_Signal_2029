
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

# Initialisation des paramètres
ofc_flag = np.zeros(N, dtype=int)
ofc_fault = np.zeros(N)
ofc_amplitude = np.zeros(N)
ofc_frequency = np.zeros(N)

# Début et fin de la panne
debut = 60
fin = 120

masque = (temps >= debut) & (temps < fin)
temps_panne = temps[masque] - debut

# Amplitude variable : de 0,3° à 1,2°
amplitude = 0.3 + 0.9 * temps_panne / (fin - debut)

# Fréquence variable : de 2 Hz à 8 Hz
frequence = 2 + 6 * temps_panne / (fin - debut)

# Calcul de la phase instantanée
phase = 2 * np.pi * np.cumsum(frequence) / 100

# Enregistrement des caractéristiques
ofc_flag[masque] = 1
ofc_amplitude[masque] = amplitude
ofc_frequency[masque] = frequence

# Génération du défaut modulé
ofc_fault[masque] = amplitude * np.sin(phase)

# Signal final
signal = np.clip(
    signal_normal + gust_signal + ofc_fault,
    -30,
    30
)

# Création du CSV
creer_csv(
    signal,
    "test_defaut_module.csv",
    ofc_flag,
    ofc_fault,
    ofc_amplitude,
    ofc_frequency
)

print("Test du défaut modulé terminé.")
