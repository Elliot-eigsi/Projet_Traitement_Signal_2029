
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

# Ajout des rafales
gust_flag, gust_signal = generer_rafales()

# Initialisation de la panne
ofc_fault = np.zeros(N)
ofc_amplitude = np.zeros(N)
ofc_frequency = np.zeros(N)


# PANNE 1 : OFC SIMPLE


debut_simple = 92
fin_simple = 150

masque_simple = (
    (temps >= debut_simple) &
    (temps < fin_simple)
)

amplitude_simple = 0.6
frequence_simple = 4.7

temps_simple = temps[masque_simple] - debut_simple

ofc_amplitude[masque_simple] = amplitude_simple
ofc_frequency[masque_simple] = frequence_simple

ofc_fault[masque_simple] = (
    amplitude_simple
    * np.sin(2 * np.pi * frequence_simple * temps_simple)
)


# PANNE 2 : OFC PROGRESSIVE


debut_progressif = 180
fin_progressif = 240

masque_progressif = (
    (temps >= debut_progressif) &
    (temps < fin_progressif)
)

temps_progressif = temps[masque_progressif] - debut_progressif

frequence_progressive = 3.5

amplitude_progressive = (
    temps_progressif / (fin_progressif - debut_progressif)
)

ofc_amplitude[masque_progressif] = amplitude_progressive
ofc_frequency[masque_progressif] = frequence_progressive

ofc_fault[masque_progressif] = (
    amplitude_progressive
    * np.sin(2 * np.pi * frequence_progressive * temps_progressif)
)



# CREATION DU SIGNAL AVEC PANNE


signal = np.clip(
    signal_normal + gust_signal + ofc_fault,
    -30,
    30
)

ofc_flag = (ofc_amplitude > 0).astype(int)



# CREATION DU CSV


creer_csv(
    signal,
    "signal_avec_panne.csv",
    ofc_flag,
    ofc_fault,
    ofc_amplitude,
    ofc_frequency
)
