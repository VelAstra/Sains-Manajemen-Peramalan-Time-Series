# Tugas Individu: Peramalan Time Series (Sains Manajemen)

**Penyusun:** Rayhan Haldi Hermawan (`24/545406/PA/23176`)  
**Kelas:** KOMCS, S1 Ilmu Komputer, FMIPA Universitas Gadjah Mada  
**Dosen Pengampu:** Rifki Afina Putri, S.T., M.S., Ph.D.

---

## Ringkasan Tugas
Tugas ini membandingkan metode peramalan statistik klasik, Box-Jenkins SARIMA, dan *soft computing* (PyTorch MLP-Res dan GRU) pada data penjualan ritel bulanan **U.S. Census Bureau Monthly Retail Trade Survey (MRTS)** untuk kategori **Building Material and Garden Equipment and Supplies Dealers (NAICS 444)** periode **Januari 2010 hingga Agustus 2026** (200 observasi). Seluruh model dievaluasi pada pembagian kronologis 80% data latih (`2010-01` s.d. `2023-04`) dan 20% data uji (`2023-05` s.d. `2026-08`).

### Hasil pada Data Uji (40 Bulan)
| Peringkat | Metode | Keluarga | MAE ($ Juta) | RMSE ($ Juta) | MAPE (%) |
| :---: | :--- | :--- | :---: | :---: | :---: |
| 1 | `SARIMA(2,1,1)(1,1,1)[12]` | ARIMA/SARIMA | 1.374,0 | 1.598,6 | **3,21%** |
| 2 | `Log-SARIMA(2,1,1)(1,1,1)[12]` | ARIMA/SARIMA | 2.336,2 | 2.876,2 | 5,42% |
| 3 | `MLP-Res (w=24, Mean 3 Run)` | Soft Computing | 2.344,6 | 2.819,6 | 5,52% |
| 4 | `Holt-Winters (Multiplikatif)` | Klasik | 2.578,4 | 2.988,9 | 5,97% |
| 5 | `Holt-Winters (Aditif)` | Klasik | 2.685,3 | 3.147,6 | 6,54% |
| 6 | `GRU-48 (w=24, Mean 3 Run)` | Soft Computing | 3.360,4 | 4.114,8 | 8,15% |
| 7 | `Moving Average (n=3)` | Klasik | 4.125,5 | 5.064,2 | 9,87% |
| 8 | `Regresi Tren Linear` | Klasik | 4.175,0 | 5.270,0 | 10,25% |
| 9 | `Simple Exp. Smoothing` | Klasik | 4.122,9 | 5.277,7 | 10,35% |
| 10 | `Naive Forecast` | Klasik (Baseline) | 4.122,9 | 5.277,7 | 10,35% |
| 11 | `Holt Trend-Adjusted` | Klasik | 6.317,9 | 7.791,4 | 15,96% |

---

## Struktur Berkas
```text
Sains-Manajemen-Peramalan-Time-Series/
├── README.md
├── requirements.txt
├── Tugas_Peramalan_Time_Series.ipynb
├── Laporan_24545406PA23176_Rayhan_Haldi_Hermawan.docx
├── Laporan_24545406PA23176_Rayhan_Haldi_Hermawan.pdf
├── data/
│   ├── download_data.py
│   └── us_building_materials_retail_sales_2010_2026.csv
└── figures/
    ├── fig1_eda_timeseries_components.png
    ├── fig2_decomposition_comparison.png
    ├── fig3_stationarity_acf_pacf.png
    ├── fig4_train_test_split.png
    ├── fig5a_classical_forecasts.png
    ├── fig5b_sarima_diagnostics.png
    ├── fig5c_sarima_forecasts.png
    ├── fig6_soft_computing_loss_and_forecasts.png
    ├── fig7_best_models_comparison.png
    └── results_summary.json
```

## Cara Menjalankan Ulang
```powershell
git clone https://github.com/VelAstra/Sains-Manajemen-Peramalan-Time-Series.git
cd Sains-Manajemen-Peramalan-Time-Series
python -m venv .venv
.venv\Scripts\pip install -r requirements.txt
.venv\Scripts\python data/download_data.py
.venv\Scripts\jupyter nbconvert --to notebook --execute --inplace Tugas_Peramalan_Time_Series.ipynb
```

## Sumber Data
- Portal U.S. Census Bureau MRTS: https://www.census.gov/retail/index.html
- Berkas data langsung: https://www.census.gov/retail/mrts/www/mrtssales92-present.xls
