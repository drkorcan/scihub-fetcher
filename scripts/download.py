
import os
import re
import requests
import sys
import locale
import random
from bs4 import BeautifulSoup

# --- Localization / Yerelleştirme ---
MESSAGES = {
    'en': {
        'no_doi': "Error: No DOI specified.",
        'success': "SUCCESS: {path} (Source: {mirror})",
        'already_exists': "INFO: {path} already exists. Skipping download.",
        'error': "ERROR: DOI {doi} not found on official Sci-Hub mirrors or access failed.",
        'cleaning': "Cleaning DOI and checking mirrors...",
        'found_link': "Found PDF link: {link}",
        'downloading': "Downloading PDF..."
    },
    'tr': {
        'no_doi': "Hata: DOI belirtilmedi.",
        'success': "BAŞARILI: {path} (Kaynak: {mirror})",
        'already_exists': "BİLGİ: {path} zaten mevcut. İndirme atlanıyor.",
        'error': "HATA: {doi} resmi Sci-Hub aynalarında bulunamadı veya erişilemedi.",
        'cleaning': "DOI temizleniyor ve aynalar kontrol ediliyor...",
        'found_link': "PDF bağlantısı bulundu: {link}",
        'downloading': "PDF indiriliyor..."
    }
}

def get_lang():
    """Detects system language or defaults to English."""
    try:
        lang = locale.getdefaultlocale()[0]
        if lang and lang.startswith('tr'):
            return 'tr'
    except:
        pass
    return 'en'

LANG = get_lang()
MSG = MESSAGES[LANG]

# Çeşitlendirilmiş User-Agent'lar (Bloklanma riskini azaltmak için)
USER_AGENTS = [
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36',
    'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:109.0) Gecko/20100101 Firefox/121.0'
]

# ------------------------------------

def sanitize_filename(name):
    """Removes invalid characters from filename and truncates it."""
    if not name:
        return "downloaded_article"
    clean_name = re.sub(r'[\\/*?:"<>|]', "", name)
    return clean_name[:150].strip()

def get_dynamic_mirrors(only_official=True):
    """Fetches Sci-Hub mirrors dynamically from a status page."""
    official_backups = ["https://sci-hub.se", "https://sci-hub.st", "https://sci-hub.ru"]
    status_page = "https://sci-hub.pub"
    
    found_mirrors = []
    try:
        headers = {'User-Agent': random.choice(USER_AGENTS)}
        response = requests.get(status_page, headers=headers, timeout=10)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            for li in soup.find_all('li'):
                text = li.get_text()
                link = li.find('a', href=True)
                if link:
                    href = link['href']
                    is_official = "official" in text.lower()
                    if not only_official or is_official:
                        match = re.match(r'(https?://sci-hub\.[a-z]{2,3})', href)
                        if match:
                            found_mirrors.append(match.group(1))
    except Exception:
        pass
    
    if not found_mirrors:
        return official_backups
    
    return list(dict.fromkeys(found_mirrors))

def download_from_scihub(doi, output_dir="fulltext", title=None):
    """
    Attempts to download a PDF from Sci-Hub mirrors using a DOI.
    Returns: (success: bool, filepath: str, mirror: str)
    """
    mirrors = get_dynamic_mirrors(only_official=True)
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    clean_doi = doi.replace("https://doi.org/", "").strip()
    safe_title = sanitize_filename(title) if title else clean_doi.replace("/", "_")
    filename = safe_title + ".pdf"
    filepath = os.path.join(output_dir, filename)
    
    # Check if file already exists
    if os.path.exists(filepath):
        return True, filepath, "Local (Already exists)"
    
    for mirror in mirrors:
        try:
            url = f"{mirror}/{clean_doi}"
            headers = {'User-Agent': random.choice(USER_AGENTS)}
            response = requests.get(url, headers=headers, timeout=20)
            
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                pdf_link = None
                
                # Method 1: Check buttons div (onclick)
                download_div = soup.find('div', id='buttons')
                if download_div and download_div.find('button', onclick=True):
                    onclick = download_div.find('button')['onclick']
                    match = re.search(r"location\.href='(.*?)'", onclick)
                    if match:
                        pdf_link = match.group(1)
                
                # Method 2: Check standard download class
                if not pdf_link:
                    link_tag = soup.find('div', class_='download')
                    if link_tag and link_tag.find('a'):
                        pdf_link = link_tag.find('a').get('href')
                
                # Method 3: Check object tag
                if not pdf_link:
                    obj = soup.find('object', type='application/pdf')
                    if obj:
                        pdf_link = obj.get('data')
                
                # Method 4: Check iframe (id='pdf')
                if not pdf_link:
                    iframe = soup.find('iframe', id='pdf')
                    if iframe:
                        pdf_link = iframe.get('src')
                
                if pdf_link:
                    if pdf_link.startswith('//'):
                        pdf_link = 'https:' + pdf_link
                    elif pdf_link.startswith('/'):
                        pdf_link = mirror.rstrip('/') + '/' + pdf_link.lstrip('/')
                    
                    pdf_link = pdf_link.split('#')[0]
                    
                    pdf_response = requests.get(pdf_link, headers=headers, timeout=60)
                    if pdf_response.status_code == 200:
                        with open(filepath, 'wb') as f:
                            f.write(pdf_response.content)
                        return True, filepath, mirror
        except Exception:
            continue
            
    return False, None, None

if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(MSG['no_doi'])
        sys.exit(1)
        
    doi = sys.argv[1]
    title = sys.argv[2] if len(sys.argv) > 2 else None
    
    success, path, mirror = download_from_scihub(doi, title=title)
    
    if success:
        if mirror == "Local (Already exists)":
            print(MSG['already_exists'].format(path=path))
        else:
            print(MSG['success'].format(path=path, mirror=mirror))
    else:
        print(MSG['error'].format(doi=doi))
