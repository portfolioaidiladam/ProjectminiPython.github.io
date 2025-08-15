import re

# Meminta nama file dari user
file_name = input("Enter file name: ")

# Membuka dan membaca file
try:
    with open(file_name, 'r') as file:
        content = file.read()
    
    # Mencari semua angka menggunakan regex [0-9]+
    numbers = re.findall('[0-9]+', content)
    
    # Mengkonversi string ke integer dan menjumlahkan
    total = 0
    for num in numbers:
        total += int(num)
    
    print(f"Sum: {total}")
    
except FileNotFoundError:
    print(f"File '{file_name}' not found!")
except Exception as e:
    print(f"Error: {e}")

# Alternatif menggunakan sum() dan list comprehension (lebih singkat)
# import re
# file_name = input("Enter file name: ")
# with open(file_name, 'r') as file:
#     content = file.read()
# numbers = re.findall('[0-9]+', content)
# total = sum(int(num) for num in numbers)
# print(f"Sum: {total}")