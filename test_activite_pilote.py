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

# Forte activité du pilote
activite_pilote = 0.9 + 0.1 * np.sin(2 * np.pi * 0.5 * temps)

# Variation supplémentaire de la commande
variation_pilote = 0.3 * np.sin(2 * np.pi * 0.5 * temps) * activite_pilote

# Signal final
signal = np.clip(
    signal_normal + gust_signal + variation_pilote,
    -30,
    30
)

# Aucune panne OFC
ofc_flag = np.zeros(N, dtype=int)
ofc_fault = np.zeros(N)
ofc_amplitude = np.zeros(N)
ofc_frequency = np.zeros(N)

# Création du CSV
creer_csv(
    signal,
    "test_activite_pilote.csv",
    ofc_flag,
    ofc_fault,
    ofc_amplitude,
    ofc_frequency
)

print("Test de forte activité du pilote terminé.")