
import pandas as pd

# Lecture des fichiers CSV
df_normal = pd.read_csv("signal_sans_panne.csv")
df_panne = pd.read_csv("signal_avec_panne.csv")

# Vérification du signal sans panne
print("=== SIGNAL SANS PANNE ===")
print("Nombre d'échantillons :", len(df_normal))
print("Nombre de colonnes :", len(df_normal.columns))
print("Colonnes :", list(df_normal.columns))

# Vérification du signal avec panne
print("\n=== SIGNAL AVEC PANNE ===")
print("Nombre d'échantillons :", len(df_panne))
print("Nombre de colonnes :", len(df_panne.columns))
print("Colonnes :", list(df_panne.columns))

# Vérification des pannes
print("\n=== INFORMATIONS SUR LES PANNES ===")
print("Nombre d'échantillons avec panne :",
      df_panne["ofc_flag"].sum())

print("Début des pannes :")
print(df_panne[df_panne["ofc_flag"] == 1]["time_s"].min())

print("Fin des pannes :")
print(df_panne[df_panne["ofc_flag"] == 1]["time_s"].max())
