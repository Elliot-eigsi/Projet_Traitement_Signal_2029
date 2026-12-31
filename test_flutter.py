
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

# Initialisation des paramètres OFC
ofc_flag = np.zeros(N, dtype=int)
ofc_fault = np.zeros(N)
ofc_amplitude = np.zeros(N)
ofc_frequency = np.zeros(N)

# Début et fin du flutter
debut = 60
fin = 120

masque = (temps >= debut) & (temps < fin)

# Amplitude exponentielle avec saturation à 1,2°
amplitude = 1.2 * (
    1 - np.exp(-(temps[masque] - debut) / 12)
)

# Enregistrement des caractéristiques de la panne
ofc_flag[masque] = 1
ofc_amplitude[masque] = amplitude
ofc_frequency[masque] = 5

# Création de l'oscillation à 5 Hz
ofc_fault[masque] = (
    amplitude
    * np.sin(2 * np.pi * 5 * (temps[masque] - debut))
)

# Signal final
signal = np.clip(
    signal_normal + gust_signal + ofc_fault,
    -30,
    30
)

# Création du CSV
creer_csv(
    signal,
    "test_flutter.csv",
    ofc_flag,
    ofc_fault,
    ofc_amplitude,
    ofc_frequency
)

print("Test du flutter terminé.")
