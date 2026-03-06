# 🎓 Sci-Hub Fetcher Skill for Gemini CLI `v1.1.0`

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Version: 1.1.0](https://img.shields.io/badge/Version-1.1.0-blue.svg)](#)
[![Python: 3.8+](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Gemini CLI: Compatible](https://img.shields.io/badge/Gemini_CLI-Compatible-brightgreen.svg)](https://github.com/google/gemini-cli)

[English](#english) | [Türkçe](#türkçe)

---

<a name="english"></a>
## 🌍 English

**Sci-Hub Fetcher** is a high-performance automation skill designed for the **Gemini CLI**. It enables researchers, students, and academics to bypass manual steps and download full-text papers directly through a chat interface.

### ✨ Key Features
*   🚀 **One-Command Download:** Just provide a DOI or URL, and the skill handles the rest.
*   🔍 **Smart DOI Extraction:** Automatically identifies DOIs within complex text or links.
*   🛡️ **Resilient Fetching:** Cycles through multiple Sci-Hub mirrors (`.se`, `.st`, `.ru`, etc.) to ensure high success rates.
*   📁 **Auto-Organization:** Downloads are automatically named based on the article title and stored in a dedicated `fulltext/` directory.
*   🛠️ **Clean Architecture:** Written in pure Python with minimal dependencies.

### 🏗️ How It Works
1.  **Input:** User provides a DOI (e.g., `10.1038/s41586-021-03430-5`) to Gemini.
2.  **Trigger:** Gemini CLI identifies the intent and executes `scripts/download.py`.
3.  **Process:** The script probes active mirrors, parses the PDF source via BeautifulSoup, and streams the content.
4.  **Output:** The PDF is saved locally, and Gemini confirms the file path to the user.

### 📥 Installation & Setup
1.  **Clone the Repository:**
    Place this folder into your Gemini CLI skills path:
    `%USERPROFILE%\.gemini\skills\scihub-fetcher`
2.  **Environment Setup:**
    Install required Python packages:
    ```bash
    pip install -r requirements.txt
    ```

### 📖 Usage Examples
| Task | Prompt |
| :--- | :--- |
| **Direct DOI** | "Download paper 10.1103/PhysRevLett.116.061102" |
| **From URL** | "Get the full text for https://doi.org/10.1038/nature14539" |
| **With Title** | "Find and save the paper titled 'Quantum Supremacy'" |

---

<a name="türkçe"></a>
## 🇹🇷 Türkçe

**Sci-Hub Fetcher**, **Gemini CLI** için geliştirilmiş yüksek performanslı bir otomasyon becerisidir. Araştırmacıların ve öğrencilerin akademik makalelere tek bir komutla, tarayıcı açmaya gerek kalmadan ulaşmasını sağlar.

### ✨ Temel Özellikler
*   🚀 **Tek Komutla İndirme:** DOI veya link vermeniz yeterlidir, gerisini beceri halleder.
*   🔍 **Akıllı DOI Ayıklama:** Metin içindeki veya bağlantılardaki DOI numaralarını otomatik tanır.
*   🛡️ **Hata Toleransı:** En yüksek başarı oranı için farklı Sci-Hub aynalarını (`.se`, `.st`, `.ru` vb.) sırayla kontrol eder.
*   📁 **Otomatik Düzenleme:** İndirilen dosyaları makale başlığına göre isimlendirir ve `fulltext/` klasöründe saklar.
*   🛠️ **Temiz Mimari:** Minimum bağımlılıkla çalışan, optimize edilmiş Python kodu.

### 🏗️ Çalışma Mantığı
1.  **Giriş:** Kullanıcı Gemini'ye bir DOI veya makale bilgisi verir.
2.  **Tetikleme:** Gemini CLI amacı anlar ve `scripts/download.py` dosyasını çalıştırır.
3.  **İşlem:** Script aktif aynaları tarar, BeautifulSoup ile PDF kaynağını bulur ve dosyayı indirir.
4.  **Çıktı:** PDF yerel dizine kaydedilir ve Gemini kullanıcıya dosya yolunu bildirir.

### 📥 Kurulum ve Ayarlar
1.  **Depoyu Klonlayın:**
    Bu klasörü Gemini CLI becerileri (skills) dizinine taşıyın:
    `%USERPROFILE%\.gemini\skills\scihub-fetcher`
2.  **Bağımlılıkları Yükleyin:**
    Gerekli Python kütüphanelerini yükleyin:
    ```bash
    pip install -r requirements.txt
    ```

### 📖 Kullanım Örnekleri
| Görev | Komut Örneği |
| :--- | :--- |
| **Doğrudan DOI** | "10.1103/PhysRevLett.116.061102 numaralı makaleyi indir" |
| **URL Üzerinden** | "Şu linkin tam metnini bul: https://doi.org/10.1038/nature14539" |
| **Başlık ile** | "'Kuantum Üstünlüğü' başlıklı makaleyi bul ve kaydet" |

---

## 📂 Project Structure / Proje Yapısı
```text
scihub-fetcher/
├── SKILL.md            # Gemini CLI integration logic
├── README.md           # Documentation
├── LICENSE             # MIT License
├── requirements.txt    # Dependencies
├── scripts/
│   └── download.py     # Core Python logic
└── fulltext/           # Default download directory (auto-created)
```

## ⚖️ Legal Disclaimer / Yasal Uyarı
This tool is for **educational and research purposes only**. It does not host any copyrighted material. Users are responsible for complying with local copyright laws.
Bu araç sadece **eğitim ve araştırma amaçlıdır**. Telif hakkıyla korunan hiçbir içeriği barındırmaz. Kullanıcılar, yerel telif hakkı yasalarına uymaktan kendileri sorumludur.
