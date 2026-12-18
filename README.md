# kahve-kafein-uyku-stres-analizi
# Günlük Kahve ve Kafein Tüketiminin Uyku Süresi ve Stres Düzeyi Üzerindeki Etkisinin İncelenmesi

## 1. Proje Hakkında

Bu proje, günlük kahve ve kafein tüketiminin bireylerin uyku süresi ve stres düzeyi üzerindeki etkisini 10.000 gözlemden oluşan veri seti üzerinde nicel araştırma yöntemleriyle incelemektedir.

Araştırma kapsamında Kaggle platformundan alınan açık veri seti kullanılarak Google Colab ortamında istatistiksel veri analizi yapılmıştır. Katılımcıların günlük kahve tüketim miktarları ile uyku süreleri arasındaki ilişki ve farklı stres düzeylerine göre günlük kafein alımları karşılaştırılmıştır.

Çalışmada iki temel araştırma hipotezi test edilmiştir:

- **H1:** Günlük kahve tüketimi arttıkça uyku süresi istatistiksel olarak anlamlı düzeyde azalmaktadır.
- **H2:** Bireylerin stres düzeylerine göre günlük kafein alımı istatistiksel olarak anlamlı farklılık göstermektedir.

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
| Google Colab | Bulut ortamında tekrarlanabilir kod çalıştırma |
| Overleaf (LaTeX) | IEEE konferans formatında akademik makale raporlama |
| Git ve GitHub | Sürüm kontrolü ve proje paylaşımı |

## 3. Proje Klasör Yapısı

    kahve-kafein-uyku-stres-analizi/
    ├── .github/workflows/test.yml
    ├── data/synthetic_coffee_health_10000.csv
    ├── images/
    │   ├── activity.png
    │   ├── analiz_grafikleri.png
    │   ├── class.png
    │   ├── github_actions.png
    │   ├── pytest_cikti.png
    │   └── use_case.png
    ├── tests/test_analiz.py
    ├── requirements.txt
    └── README.md

## 4. Veri Seti

Araştırmada Kaggle platformundan edinilen ve 10.000 gözlem içeren `synthetic_coffee_health_10000.csv` veri setinden yararlanılmıştır.

Analizde kullanılan temel sütunlar:

- `Coffee_Intake`: Günlük kahve tüketim miktarı
- `Caffeine_mg`: Günlük kafein alım miktarı (mg)
- `Sleep_Hours`: Günlük uyku süresi (saat)
- `Stress_Level`: Stres düzeyi kategorisi

Veri seti, Google Colab oturum sıfırlanmalarına bağlı veri kaybını önlemek amacıyla doğrudan GitHub Raw bağlantısı üzerinden okunmaktadır.

Dosyanın beklenen konumu: `data/synthetic_coffee_health_10000.csv`

## 5. Sistem Tasarımı (UML Diyagramları)

Projenin mimarisi ve iş akışı üç UML diyagramı ile modellenmiştir:

### Kullanım Senaryosu (Use Case) Diyagramı
![Use Case Diyagramı](images/use_case.png)

### Aktivite Diyagramı (Activity)
<img src="images/activity.png" alt="Aktivite Diyagramı" width="50%">


### Sınıf Diyagramı (Class)
![Sınıf Diyagramı](images/class.png)

## 6. Kurulum

Projeyi bilgisayarınıza indirdikten sonra proje ana dizininde terminal açınız ve gerekli Python kütüphanelerini yüklemek için aşağıdaki komutu çalıştırınız:

    pip install -r requirements.txt

## 7. Analiz Bulguları ve Görselleştirme

Uygulanan istatistiksel testler sonucunda her iki araştırma hipotezi de desteklenmiştir:

| Hipotez | Uygulanan Test | İstatistiksel Sonuç | Karar |
|---|---|---|---|
| **H1** | Pearson ve Spearman Korelasyonu | Negatif yönlü anlamlı ilişki (p < 0.001) | Desteklendi |
| **H2** | Kruskal-Wallis Testi | Stres düzeylerine göre anlamlı kafein farkı (p < 0.001) | Desteklendi |

Bulgular, günlük kahve tüketimi arttıkça uyku süresinin istatistiksel olarak anlamlı biçimde azaldığını ve farklı stres düzeylerine sahip gruplar arasında günlük kafein alımında anlamlı farklılıklar bulunduğunu göstermektedir.

### Korelasyon Matrisi, Uyku Süresi ve Stres-Kafein Grafikleri
![Analiz Grafikleri](images/analiz_grafikleri.png)

## 8. Test Otomasyonu ve Sürekli Entegrasyon (CI/CD)

Projede veri bütünlüğünü ve istatistiksel hesaplamaların doğruluğunu garanti altına almak amacıyla **Pytest** kullanılmıştır. Ayrıca depoya yapılan her `push` işleminde testler **GitHub Actions** (`.github/workflows/test.yml`) üzerinden otomatik olarak çalıştırılmaktadır.

Testleri yerel ortamda çalıştırmak için:

    pytest -v

### Pytest Test Senaryoları

| ID | Test Fonksiyonu | Test Türü / Teknik | Beklenen Sonuç | Gerçekleşen Sonuç | Durum |
|---|---|---|---|---|---|
| **TC-01** | `test_veri_seti_mevcut` | Birim / Duman Testi | CSV dosyası `data/` içinde olmalı | Dosya mevcut ve erişilebilir | PASSED |
| **TC-02** | `test_satir_ve_sutun_yapisi` | Entegrasyon / Veri Doğrulama | 10.000 satır ve 4 temel sütun olmalı | Tüm satır ve sütunlar doğrulandı | PASSED |
| **TC-03** | `test_h1_korelasyon_anlamliligi` | Birim / İstatistiksel Doğrulama | r < 0 ve p < 0.05 olmalı | Negatif korelasyon (p < 0.001) | PASSED |
| **TC-04** | `test_h2_stres_kafein_farki` | Birim / İstatistiksel Doğrulama | H > 0 ve p < 0.05 olmalı | Anlamlı fark (p < 0.001) | PASSED |
| **TC-05** | `test_sinir_deger_ve_eksik_veri` | Kara Kutu / Sınır Değer Analizi | `Sleep_Hours` ∈ (0, 24], eksik yok | Tüm kayıtlar geçerli sınırda | PASSED |

### Yerel Terminal Pytest Çıktısı
![Pytest Terminal Çıktısı](images/pytest_cikti.png)

### GitHub Actions Başarılı Çalışma Çıktısı
![GitHub Actions Çıktısı](images/github_actions.png)

## 9. Akademik Kaynaklar ve Bağlantılar

1. ANSI/IEEE Std 1059-1993, *IEEE Guide for Software Verification and Validation Plans*, IEEE, 1993.
2. Sommerville, I. (2016). *Software Engineering* (10th ed.). Pearson.
3. ISTQB. *Certified Tester Foundation Level Syllabus v4.0*. https://www.istqb.org
4. Pytest Documentation. https://docs.pytest.org
5. GitHub Actions Documentation. https://docs.github.com/actions

## 10. Proje Amacı

Bu proje, günlük kahve ve kafein tüketimi ile uyku süresi ve stres düzeyi arasındaki ilişkiyi mevcut veri seti üzerinden nicel yöntemlerle incelemeyi; veri analizi, istatistiksel değerlendirme, UML modellemesi ve yazılım test otomasyonu süreçlerini bir arada uygulamayı amaçlamaktadır.

**Öğrenci Bilgileri:**
Sefa Yıldırım - Marmara Üniversitesi, Teknik Bilimler Meslek Yüksekokulu, Bilgisayar Programcılığı
