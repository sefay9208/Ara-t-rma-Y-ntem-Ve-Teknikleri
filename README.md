# kahve-kafein-uyku-stres-analizi
# Günlük Kahve ve Kafein Tüketiminin Uyku Süresi ve Stres Düzeyi Üzerindeki Etkisinin İncelenmesi

## 1. Proje Hakkında

Bu proje, günlük kahve ve kafein tüketiminin bireylerin uyku süresi ve stres düzeyi üzerindeki etkisini nicel araştırma yöntemleriyle incelemektedir.

Araştırma kapsamında 10.000 gözlemden oluşan açık veri seti kullanılarak istatistiksel veri analizi yapılmıştır. Katılımcıların günlük kahve tüketim miktarları ile uyku süreleri arasındaki ilişki ve farklı stres düzeylerine göre günlük kafein alımları karşılaştırılmıştır.

Çalışmada iki temel araştırma hipotezi test edilmiştir:

- H1: Günlük kahve tüketimi arttıkça uyku süresi istatistiksel olarak anlamlı düzeyde azalmaktadır.
- H2: Bireylerin stres düzeylerine göre günlük kafein alımı istatistiksel olarak anlamlı farklılık göstermektedir.

## 2. Kullanılan Teknolojiler

Projede aşağıdaki araç ve kütüphanelerden yararlanılmıştır:

| Teknoloji | Kullanım Amacı |
|---|---|
| Python | Veri analizi ve programlama |
| Pandas | Veri okuma, düzenleme ve filtreleme |
| SciPy | İstatistiksel hipotez testleri (Pearson, Spearman, Kruskal-Wallis) |
| Matplotlib & Seaborn | Grafik ve görselleştirme oluşturma |
| Pytest | Otomatik yazılım testleri |
| GitHub Actions | Sürekli entegrasyon (CI/CD) ve otomatik test yürütme |
| Google Colab | Bulut ortamında kod çalıştırma |
| Overleaf (LaTeX) | IEEE formatında akademik makale raporlama |
| Git ve GitHub | Sürüm kontrolü ve proje paylaşımı |

## 3. Proje Klasör Yapısı

```text
kahve-kafein-uyku-stres-analizi/
│
├── .github/
│   └── workflows/
│       └── test.yml
│
├── data/
│   └── synthetic_coffee_health_10000.csv
│
├── tests/
│   └── test_analiz.py
│
├── requirements.txt
└── README.md


