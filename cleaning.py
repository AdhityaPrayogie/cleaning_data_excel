import csv
import os
from tkinter import Tk, filedialog

# Popup pilih file input
root = Tk()
root.withdraw()

print("Pilih file CSV yang mau di-clean...")
input_path = filedialog.askopenfilename(
    title="Pilih file CSV",
    filetypes=[("CSV files", "*.csv"), ("All files", "*.*")]
)

if not input_path:
    print("Tidak ada file dipilih, program berhenti.")
    exit()

# Otomatis buat nama output di folder yang sama
folder = os.path.dirname(input_path)
filename = os.path.basename(input_path).replace('.csv', '_clean.csv')
output_path = os.path.join(folder, filename)

# Hitung total baris dulu untuk progress
print("Menghitung total baris...")
with open(input_path, 'r', encoding='utf-8') as f:
    total_rows = sum(1 for _ in f)

file_size = os.path.getsize(input_path)
row_count = 0

print(f"Memproses: {os.path.basename(input_path)} ({file_size / 1024 / 1024:.1f} MB)...")

with open(input_path, 'r', encoding='utf-8') as fin, \
     open(output_path, 'w', encoding='utf-8', newline='') as fout:

    reader = csv.reader(fin)
    writer = csv.writer(fout)

    for row in reader:
        cleaned = [field.replace('\n', ' ').replace('\r', ' ') for field in row]
        writer.writerow(cleaned)

        row_count += 1

        if row_count % 10000 == 0:
            pct = row_count / total_rows * 100
            print(f"  Progress: {pct:.1f}% ({row_count:,} baris)")

print(f"\nSelesai! {row_count:,} baris diproses.")
print(f"File tersimpan: {output_path}")
input("\nTekan Enter untuk keluar...")