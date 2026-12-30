
import numpy as np

from generation_signaux import (
    N,
    temps,
    generer_signal_normal,
    generer_rafales,
    creer_csv
)

# Paramètres de la panne
debut = 60
fin = 120
frequence = 5

# Génération du signal normal
signal_normal = generer_signal_normal()
gust_flag, gust_signal = generer_rafales()

# Initialisation des tableaux
ofc_fault = np.zeros(N)
ofc_amplitude = np.zeros(N)
ofc_frequency = np.zeros(N)

# Zone où la panne est présente
masque = (temps >= debut) & (temps < fin)
temps_local = temps[masque] - debut

# Amplitude qui augmente progressivement de 0 à 1.2°
ofc_amplitude[masque] = 1.2 * temps_local / (fin - debut)

# Création de l'oscillation progressive
ofc_frequency[masque] = frequence

ofc_fault[masque] = (
    ofc_amplitude[masque]
    * np.sin(2 * np.pi * frequence * temps_local)
)

# Création du signal final
signal = np.clip(
    signal_normal + gust_signal + ofc_fault,
    -30,
    30
)

ofc_flag = (ofc_amplitude > 0).astype(int)

# Export CSV
creer_csv(
    signal,
    "test_panne_progressive.csv",
    ofc_flag,
    ofc_fault,
    ofc_amplitude,
    ofc_frequency
)

print("Test de panne progressive terminé.")

