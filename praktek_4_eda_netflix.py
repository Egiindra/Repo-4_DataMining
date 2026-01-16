import pandas as pd
import matplotlib.pyplot as plt

# --- PRAKTEK EDA (Exploratory Data Analysis) ---
# Kasus: Cuma pengen kepo sama data Netflix. Gak ada AI/Prediksi dulu.

# 1. BACA DATA
df = pd.read_csv("Netflix TV Shows and Movies.csv")

# 2. CEK DATA UMUM
print("--- Info Dataset ---")
# .info() penting buat tau ada kolom apa aja dan ada data kosong gak
df.info() 

print("\n--- Statistik Angka ---")
# .describe() langsung ngitungin rata-rata, min, max semua kolom angka
print(df.describe())

# 3. ANALISIS: Banyakan Film atau Serial?
jumlah_tipe = df['type'].value_counts()
print("\nJumlah per Tipe:")
print(jumlah_tipe)

# Gambar Grafik Batang
plt.figure(figsize=(6, 4))
jumlah_tipe.plot(kind='bar', color=['red', 'black'])
plt.title("Jumlah Film vs TV Show di Netflix")
plt.xlabel("Tipe")
plt.ylabel("Jumlah Judul")
plt.show()

# 4. ANALISIS: Sebaran Rating
# Apakah film Netflix bagus-bagus? Kita liat histogram skor IMDB
plt.figure(figsize=(8, 5))
df['imdb_score'].hist(bins=20, color='orange', edgecolor='black')
plt.title("Sebaran Skor IMDB")
plt.xlabel("Skor (0-10)")
plt.ylabel("Banyaknya Film")
plt.show()