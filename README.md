# ☕ Günlük Kahve ve Kafein Tüketiminin Uyku Süresi ve Stres Düzeyi Üzerindeki Etkisi

Bu depo, **Marmara Üniversitesi Teknik Bilimler Meslek Yüksekokulu – Bilgisayar Programcılığı** *Araştırma Yöntem ve Teknikleri* dersi final projesi kapsamında geliştirilmiştir.

Proje; **10.000 gözlemden** oluşan veri seti üzerinde nicel veri analizi, istatistiksel hipotez testleri ve **Pytest + GitHub Actions** tabanlı otomatik test (CI/CD) süreçlerini içerir.

---

## 🎯 Araştırma Hipotezleri

* **$H_1$:** Günlük kahve tüketimi arttıkça uyku süresi istatistiksel olarak anlamlı düzeyde azalmaktadır. *(Desteklendi, $p < 0.001$)*
* **$H_2$:** Bireylerin stres düzeylerine göre günlük kafein alımı istatistiksel olarak anlamlı farklılık göstermektedir. *(Desteklendi, $p < 0.001$)*

---

## 🛠️ Kullanılan Teknolojiler ve Yöntemler

* **Programlama Dili:** Python
* **Veri Analizi & Görselleştirme:** `pandas`, `scipy`, `matplotlib`, `seaborn` (Google Colab)
* **İstatistiksel Testler:** Pearson Korelasyonu, Spearman Korelasyonu, Kruskal-Wallis Testi
* **Yazılım Test Otomasyonu:** `pytest` & **GitHub Actions (CI/CD)**
* **Sistem Modelleme:** UML Diyagramları (Use Case, Activity, Class)
* **Raporlama:** IEEE Konferans Formatı (Overleaf / LaTeX)

---

## 📂 Proje Klasör Yapısı

```text
├── .github/workflows/
│   └── test.yml                  # GitHub Actions CI/CD iş akışı
├── data/
│   └── synthetic_coffee_health_10000.csv
├── tests/
│   └── test_analiz.py            # 5 adet Pytest test senaryosu
├── README.md
└── requirements.txt
