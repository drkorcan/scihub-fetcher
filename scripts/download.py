
import os
import re
import requests
import sys
from bs4 import BeautifulSoup

def sanitize_filename(name):
    if not name:
        return "downloaded_article"
    return re.sub(r'[\\/*?:"<>|]', "", name)[:150]

def download_from_scihub(doi, output_dir="fulltext", title=None):
    # Sci-Hub aynaları
    mirrors = ["https://sci-hub.ist", "https://sci-hub.se", "https://sci-hub.st"]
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
                
                # Download linkini bulma mantığı
                download_div = soup.find('div', class_='download')
                pdf_link = None
                if download_div and download_div.find('a'):
                    pdf_link = download_div.find('a').get('href')
                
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
        print("Hata: DOI belirtilmedi.")
        sys.exit(1)
        
    doi = sys.argv[1]
    title = sys.argv[2] if len(sys.argv) > 2 else None
    
    success, path, mirror = download_from_scihub(doi, title=title)
    
    if success:
        print(f"BAŞARILI: {path} (Kaynak: {mirror})")
    else:
        print(f"HATA: {doi} Sci-Hub aynalarında bulunamadı veya erişilemedi.")
