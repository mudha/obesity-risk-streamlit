# Obesity Risk Checker (Streamlit)

Aplikasi mini health app untuk:
- Menghitung BMI
- Menentukan kategori BMI (WHO)
- Mengestimasi risiko kesehatan sederhana (Low/Medium/High)
- Memberikan rekomendasi olahraga dan pola makan singkat

## Fitur
- Input:
  - Jenis kelamin
  - Umur
  - Tinggi badan (cm)
  - Berat badan (kg)
  - Aktivitas fisik (Rendah/Sedang/Tinggi)
- Output:
  - Nilai BMI
  - Kategori WHO: Underweight/Normal/Overweight/Obese
  - Estimasi risiko
  - Penjelasan dan rekomendasi
- UI modern:
  - Layout kolom
  - Badge warna status
  - Grafik posisi BMI

## Struktur Project
- app.py
- requirements.txt
- README.md

## Jalankan Lokal
1. Pastikan Python 3.9+ terpasang
2. Install dependency:
   ```bash
   pip install -r requirements.txt
   ```
3. Jalankan app:
   ```bash
   streamlit run app.py
   ```
4. Buka URL lokal yang muncul (biasanya http://localhost:8501)

## Deploy ke Streamlit Community Cloud

### 1) Upload ke GitHub
1. Buat repository baru di GitHub, misalnya: `obesity-risk-streamlit`
2. Upload 3 file ini ke root repo:
   - app.py
   - requirements.txt
   - README.md
3. Commit & push ke branch utama (`main`)

Contoh command:
```bash
git init
git add .
git commit -m "Initial obesity risk checker app"
git branch -M main
git remote add origin https://github.com/USERNAME/obesity-risk-streamlit.git
git push -u origin main
```

### 2) Connect ke Streamlit Cloud
1. Buka: https://share.streamlit.io
2. Login pakai akun GitHub
3. Klik **New app**
4. Pilih repository: `USERNAME/obesity-risk-streamlit`
5. Branch: `main`
6. Main file path: `app.py`

### 3) Deploy sampai dapat link publik
1. Klik **Deploy**
2. Tunggu proses build selesai
3. Jika sukses, akan muncul link publik aplikasi
4. Setiap push update ke GitHub, app bisa auto-redeploy

## Catatan
Aplikasi ini untuk edukasi awal, bukan diagnosis medis profesional.
