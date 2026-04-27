import pandas as pd                 # untuk membaca dan memproses data
import numpy as np                  # untuk operasi numerik
import matplotlib.pyplot as plt     # untuk visualisasi grafik
import seaborn as sns               # visualisasi lebih numerik
from scipy.stats import pearsonr    # untuk uji korelasi statistik
import statsmodels.api as sm        # untuk regression analysis

# ===================================================
# 2. LOAD DATASET
# ===================================================

# membaca file CSV
df = pd.read_csv("countries of the world.csv")

# menampilkan 5 data pertama
print("=== 5 ROWS ===")
print(df.head())

# melihat struktur data
print("\n=== DATA INFO BEFORE CLEANING ===")
print(df.info())

# ====================================================
# 3. DATA CLEANING
# ====================================================

# Tujuan
# - hapus NULL
# - perbaiki datatype
# - memastikan GOP dan Literacy berupa angka

# ----------------------------------------------------
# 3.1 CEK MISSING VALUES
# ----------------------------------------------------

print("\n=== MISSING VALUES ===")
print(df.isnull().sum())

# ----------------------------------------------------
# 3.2 HAPUS DATA YANG NULL
# ----------------------------------------------------

# hanya fokus pada kolom penting untuk hipotesis
df = df.dropna(subset=["GDP ($ per capita)", "Literacy (%)"])

print("\n=== DATA AFTER REMOVING NULL ===")
print(df.info())

# ----------------------------------------------------
# 3.3 PERBAIKI DATA TYPE
# ----------------------------------------------------

# beberapa dataset memiliki koma atau string
# ubah ke float

df["GDP ($ per capita)"] = (
    df["GDP ($ per capita)"]
    .astype(str)
    .str.replace(",", "")
    .astype(float)
)
df["Literacy (%)"] = (
    df["Literacy (%)"]
    .astype(str)
    .str.replace(",", "")
    .astype(float)
)

# -----------------------------------------------------
# 3.4 RESET INDEX
# -----------------------------------------------------

df = df.reset_index(drop=True)

# cek hasil cleaning
print("\n=== DATA INFO AFTER CLEANING ===")
print(df.info())

# =====================================================
# 4. DESCRIPTIVE STATISTICS
# =====================================================

print("\n=== DESCRIPTIVE STATISTICS ===")
print(df[["GDP ($ per capita)", "Literacy (%)"]].describe())

# =====================================================
# 5. DATA VISUALIZATION (SCATTER PLOT)
# =====================================================

# tujuan:
# melihat hubungan GDP dan Literacy

plt.figure(figsize=(8,6))

sns.scatterplot(
    x="Literacy (%)",
    y="GDP ($ per capita)",
    data=df
)

plt.title("Relationship Between Literacy Rate and GDP")
plt.xlabel("Literacy Rate (%)")
plt.ylabel("GDP per capita")

plt.show()

# =====================================================
# 6. HYPOTHESIS TEST (PEARSON CORRELATION)
# =====================================================

# Hipotesis:
# H0: Tidak ada hubungan GDP dan Literacy
# H1: Ada hubungan GDP dan Literacy

corr, p_value = pearsonr(
    df["Literacy (%)"],
    df["GDP ($ per capita)"]
)

print("\n=== CORRELATION TEST ===")

print("Correlation coefficient", corr)