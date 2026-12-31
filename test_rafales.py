
import numpy as np

from generation_signaux import (
    N,
    generer_signal_normal,
    generer_rafales,
    creer_csv
)

# Génération du signal normal
signal_normal = generer_signal_normal()

# Génération des rafales
gust_flag, gust_signal = generer_rafales()

# Aucun défaut OFC
ofc_flag = np.zeros(N, dtype=int)
ofc_fault = np.zeros(N)
ofc_amplitude = np.zeros(N)
ofc_frequency = np.zeros(N)

# Signal final : signal normal + rafales
signal = np.clip(signal_normal + gust_signal, -30, 30)

# Création du fichier CSV
creer_csv(
    signal,
    "test_rafales.csv",
    ofc_flag,
    ofc_fault,
    ofc_amplitude,
    ofc_frequency
)

print("Test des rafales terminé.")
