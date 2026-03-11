data_klinik = {
    "nama_klinik": "Klinik Informatika Sehat",
    "rekam_medis": [
        {"id": 1, "bpm": 70},
        {"id": 2, "bpm": 110},
        {"id": 3, "bpm": 65},
        {"id": 4, "bpm": 120},
        {"id": 5, "bpm": 80},
        {"id": 6, "bpm": 140},
        {"id": 7, "bpm": 75}, 
    ]
}


print(data_klinik["nama_klinik"])

for pasien in data_klinik["rekam_medis"]:
    print("iD:", pasien["id"], "BPM:", pasien["bpm"])

print() #memberi jarak 1 baris

for pasien in data_klinik["rekam_medis"]:
    if pasien["bpm"] > 100:
        print("Pasien ID", pasien["id"], "memiliki BPM tinggi", pasien["bpm"])