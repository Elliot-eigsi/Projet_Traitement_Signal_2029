
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# PARAMETRES DU DETECTEUR

fe = 100

# Fenêtre de calcul de la tendance : 1 seconde
fenetre_tendance = fe

# Fenêtre de calcul du RMS : 1 seconde
fenetre_rms = fe

# Seuil de détection
seuil_rms = 0.12

# Durée pendant laquelle le seuil doit être dépassé
duree_confirmation = 0.5

# Nombre d'échantillons nécessaires pour confirmer la panne
confirmation = int(duree_confirmation * fe)


# FONCTION DE DETECTION

def detecter_ofc(nom_fichier):

    # Lecture du fichier CSV
    df = pd.read_csv(nom_fichier)

    temps = df["time_s"]
    signal = df["cmd_faulty_deg"]

    # 1. Estimation de la tendance avec une moyenne glissante
    tendance = signal.rolling(
        window=fenetre_tendance,
        min_periods=fenetre_tendance
    ).mean()

    # 2. Extraction des oscillations
    oscillation = signal - tendance

    # 3. Calcul du RMS glissant
    rms = np.sqrt(
        (oscillation ** 2).rolling(
            window=fenetre_rms,
            min_periods=fenetre_rms
        ).mean()
    )

    # 4. Estimation de la fréquence par les passages par zéro

    passages_zero = (
        oscillation * oscillation.shift(1) < 0
    ).astype(int)

    nombre_passages = passages_zero.rolling(
        window=fe,
        min_periods=fe
    ).sum()

    frequence_estimee = nombre_passages / 2

    # 5. Vérification du RMS et de la fréquence

    depassement = (
        (rms > seuil_rms)
        & (frequence_estimee >= 1.5)
        & (frequence_estimee <= 10)
    ).astype(int)

    # 6. Confirmation : le seuil doit être dépassé
    # pendant au moins 0,5 seconde consécutive
    confirmation_rms = (
        depassement.rolling(
            window=confirmation,
            min_periods=confirmation
        ).sum()
    )

    alarme = confirmation_rms >= confirmation

    # Premier instant de détection
    instants_detection = temps[alarme]

    if len(instants_detection) > 0:
        instant = instants_detection.iloc[0]
        print(f"Panne détectée à {instant:.2f} secondes")
    else:
        print("Aucune panne détectée")

    return temps, signal, rms, alarme



# TEST DES DIFFERENTES FREQUENCES

fichiers = [
    "test_ofc_2Hz.csv",
    "test_ofc_5Hz.csv",
    "test_ofc_8Hz.csv"
]

for fichier in fichiers:

    print(f"\n=== TEST : {fichier} ===")

    temps, signal, rms, alarme = detecter_ofc(fichier)



# TESTS DES AMPLITUDES, PANNES PROGRESSIVE ET SIGNAL SANS PANNE

fichiers = [
    "signal_sans_panne.csv",
    "test_amplitude_0.3.csv",
    "test_amplitude_0.6.csv",
    "test_amplitude_1.2.csv",
    "test_panne_progressive.csv"
]

for fichier in fichiers:
    print(f"\n=== TEST : {fichier} ===")
    temps, signal, rms, alarme = detecter_ofc(fichier)



# COMPARAISON DES RMS

# Calcul du RMS sans panne
temps_sans, signal_sans, rms_sans, alarme_sans = detecter_ofc(
    "signal_sans_panne.csv"
)

# Calcul du RMS avec panne progressive
temps_progressif, signal_progressif, rms_progressif, alarme_progressive = detecter_ofc(
    "test_panne_progressive.csv"
)

# Affichage comparatif
plt.figure(figsize=(14, 6))

plt.plot(
    temps_sans,
    rms_sans,
    label="Sans panne (avec rafales)"
)

plt.plot(
    temps_progressif,
    rms_progressif,
    label="Avec panne progressive"
)

plt.axhline(
    seuil_rms,
    linestyle="--",
    label="Seuil de détection"
)

plt.xlabel("Temps (s)")
plt.ylabel("RMS (degrés)")
plt.title("Comparaison des RMS : sans panne et panne progressive")
plt.grid()
plt.legend()
plt.tight_layout()
plt.show()

# TEST DE FORTE ACTIVITE DU PILOTE

print("\n=== TEST : FORTE ACTIVITE DU PILOTE ===")

temps, signal, rms, alarme = detecter_ofc(
    "test_activite_pilote.csv"
)

# TEST DE PANNE AU CHANGEMENT DE PHASE

print("\n=== TEST : CHANGEMENT DE PHASE ===")

temps, signal, rms, alarme = detecter_ofc(
    "test_changement_phase.csv"
)

# TEST DES RAFALES
print("\n=== TEST : RAFALES ===")
temps, signal, rms, alarme = detecter_ofc("test_rafales.csv")

# TEST OFC PENDANT UNE RAFALE
print("\n=== TEST : OFC PENDANT UNE RAFALE ===")
temps, signal, rms, alarme = detecter_ofc(
    "test_ofc_pendant_rafale.csv"
)

# TEST DU FLUTTER
print("\n=== TEST : FLUTTER ===")
temps, signal, rms, alarme = detecter_ofc("test_flutter.csv")

# TEST DU DEFAUT MODULE
print("\n=== TEST : DEFAUT MODULE ===")
temps, signal, rms, alarme = detecter_ofc("test_defaut_module.csv")


print("\n=== TEST RMS PROGRESSIF ===")
temps, signal, rms, alarme = detecter_ofc("test_panne_progressive.csv")

print("RMS à 61 s :", rms.iloc[6100])
print("RMS à 62 s :", rms.iloc[6200])
print("RMS à 63 s :", rms.iloc[6300])
print("RMS à 64 s :", rms.iloc[6400])
print("RMS à 65 s :", rms.iloc[6500])








