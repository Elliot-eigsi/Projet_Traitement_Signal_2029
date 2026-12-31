import numpy as np

from generation_signaux import (
    N,
    temps,
    generer_signal_normal,
    generer_rafales,
    creer_csv
)

# Signal normal
signal_normal = generer_signal_normal()

# Rafales
gust_flag, gust_signal = generer_rafales()

# Création de la panne OFC
ofc_flag = np.zeros(N, dtype=int)
ofc_fault = np.zeros(N)
ofc_amplitude = np.zeros(N)
ofc_frequency = np.zeros(N)

# La panne commence à 59 secondes
masque = (temps >= 59) & (temps < 100)

ofc_flag[masque] = 1
ofc_amplitude[masque] = 0.6
ofc_frequency[masque] = 5

ofc_fault[masque] = (
    0.6 * np.sin(2 * np.pi * 5 * (temps[masque] - 59))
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
    "test_changement_phase.csv",
    ofc_flag,
    ofc_fault,
    ofc_amplitude,
    ofc_frequency
)

print("Test du changement de phase terminé.")