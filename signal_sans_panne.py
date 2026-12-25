import numpy as np

print("Le fichier signal_sans_panne.py est exécuté !")

from generation_signaux import (
    N,
    generer_signal_normal,
    generer_rafales,
    creer_csv
)

# Signal normal
signal_normal = generer_signal_normal()

# Ajout des rafales
gust_flag, gust_signal = generer_rafales()

signal = np.clip(signal_normal + gust_signal, -30, 30)

# Aucune panne OFC
ofc_flag = np.zeros(N, dtype=int)
ofc_fault = np.zeros(N)
ofc_amplitude = np.zeros(N)
ofc_frequency = np.zeros(N)

# Création du CSV
creer_csv(
    signal,
    "signal_sans_panne.csv",
    ofc_flag,
    ofc_fault,
    ofc_amplitude,
    ofc_frequency
)
