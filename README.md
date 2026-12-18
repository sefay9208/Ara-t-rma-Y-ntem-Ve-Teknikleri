# ☕ Global Coffee Consumption & Health Analysis
**Araştırma Yöntem ve Teknikleri – Dönem Projesi**

Bu depo, küresel ölçekte kahve ve kafein tüketim alışkanlıklarının uyku kalitesi, stres düzeyi ve temel sağlık göstergeleri üzerindeki etkilerini inceleyen araştırma projesinin dokümantasyonunu, veri analizi kodlarını ve bulgularını içermektedir.

---

## 📌 Projenin Amacı ve Kapsamı
Günümüzde kahve tüketimi günlük yaşamın ayrılmaz bir parçası haline gelmiştir. Bu çalışmanın amacı, açık kaynaklı **Global Coffee Health Dataset** verilerini kullanarak günlük kafein alımının bireylerin uyku düzeni, stres seviyesi ve fizyolojik sağlık parametreleri ile olan ilişkisini nicel veri analizi yöntemleriyle incelemek ve görselleştirmektir.

---

## ❓ Araştırma Soruları

### Araştırma Sorusu Adayları
1. **Uyku ve Kafein Odağı:** Günlük kahve ve kafein tüketim miktarı, bireylerin uyku süresi ve uyku kalitesi düzeyini istatistiksel olarak anlamlı bir şekilde etkilemekte midir?
2. **Stres ve Fizyolojik Sağlık Odağı:** Yüksek düzeyde kafein tüketimi ile algılanan stres seviyesi ve kalp atış hızı arasında pozitif yönlü bir ilişki bulunmakta mıdır?
3. **Yaşam Tarzı Etkileşimi:** Yaş, fiziksel aktivite ve yaşam tarzı faktörleri dikkate alındığında, günlük kahve tüketimi genel sağlık göstergelerini yordamakta mıdır?

### ✅ Kesinleşen Ana Araştırma Sorusu
> *"Küresel ölçekte bireylerin günlük kahve/kafein tüketim miktarları ile uyku kalitesi, stres düzeyi ve temel kardiyovasküler sağlık göstergeleri arasında anlamlı bir ilişki var mıdır?"*

### Hipotezler
* **$H_0$ (Sıfır Hipotezi):** Günlük kahve/kafein tüketim miktarı ile bireylerin uyku kalitesi ve stres düzeyleri arasında istatistiksel olarak anlamlı bir ilişki yoktur.
* **$H_1$ (Alternatif Hipotez):** Günlük kahve/kafein tüketim miktarı arttıkça uyku kalitesi anlamlı düzeyde düşmekte ve stres düzeyi artmaktadır.

---

## 📊 Veri Seti Bilgileri
* **Veri Seti Adı:** Global Coffee Health Dataset
* **Kaynak:** [Kaggle - Global Coffee Health Dataset](https://www.kaggle.com/datasets/laksikatharmalingam/global-coffee-health-dataset)
* **İncelenen Temel Değişkenler:**
  * **Bağımsız Değişkenler:** Günlük kahve tüketimi, kafein miktarı (mg), yaş, cinsiyet, fiziksel aktivite düzeyi.
  * **Bağımlı Değişkenler:** Uyku kalitesi, uyku süresi, stres seviyesi, kalp atış hızı / sağlık göstergeleri.

---

## 🛠️ Kullanılan Araçlar ve Teknolojiler
* **Sürüm Kontrolü:** Git & GitHub
* **Geliştirme Ortamı:** Visual Studio Code & Google Colab
* **Programlama Dili & Kütüphaneler:** Python (`pandas`, `numpy`, `matplotlib`, `seaborn`, `scipy`)
* **Kaynakça ve Raporlama:** Zotero, Overleaf (LaTeX), Microsoft Word

---

## 📁 Depo Yapısı
```text
├── data/               # Veri seti açıklamaları ve örnek veri dosyaları
├── notebooks/          # Google Colab / Jupyter Notebook veri analizi dosyaları (.ipynb)
├── diagrams/           # Use Case, Class ve Activity diyagramları
├── docs/               # Literatür taraması notları ve kaynakça (.bib)
└── README.md           # Proje genel tanıtım ve araştırma dokümantasyonu


## 👤 Projeyi Hazırlayan
* **Ad Soyad:** Sefa Yıldırım
* **Üniversite / Bölüm:** Marmara Üniversitesi – Bilgisayar Programcılığı
* **Ders:** Araştırma Yöntem ve Teknikleri
pytest -v