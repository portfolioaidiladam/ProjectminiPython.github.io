import urllib.request
from bs4 import BeautifulSoup

# Meminta URL dari user
url = input("Enter - ")

# Membuka dan membaca HTML dari URL
html = urllib.request.urlopen(url).read()

# Parsing HTML menggunakan BeautifulSoup
soup = BeautifulSoup(html, 'html.parser')

# Mencari semua tag <span> dengan class="comments"
spans = soup.find_all('span', class_='comments')

# Menghitung jumlah tag yang ditemukan
count = len(spans)
print(f"Count {count}")

# Mengekstrak angka dari setiap tag dan menjumlahkannya
total = 0
for span in spans:
    # Mengambil teks dari tag span dan mengkonversi ke integer
    number = int(span.get_text())
    total += number

print(f"Sum {total}")

# Alternatif lebih singkat menggunakan list comprehension:
# total = sum(int(span.get_text()) for span in spans)
# print(f"Sum {total}")