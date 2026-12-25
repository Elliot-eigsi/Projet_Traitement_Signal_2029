import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


#Paramètre du signal

fe=100 
duree = 300
N = fe * duree

#Création du vecteur temps
temps = np.arange(N)/fe

rng =np.random.default_rng(42)

#Points de réference du signal

def generer_signal_normal():
    temps_ref = [0, 60 , 120, 180, 240, 300]

    position_ref = [0, 3, 8, 2, -3, 0]

    signal = np.interp(temps, temps_ref, position_ref)

    return signal


#Generation des Phases

def generer_phases():

    phase = np.select(
        [
            temps < 60,
            temps < 120,
            temps < 180,
            temps < 240,
            temps < 300
        ],

        [
            "approche",
            "virage",
            "sortie_virage",
            "nouveau_virage",
            "finale"
        ],

        default = "finale"
    )
    return phase


#Generation des rafales

def generer_rafales():

    gust_flag= (

        ((temps >= 60) & (temps < 72)) |
        ((temps >= 210) & (temps < 218))

    ).astype(int)

    gust_signal = np.zeros(N)

    masque = gust_flag == 1

    gust_signal[masque] = (
        0.15*np.sin(2*np.pi*temps[masque])
    )
    return gust_flag, gust_signal


#Activer le pilote

def generer_activité_pilote(signal):

    activite = (
        0.15 
        + 0.25*np.abs(np.gradient(signal)) *fe
        + rng.uniform(0,0.10,N)
    )

    return np.clip(activite,0,1)


#Codage sur 16Bits

def encoder_signal(signal):

    signal_limite = np.clip(signal, -30, 30)

    code_int16 = np.rint(
        (signal_limite + 30) * (65535 / 60) - 32768
    ).astype(np.int16)

    code_uint16 = code_int16.view(np.uint16)

    code_hex16 = np.array([
        f"0x{valeur:04X}" for valeur in code_uint16
    ])

    return code_int16, code_uint16, code_hex16


#Creation du fichier CSV

def creer_csv(signal, nom_fichier, ofc_flag,
              ofc_fault, ofc_amplitude, ofc_frequency):

    signal_normal = generer_signal_normal()

    phase = generer_phases()

    gust_flag, gust_signal = generer_rafales()

    pilot_activity = generer_activité_pilote(signal_normal)

    high_input_flag = (
        np.abs(signal_normal) >= 8
    ).astype(int)

    code_int16, code_uint16, code_hex16 = encoder_signal(signal)

    cmd_rate = np.diff(signal, prepend=signal[0]) * fe

    donnees = pd.DataFrame({

        "time_s": temps,
        "phase": phase,

        "cmd_nominal_deg": signal_normal,
        "cmd_faulty_deg": signal,

        "cmd_code_int16": code_int16,
        "cmd_word_uint16": code_uint16,
        "cmd_hex16": code_hex16,

        "cmd_rate_deg_s": cmd_rate,

        "ofc_flag": ofc_flag,
        "ofc_fault_deg": ofc_fault,
        "ofc_amplitude_deg": ofc_amplitude,
        "ofc_frequency_hz": ofc_frequency,

        "gust_flag": gust_flag,
        "high_input_flag": high_input_flag,
        "pilot_activity_index": pilot_activity

    })

    donnees.to_csv(nom_fichier, index=False)

    print(f"Fichier créé : {nom_fichier}")



