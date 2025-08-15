import urllib.request
import xml.etree.ElementTree as ET

# Meminta URL dari user
url = input("Enter location: ")

print(f"Retrieving {url}")

# Membaca XML dari URL
data = urllib.request.urlopen(url).read()
print(f"Retrieved {len(data)} characters")

# Parse XML
tree = ET.fromstring(data)

# Mencari semua tag <count> menggunakan XPath
counts = tree.findall('.//count')

print(f"Count: {len(counts)}")

# Mengekstrak angka dari setiap tag dan menjumlahkan
total = 0
for count in counts:
    number = int(count.text)
    total += number

print(f"Sum: {total}")

# Alternatif menggunakan sum() dan list comprehension:
# total = sum(int(count.text) for count in counts)
# print(f"Sum: {total}")

# Alternatif lain - manual loop tanpa XPath:
# comments = tree.findall('comment')
# total = 0
# for comment in comments:
#     count = comment.find('count')
#     if count is not None:
#         total += int(count.text)
# print(f"Sum: {total}")