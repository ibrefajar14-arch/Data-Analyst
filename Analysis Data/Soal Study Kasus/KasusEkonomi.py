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
print("P-value:", p_value)

# interpretasi hasil
alpha = 0.05

if p_value < alpha:
    print("KESIMPULAN: Hipotesis DITERIMA")
    print("GDP dipengaruho oleh Literacy Rate")
else:
    print("KESIMPULAN: Hipotesis DITOLAK")
    print("GDP tidak dipengaruhi oleh Literacy Rate")

# ======================================================
# 7. REGRESSION ANALYSIS
# ======================================================

# regression untuk membuktikan hubungan matematis

# variabel independen (x)
x = df["Literacy (%)"]

# variabel dipenden (Y)
y - df["GDP ($ per capita)"]

# tambahkan konstanta
X = sm.add_constant(x)

# buat model regression
model = sm.OLS(y,x).fit()

# tampilkan hasil regression
print("\n=== REGRESSION RESULT ===")
print(model.summary())

# =======================================================
# 8. VISUALISASI REGRESSION LINE
# =======================================================

plt.figure(figsize=(8,6))

sns.regplot(
    x="Literacy (%)",
    y="GDP ($ per capita)",
    data=df,
    line_kws={"color": "red"}
)
plt.title("Regression: Literacy Rate vs GDP")
plt.xlabel("Literacy Rte (%)")
plt.ylabel("GDP per capita")

plt.show()

# =========================================================
# 9. INTERPRETASI OTOMATIS
# =========================================================

print("\n=== FINAL INTERPRETATION ===")

print("Correlation:", round(corr, 3))

if corr > 0.7:
    print("Hubungan KUAT")
elif corr > 0.4:
    print("Hubungan SEDANG")
else:
    print("Hubungan Lemah")

print("\nArtinya:")
print("Semakin tinggi literacy rate, semakin tinggi GDP suatu negara.")
