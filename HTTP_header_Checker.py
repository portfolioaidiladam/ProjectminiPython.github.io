import urllib.request

# URL yang akan diakses
url = "http://data.pr4e.org/intro-short.txt"

try:
    # Membuat request ke URL
    response = urllib.request.urlopen(url)
    
    # Menampilkan headers
    print("HTTP Headers:")
    print("=" * 50)
    
    # Mengambil semua headers
    headers = response.headers
    
    # Menampilkan headers yang diminta
    print(f"Last-Modified: {headers.get('Last-Modified', 'Not found')}")
    print(f"ETag: {headers.get('ETag', 'Not found')}")
    print(f"Content-Length: {headers.get('Content-Length', 'Not found')}")
    print(f"Cache-Control: {headers.get('Cache-Control', 'Not found')}")
    print(f"Content-Type: {headers.get('Content-Type', 'Not found')}")
    
    print("\n" + "=" * 50)
    print("All Headers:")
    for key, value in headers.items():
        print(f"{key}: {value}")
    
    # Menampilkan sebagian content
    print("\n" + "=" * 50)
    print("Content preview:")
    content = response.read().decode('utf-8')
    print(content[:200] + "..." if len(content) > 200 else content)
    
except Exception as e:
    print(f"Error: {e}")