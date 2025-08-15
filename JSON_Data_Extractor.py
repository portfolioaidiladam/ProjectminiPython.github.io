import urllib.request
import json

# Meminta URL dari user
url = input("Enter location: ")

print(f"Retrieving {url}")

# Membaca JSON dari URL
data = urllib.request.urlopen(url).read()
print(f"Retrieved {len(data)} characters")

# Parse JSON
json_data = json.loads(data)

# Mengakses array comments
comments = json_data['comments']

print(f"Count: {len(comments)}")

# Mengekstrak nilai count dari setiap comment dan menjumlahkan
total = 0
for comment in comments:
    count = comment['count']
    total += count

print(f"Sum: {total}")

# Alternatif menggunakan sum() dan list comprehension:
# total = sum(comment['count'] for comment in comments)
# print(f"Sum: {total}")

# Alternatif lain - dengan error handling:
# total = 0
# for comment in comments:
#     if 'count' in comment:
#         total += comment['count']
# print(f"Sum: {total}")