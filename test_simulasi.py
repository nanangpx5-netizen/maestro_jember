import pandas as pd
from maestro_ultimate import maestro_ultimate_process
import os

# Create dummy CSV
data = {
    'kegiatan_usaha': ['Jual beras KBLI: 47112', 'Ternak ayam [01421]', 'Toko kelontong 47112', 'Ojek pangkalan'],
    'omzet': [10000000, 3000000000, 20000000000, 0],
    'aset': [5000000, 2000000000, 6000000000, 0]
}
df = pd.DataFrame(data)
df.to_csv('maestro_direktori_usaha_test.csv', index=False)

# Run processor
maestro_ultimate_process('maestro_direktori_usaha_test.csv')

# Verify results
res = pd.read_csv('MAESTRO_FINAL_RESULTS/final_maestro_maestro_direktori_usaha_test.csv')
print("--- TEST RESULTS ---")
for i, row in res.iterrows():
    print(f"[{i+1}] {row['kegiatan_usaha']} -> KBLI: {row['kbli_5_digit']}")
    print(f"    Status: {row['status_klasifikasi']} | Skala: {row['skala_usaha']}")
    print(f"    Seksi: {row['seksi_kbli']} | Usaha: {row['status_usaha']}")
    print()

os.remove('maestro_direktori_usaha_test.csv')
os.remove('MAESTRO_FINAL_RESULTS/final_maestro_maestro_direktori_usaha_test.csv')
