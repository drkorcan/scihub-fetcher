
import os
import re
import requests
import sys
import locale
from bs4 import BeautifulSoup

# --- Localization / Yerelleştirme ---
MESSAGES = {
    'en': {
        'no_doi': "Error: No DOI specified.",
        'success': "SUCCESS: {path} (Source: {mirror})",
        'error': "ERROR: DOI {doi} not found on Sci-Hub mirrors or access failed.",
        'cleaning': "Cleaning DOI and checking mirrors...",
        'found_link': "Found PDF link: {link}",
        'downloading': "Downloading PDF..."
    },
    'tr': {
        'no_doi': "Hata: DOI belirtilmedi.",
        'success': "BAŞARILI: {path} (Kaynak: {mirror})",
        'error': "HATA: {doi} Sci-Hub aynalarında bulunamadı veya erişilemedi.",
        'cleaning': "DOI temizleniyor ve aynalar kontrol ediliyor...",
        'found_link': "PDF bağlantısı bulundu: {link}",
        'downloading': "PDF indiriliyor..."
    }
}

def get_lang():
    """Detects system language or defaults to English."""
    try:
        # Try to get system language (e.g., 'tr_TR', 'en_US')
        lang = locale.getdefaultlocale()[0]
        if lang and lang.startswith('tr'):
            return 'tr'
    except:
        pass
    return 'en'

LANG = get_lang()
MSG = MESSAGES[LANG]
# ------------------------------------

def sanitize_filename(name):
    """Removes invalid characters from filename and truncates it."""
    if not name:
        return "downloaded_article"
    return re.sub(r'[\\/*?:"<>|]', "", name)[:150]

def download_from_scihub(doi, output_dir="fulltext", title=None):
    """
    Attempts to download a PDF from Sci-Hub mirrors using a DOI.
    Returns: (success: bool, filepath: str, mirror: str)
    """
    mirrors = ["https://sci-hub.se", "https://sci-hub.st", "https://sci-hub.ru"]
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    clean_doi = doi.replace("https://doi.org/", "").strip()
    filename = sanitize_filename(title or clean_doi.replace("/", "_")) + ".pdf"
    filepath = os.path.join(output_dir, filename)
    
    for mirror in mirrors:
        try:
            url = f"{mirror}/{clean_doi}"
            response = requests.get(url, headers=headers, timeout=20)
            if response.status_code == 200:
                soup = BeautifulSoup(response.text, 'html.parser')
                
                # Logic to find the download link
                pdf_link = None
                
                # Method 1: Check buttons div
                download_div = soup.find('div', id='buttons')
                if download_div and download_div.find('button', onclick=True):
                    onclick = download_div.find('button')['onclick']
                    match = re.search(r"location\.href='(.*?)'", onclick)
                    if match:
                        pdf_link = match.group(1)
                
                # Method 2: Check standard download link
                if not pdf_link:
                    link_tag = soup.find('div', class_='download')
                    if link_tag and link_tag.find('a'):
                        pdf_link = link_tag.find('a').get('href')
                
                # Method 3: Check object tag
                if not pdf_link:
                    obj = soup.find('object', type='application/pdf')
                    if obj:
                        pdf_link = obj.get('data')
                
                if pdf_link:
                    if pdf_link.startswith('//'):
                        pdf_link = 'https:' + pdf_link
                    elif pdf_link.startswith('/'):
                        pdf_link = mirror + pdf_link
                    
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
        print(MSG['success'].format(path=path, mirror=mirror))
    else:
        print(MSG['error'].format(doi=doi))
