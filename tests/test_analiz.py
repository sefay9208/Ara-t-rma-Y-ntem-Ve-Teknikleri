import os
import pandas as pd
from scipy import stats

CSV_YOLU = os.path.join("data", "synthetic_coffee_health_10000.csv")


def test_veri_seti_mevcut():
    """CSV dosyasının data klasöründe olduğunu doğrular."""
    assert os.path.exists(CSV_YOLU), "Veri seti data/ klasöründe bulunamadı!"


def test_satir_ve_sutun_yapisi():
    """Veri setinin 10.000 satır ve gerekli sütunlara sahip olduğunu doğrular."""
    df = pd.read_csv(CSV_YOLU)
    assert len(df) == 10000, f"Beklenen 10000 satır, bulunan: {len(df)}"
    for sutun in ["Coffee_Intake", "Caffeine_mg", "Sleep_Hours", "Stress_Level"]:
        assert sutun in df.columns, f"Eksik sütun: {sutun}"


def test_h1_korelasyon_anlamliligi():
    """H1: Kahve tüketimi ile uyku süresi arasındaki negatif ilişkiyi test eder."""
    df = pd.read_csv(CSV_YOLU)
    r, p = stats.pearsonr(df["Coffee_Intake"], df["Sleep_Hours"])
    assert r < 0, "Beklenen negatif korelasyon bulunamadı!"
    assert p < 0.05, f"İlişki istatistiksel olarak anlamlı değil (p={p})"


def test_h2_stres_kafein_farki():
    """H2: Stres düzeylerine göre kafein tüketim farkını (Kruskal-Wallis) test eder."""
    df = pd.read_csv(CSV_YOLU)
    gruplar = [
        grup["Caffeine_mg"].dropna().values
        for _, grup in df.groupby("Stress_Level")
    ]
    h_stat, p = stats.kruskal(*gruplar)
    assert h_stat > 0
    assert p < 0.05, f"Gruplar arası anlamlı fark bulunamadı (p={p})"
def test_sinir_deger_ve_eksik_veri():
    """Sınır değer kontrolü: Uyku süresi ve kahve tüketimi geçerli aralıklarda olmalı."""
    df = pd.read_csv(CSV_YOLU)
    assert df["Sleep_Hours"].notna().all(), "Sleep_Hours sütununda eksik değer var!"
    assert (df["Sleep_Hours"] > 0).all() and (df["Sleep_Hours"] <= 24).all(), (
        "Sleep_Hours değerleri 0-24 saat aralığı dışında!"
    )
    assert (df["Coffee_Intake"] >= 0).all(), "Coffee_Intake negatif değer içeremez!"
