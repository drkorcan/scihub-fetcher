# 🎓 Sci-Hub Fetcher Skill for Gemini CLI `v1.2.0`

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Version: 1.2.0](https://img.shields.io/badge/Version-1.2.0-blue.svg)](#)
[![Python: 3.8+](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Gemini CLI: Compatible](https://img.shields.io/badge/Gemini_CLI-Compatible-brightgreen.svg)](https://github.com/google/gemini-cli)

[English](#english) | [Türkçe](#türkçe)

---

<a name="english"></a>
## 🌍 English

**Sci-Hub Fetcher** is a high-performance automation skill designed for the **Gemini CLI**. It enables researchers, students, and academics to bypass manual steps and download full-text papers directly through a chat interface.

### ✨ Key Features (v1.2.0)
*   🚀 **One-Command Download:** Just provide a DOI or URL, and the skill handles the rest.
*   🔄 **Dynamic Mirror Discovery:** Automatically fetches the latest official Sci-Hub mirrors from `sci-hub.pub` for maximum uptime.
*   🕵️ **Anti-Bot Protection:** Uses randomized User-Agents to prevent being blocked by server-side bot detection.
*   ⚡ **Smart Caching:** Checks if the PDF already exists locally before attempting a new download.
*   🔍 **Advanced Scraping:** Multi-layered logic to find PDF links via buttons, standard tags, objects, and iframes.
*   📁 **Auto-Organization:** Downloads are named based on the article title and stored in `fulltext/`.
*   🌐 **Bilingual Support:** Automatically detects system language (TR/EN) for terminal outputs.

### 📥 Installation & Setup
1.  **Clone the Repository:**
    Place this folder into your Gemini CLI skills path:
    `%USERPROFILE%\.gemini\skills\scihub-fetcher`
2.  **Environment Setup:**
    Install required Python packages:
    ```bash
    pip install -r requirements.txt
    ```

---

<a name="türkçe"></a>
## 🇹🇷 Türkçe

**Sci-Hub Fetcher**, **Gemini CLI** için geliştirilmiş yüksek performanslı bir otomasyon becerisidir. Araştırmacıların ve öğrencilerin akademik makalelere tek bir komutla, tarayıcı açmaya gerek kalmadan ulaşmasını sağlar.

### ✨ Temel Özellikler (v1.2.0)
*   🚀 **Tek Komutla İndirme:** DOI veya link vermeniz yeterlidir, gerisini beceri halleder.
*   🔄 **Dinamik Ayna Tespiti:** En güncel resmi Sci-Hub aynalarını `sci-hub.pub` üzerinden otomatik çekerek kesintisiz hizmet sunar.
*   🕵️ **Bot Koruması:** Sunucu tarafındaki engellemeleri aşmak için rastgele User-Agent kimlikleri kullanır.
*   ⚡ **Akıllı Kontrol:** Dosya zaten indirilmişse tekrar indirme yapmadan mevcut dosyayı bildirir.
*   🔍 **Gelişmiş Tarama:** PDF bağlantısını bulmak için buton, tag, object ve iframe yapılarını tarayan çok katmanlı mantık.
*   📁 **Otomatik Düzenleme:** İndirilen dosyaları makale başlığına göre isimlendirir ve `fulltext/` klasöründe saklar.
*   🌐 **Çift Dil Desteği:** Sistem dilini otomatik algılayarak Türkçe veya İngilizce terminal çıktısı verir.

### 📥 Kurulum ve Ayarlar
1.  **Depoyu Klonlayın:**
    Bu klasörü Gemini CLI becerileri (skills) dizinine taşıyın:
    `%USERPROFILE%\.gemini\skills\scihub-fetcher`
2.  **Bağımlılıkları Yükleyin:**
    Gerekli Python kütüphanelerini yükleyin:
    ```bash
    pip install -r requirements.txt
    ```

---

## 📂 Project Structure / Proje Yapısı
```text
scihub-fetcher/
├── SKILL.md            # Gemini CLI integration logic
├── README.md           # Documentation
├── LICENSE             # MIT License
├── requirements.txt    # Dependencies
├── scripts/
│   └── download.py     # Core Python logic (Updated v1.2.0)
└── fulltext/           # Default download directory (auto-created)
```

## ⚖️ Legal Disclaimer / Yasal Uyarı
This tool is for **educational and research purposes only**. It does not host any copyrighted material. Users are responsible for complying with local copyright laws.
Bu araç sadece **eğitim ve araştırma amaçlıdır**. Telif hakkıyla korunan hiçbir içeriği barındırmaz. Kullanıcılar, yerel telif hakkı yasalarına uymaktan kendileri sorumludur.
