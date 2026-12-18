# ☕ Günlük Kahve ve Kafein Tüketiminin Uyku Süresi ve Stres Düzeyi Üzerindeki Etkisi

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Pytest](https://img.shields.io/badge/Tests-5%20Passed-2EA44F?logo=pytest&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/CI%2FCD-GitHub%20Actions-2088FF?logo=github-actions&logoColor=white)
![LaTeX](https://img.shields.io/badge/Report-IEEE%20LaTeX-008080?logo=latex&logoColor=white)

Bu depo, **Marmara Üniversitesi Teknik Bilimler Meslek Yüksekokulu – Bilgisayar Programcılığı** *Araştırma Yöntem ve Teknikleri* dersi final projesi kapsamında hazırlanmıştır.

Proje; **10.000 gözlemden** oluşan Kaggle veri seti üzerinde nicel veri analizi, istatistiksel hipotez testleri (Pearson, Spearman, Kruskal-Wallis), **UML sistem modellemesi** ve **Pytest + GitHub Actions** tabanlı otomatik test (CI/CD) süreçlerini içerir.

---

## 🎯 Araştırma Hipotezleri ve Sonuç Özeti

| Hipotez | İfade | Uygulanan Test | İstatistiksel Sonuç | Karar |
|---|---|---|---|---|
| **$H_1$** | Günlük kahve tüketimi arttıkça uyku süresi azalır. | Pearson & Spearman Korelasyonu | Negatif korelasyon ($p < 0.001$) | ✅ **Desteklendi** |
| **$H_2$** | Stres düzeylerine göre günlük kafein alımı farklılık gösterir. | Kruskal-Wallis Testi | Gruplar arası anlamlı fark ($p < 0.001$) | ✅ **Desteklendi** |

---

## 📊 Veri Analizi ve Görselleştirme

Korelasyon matrisi, kahve tüketimi–uyku süresi dağılımı ve stres düzeyine göre kafein tüketim kutu grafiği aşağıda sunulmuştur:

<p align="center">
  <img src="images/analiz_grafikleri.png" alt="Analiz Grafikleri" width="85%">
</p>

---

## 📐 Sistem Tasarımı (UML Diyagramları)

| Kullanım Senaryosu (Use Case) | Sınıf Diyagramı (Class) |
| :---: | :---: |
| <img src="images/use_case.png" alt="Use Case Diyagramı" width="100%"> | <img src="images/class.png" alt="Class Diyagramı" width="100%"> |

### Aktivite Diyagramı (Activity)
<p align="center">
  <img src="images/activity.png" alt="Aktivite Diyagramı" width="55%">
</p>

---

## 📂 Proje Klasör Yapısı

```text
├── .github/workflows/
│   └── test.yml                  # GitHub Actions CI/CD iş akışı
├── data/
│   └── synthetic_coffee_health_10000.csv
├── images/                       # Makale ve README görselleri (UML, grafikler, test çıktıları)
├── tests/
│   └── test_analiz.py            # 5 adet Pytest test senaryosu
├── README.md
└── requirements.txt
