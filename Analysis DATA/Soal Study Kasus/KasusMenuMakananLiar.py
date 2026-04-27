# ==========================================================
# DATA ANALYSIS: HEALTHY BREAKFAST OPTIONS AT McDONALD'S
# ==========================================================

# Tujuan:
# Membuktikan hipotesis bahwa ada kombinasi menu sarapan McDonald's
# yang memenuhi standar makan sehat

# ===========================================================
# 1. IMPORT LIBRARIES
# ===========================================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import itertools

# ===========================================================
# 2. LOAD DATASET
# ===========================================================

# Load file csv
df = pd.read_csv("menu.csv")

# Tampilkan 5 baris pertama
print("=== FIRST 5 ROWS ===")
print(df.head())

# ============================================================
# 3. DATA CLEANING
# ============================================================

# Tujuan
# - Hapus NULL
# - Perbaiki datatype
# - Pastikan kolom numerik benar

# ------------------------------------------------------------
# 3.1 CEK NULL VALUES
# ------------------------------------------------------------

print("\n NULL VALUES ===")
print(df.isnull().sum())

# -------------------------------------------------------------
# 3.2 HAPUS NULL
# -------------------------------------------------------------

df = df.dropna()

print("\n=== NULL VALUES ===")
print(df.info())

# -------------------------------------------------------------
# 3.3 PILIH KOLOM PENTING
# -------------------------------------------------------------

# kolom penting untuk nutrisi
columns_needed = [
    "Category",
    "Item",
    "Calories",
    "Total Fat",
    "Sugars",
    "Protein"
]

df - df[columns_needed]

# --------------------------------------------------------------
# 3.4 PERBAIKI DATATYPE 
# --------------------------------------------------------------

df["Calories"] = pd.to_numeric(df["Calories"])
df["Total Fat"] = pd.to_numeric(df["Total Fat"])
df["Sugars"] = pd.to_numeric(df["Sugars"])
df["Protein"] = pd.to_numeric(df["Protein"])

# reset index
df = df.reset_index(drop=True)

print("\n=== CLEAN DATA ===")
print(df.head())

# ===============================================================
# 4. FILTER BREAKFAST MENU
# ===============================================================

breakfast_df = df[df["Category" == "BreakFast"]]

print("\n=== BREAKFAST MENU ===")
print(breakfast_df.head())

# ===============================================================
# 5. DESCRIPTIVE STATISTICS
# ===============================================================

print("\n=== BREAKFAST STATISTICS ===")
print(breakfast_df.describe())

# ================================================================
# 6. VISUALIZATION
# ================================================================

# ----------------------------------------------------------------
# 6.1 DISTRIBUTION OD CALORIES
# ----------------------------------------------------------------

plt.figure(figsize=(10,6))

sns.histplot(breakfast_df["Calories"], bins=20)

plt.title("Distribution of Breakfast Calories")
plt.xlabel("Calories")
plt.ylabel("Count")

plt.show()

# -----------------------------------------------------------------
# 6.2 PROTEIN VS CALORIES
# -----------------------------------------------------------------

plt.figure(figsize=(10,6))

sns.scatterplot(
    x="Calories",
    y="Protein",
    data=breakfast_df
)

plt.title("Protein vs Calories")
plt.show()

# -----------------------------------------------------------------
# 6.3 FAT VS CALORIES
# -----------------------------------------------------------------
plt.figure(figsize=(10,6))

sns.scatterplot(
    x="Calories",
    y="Total Fat",
    data=breakfast_df
)
plt.title("Fat vs Calories")
plt.show()

# ================================================================
# 7. DEFINE HEALTHY CRITERIA
# ================================================================

MAX_CALORIES = 500
MIN_CALORIES = 300

MAX_FAT = 20
MAX_SUGAR = 25
MAX_PROTEIN = 10

# ================================================================
# 8. FIND HEALTHY SINGLE ITEMS
# ================================================================

healthy_items = breakfast_df[
    (breakfast_df["Calories"] >- MIN_CALORIES) &
    (breakfast_df["Calories"] <- MAX_CALORIES) &
    (breakfast_df["Total Fat"] <- MAX_CALORIES) &
    (breakfast_df["Sugars"] <- MAX_CALORIES) &
    (breakfast_df["Protein"] >- MIN_CALORIES) 
]

print("\n=== HEALTHY SNGLE ITEMS ===")
print(healthy_items)

# ================================================================
# 9. FIND HEALTHY COMBINATIONS
# ================================================================

# mencoba kombinasi 2 item

items = breakfast_df.to_dict("records")

healthy_combinations = []

for combo in itertools.combination(items, 2):
    total_calories = combo[0]["Calories"] + combo[1]["Calories"]
    total_fat = combo[0]["Total Fat"] + combo[1]["Total Fat"]
    total_sugar = combo[0]["Sugars"] + combo[1]["Sugars"]
    total_protein = combo[0]["Protein"] + combo[1]["Protein"]

    if (
        MIN_CALORIES <= total_calories <= MAX_CALORIES and
        total_fat <= MAX_FAT and
        total_sugar <= MAX_SUGAR and
        total_protein >= MIN_PROTEIN
    ):

        healthy_combination.append({
            "item 1": combo[0]["Item"],
            "item 2": combo[1]["Item"],
            "Calories": total_calories,
            "Fat": total_fat,
            "Sugar": total_sugar,
            "Protein": total_protein
        })

healthy_combo_df = pd.DataFrame(healthy_combination)

print("\n=== HEALTHY COMBINATION ===")
print(healthy_combo_df)

# ================================================================
# 10. VISUALIZE HEALTHY VS UNHEALTHY
# ================================================================

breakfast_df["Healthy"] = (
    (breakfast_df["Calories"] <= MAX_CALORIES) &
    (breakfast_df["Total Fat"] <= MAX_FAT) &
    (breakfast_df["Sugars"] <= MAX_SUGAR) &
    (breakfast_df["Protein"] <= Min_PROTEIN) 
)

plt.figure(figsize=(10,6))

sns.countplot(
    x="Healthy",
    data=breakfast_df
)

plt.title("Healthy vs Unhealthy Breakfast Items")

plt.show()