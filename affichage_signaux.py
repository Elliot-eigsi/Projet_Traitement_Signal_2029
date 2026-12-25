
import pandas as pd
import matplotlib.pyplot as plt

# ==================================================
# 1. LECTURE DES FICHIERS CSV
# ==================================================

df_normal = pd.read_csv("signal_sans_panne.csv")
df_panne = pd.read_csv("signal_avec_panne.csv")


# ==================================================
# 2. AFFICHAGE DES DEUX SIGNAUX
# ==================================================

plt.figure(figsize=(14, 6))

plt.plot(
    df_normal["time_s"],
    df_normal["cmd_faulty_deg"],
    label="Signal sans panne"
)

plt.plot(
    df_panne["time_s"],
    df_panne["cmd_faulty_deg"],
    label="Signal avec panne",
    alpha=0.8
)

plt.xlabel("Temps (s)")
plt.ylabel("Position du vérin (degrés)")
plt.title("Comparaison des signaux avec et sans panne OFC")

plt.legend()
plt.grid()
plt.tight_layout()

plt.show()


# ==================================================
# 3. ZOOM SUR LA PREMIERE PANNE
# ==================================================

plt.figure(figsize=(14, 6))

plt.plot(
    df_normal["time_s"],
    df_normal["cmd_faulty_deg"],
    label="Signal sans panne"
)

plt.plot(
    df_panne["time_s"],
    df_panne["cmd_faulty_deg"],
    label="Signal avec panne"
)

plt.xlabel("Temps (s)")
plt.ylabel("Position du vérin (degrés)")
plt.title("Zoom sur l'apparition de la panne OFC")

plt.xlim(90, 100)

plt.legend()
plt.grid()
plt.tight_layout()

plt.show()