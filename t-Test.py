# Nama : Andreyano Setiawan
# NIM : 2430105030007
# Mata Kuliah : Statistika

import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

plt.style.use('ggplot')

# =========================================================
# 1. ONE SAMPLE T-TEST
# Menguji apakah rata-rata nilai mahasiswa berbeda dari 85
# =========================================================

nilai_mahasiswa = [
    78, 82, 85, 88, 90, 79, 84, 87, 91, 83,
    80, 86, 89, 77, 81, 92, 88, 84, 79, 85,
    87, 90, 82, 78, 86, 88, 91, 80, 83, 89
]

print("="*60)
print("ONE SAMPLE T-TEST")
print("="*60)

rata_rata = np.mean(nilai_mahasiswa)

t_stat, p_value = stats.ttest_1samp(nilai_mahasiswa, 85)

print(f"Rata-rata nilai mahasiswa : {rata_rata:.2f}")
print(f"T-Statistic               : {t_stat:.4f}")
print(f"P-Value                   : {p_value:.4f}")

if p_value < 0.05:
    print("Keputusan : H0 ditolak")
    print("Kesimpulan: Rata-rata nilai berbeda signifikan dari 85")
else:
    print("Keputusan : H0 diterima")
    print("Kesimpulan: Rata-rata nilai tidak berbeda signifikan dari 85")

# Grafik One Sample T-Test
plt.figure(figsize=(14,6))

x = np.arange(1, 31)

plt.bar(x, nilai_mahasiswa)

plt.axhline(y=85, linestyle='--', linewidth=2,
            label='Standar Nilai = 85')

plt.title(
    "Grafik One Sample T-Test\n"
    "Menghitung apakah rata-rata nilai mahasiswa berbeda dari 85",
    fontsize=15,
    fontweight='bold'
)

plt.xlabel("Mahasiswa", fontsize=12)
plt.ylabel("Nilai", fontsize=12)

plt.xticks(x)
plt.ylim(70, 100)

plt.legend()
plt.grid(True)

plt.show()

# =========================================================
# 2. PAIRED T-TEST
# Menguji nilai sebelum dan sesudah belajar UAS
# =========================================================

sebelum = [
    65, 70, 68, 72, 74, 69, 71, 67, 73, 75,
    66, 70, 72, 68, 74, 69, 71, 73, 67, 72,
    70, 68, 71, 74, 69, 73, 72, 66, 70, 71
]

sesudah = [
    75, 80, 78, 82, 84, 79, 81, 77, 83, 85,
    76, 81, 82, 79, 85, 78, 80, 84, 76, 83,
    79, 77, 81, 85, 78, 84, 83, 75, 80, 82
]

print("\n")
print("="*60)
print("PAIRED T-TEST")
print("="*60)

rata_sebelum = np.mean(sebelum)
rata_sesudah = np.mean(sesudah)

t_stat2, p_value2 = stats.ttest_rel(sebelum, sesudah)

print(f"Rata-rata sebelum belajar : {rata_sebelum:.2f}")
print(f"Rata-rata sesudah belajar : {rata_sesudah:.2f}")
print(f"T-Statistic               : {t_stat2:.4f}")
print(f"P-Value                   : {p_value2:.4f}")

if p_value2 < 0.05:
    print("Keputusan : H0 ditolak")
    print("Kesimpulan: Terdapat pengaruh belajar UAS terhadap nilai mahasiswa")
else:
    print("Keputusan : H0 diterima")
    print("Kesimpulan: Tidak terdapat pengaruh belajar UAS terhadap nilai mahasiswa")

# Grafik Paired T-Test
plt.figure(figsize=(15,6))

x2 = np.arange(1, 31)
width = 0.4

plt.bar(x2 - width/2, sebelum, width,
        label='Sebelum Belajar')

plt.bar(x2 + width/2, sesudah, width,
        label='Sesudah Belajar')

plt.title(
    "Grafik Paired T-Test\n"
    "Menghitung perbedaan nilai sebelum dan sesudah belajar UAS",
    fontsize=15,
    fontweight='bold'
)

plt.xlabel("Mahasiswa", fontsize=12)
plt.ylabel("Nilai", fontsize=12)

plt.xticks(x2)
plt.ylim(60, 90)

plt.legend()
plt.grid(True)

plt.show()

# =========================================================
# 3. INDEPENDENT T-TEST
# Menguji perbedaan nilai kelas A dan kelas B
# =========================================================

kelas_a = [
    78, 80, 82, 85, 79, 81, 84, 83, 77, 86,
    88, 80, 79, 82, 85, 81, 83, 84, 78, 80,
    82, 79, 81, 85, 84, 83, 77, 80, 82, 81
]

kelas_b = [
    79, 81, 80, 84, 78, 82, 83, 82, 76, 85,
    87, 81, 78, 83, 84, 80, 82, 85, 79, 81,
    83, 78, 80, 84, 83, 82, 78, 81, 83, 80
]

print("\n")
print("="*60)
print("INDEPENDENT T-TEST")
print("="*60)

rata_a = np.mean(kelas_a)
rata_b = np.mean(kelas_b)

t_stat3, p_value3 = stats.ttest_ind(kelas_a, kelas_b)

print(f"Rata-rata kelas A : {rata_a:.2f}")
print(f"Rata-rata kelas B : {rata_b:.2f}")
print(f"T-Statistic       : {t_stat3:.4f}")
print(f"P-Value           : {p_value3:.4f}")

if p_value3 < 0.05:
    print("Keputusan : H0 ditolak")
    print("Kesimpulan: Terdapat perbedaan signifikan antara kelas A dan kelas B")
else:
    print("Keputusan : H0 diterima")
    print("Kesimpulan: Tidak terdapat perbedaan signifikan antara kelas A dan kelas B")

# Grafik Independent T-Test
plt.figure(figsize=(15,6))

x3 = np.arange(1, 31)
width2 = 0.4

plt.bar(x3 - width2/2, kelas_a, width2,
        label='Kelas A')

plt.bar(x3 + width2/2, kelas_b, width2,
        label='Kelas B')

plt.title(
    "Grafik Independent T-Test\n"
    "Menghitung perbedaan rata-rata nilai antara Kelas A dan Kelas B",
    fontsize=15,
    fontweight='bold'
)

plt.xlabel("Mahasiswa", fontsize=12)
plt.ylabel("Nilai", fontsize=12)

plt.xticks(x3)
plt.ylim(70, 95)

plt.legend()
plt.grid(True)

plt.show()

print("\n")
print("="*60)
print("PROGRAM SELESAI")
print("="*60)