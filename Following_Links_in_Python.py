import urllib.request
from bs4 import BeautifulSoup
import re

# Input dari user
url = input("Enter URL: ")
count = int(input("Enter count: "))
position = int(input("Enter position: "))

print(f"Retrieving: {url}")

# Loop untuk mengikuti link
for i in range(count):
    # Buka dan baca HTML
    html = urllib.request.urlopen(url).read()
    soup = BeautifulSoup(html, 'html.parser')
    
    # Cari semua tag <a> (anchor/link)
    links = soup.find_all('a')
    
    # Ambil link pada posisi yang diminta (position - 1 karena index dimulai dari 0)
    if len(links) >= position:
        target_link = links[position - 1]
        
        # Ambil URL dari atribut href
        href = target_link.get('href')
        
        # Buat URL lengkap jika diperlukan
        if href.startswith('http'):
            url = href
        else:
            # Jika relative URL, gabungkan dengan base URL
            base_url = url.rsplit('/', 1)[0]
            url = base_url + '/' + href
        
        print(f"Retrieving: {url}")
    else:
        print(f"Error: Not enough links found. Only {len(links)} links available.")
        break

# Ekstrak nama terakhir dari URL
# Contoh: dari "known_by_Anayah.html" -> "Anayah"
last_name = url.split('/')[-1]  # Ambil bagian terakhir dari URL
if 'known_by_' in last_name:
    name = last_name.replace('known_by_', '').replace('.html', '')
    print(f"Last name: {name}")
else:
    print(f"Final URL: {url}")

# Alternatif: Ekstrak nama dari konten halaman
try:
    html = urllib.request.urlopen(url).read()
    soup = BeautifulSoup(html, 'html.parser')
    
    # Cari nama dalam title atau heading
    title = soup.find('title')
    if title:
        title_text = title.get_text()
        # Ekstrak nama dari title jika ada pattern tertentu
        if 'known by' in title_text.lower():
            name = title_text.split()[-1]
            print(f"Name from title: {name}")
            
except Exception as e:
    print(f"Error extracting name: {e}")