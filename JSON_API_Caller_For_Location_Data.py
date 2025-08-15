import urllib.request
import urllib.parse
import json

# API endpoint
api_url = "http://py4e-data.dr-chuck.net/opengeo?"

# Meminta input lokasi dari user
location = input("Enter location: ")

# Encode lokasi untuk URL
encoded_location = urllib.parse.urlencode({'q': location})

# Buat URL lengkap
full_url = api_url + encoded_location

print(f"Retrieving {full_url}")

# Memanggil API
try:
    response = urllib.request.urlopen(full_url)
    data = response.read()
    
    print(f"Retrieved {len(data)} characters")
    
    # Parse JSON
    json_data = json.loads(data)
    
    # Ekstrak plus_code dari hasil JSON
    # JSON structure biasanya: {"features": [{"properties": {"plus_code": "..."}}]}
    if 'features' in json_data and len(json_data['features']) > 0:
        first_feature = json_data['features'][0]
        
        if 'properties' in first_feature and 'plus_code' in first_feature['properties']:
            plus_code = first_feature['properties']['plus_code']
            print(f"Plus code {plus_code}")
        else:
            print("Plus code not found in properties")
            # Debug: print struktur JSON
            print("JSON structure:")
            print(json.dumps(json_data, indent=2))
    else:
        print("No features found in JSON")
        # Debug: print seluruh response
        print("Full JSON response:")
        print(json.dumps(json_data, indent=2))

except Exception as e:
    print(f"Error: {e}")

# Alternatif jika struktur JSON berbeda:
# try:
#     # Coba akses langsung jika struktur berbeda
#     if 'plus_code' in json_data:
#         plus_code = json_data['plus_code']
#         print(f"Plus code {plus_code}")
#     elif 'results' in json_data and len(json_data['results']) > 0:
#         plus_code = json_data['results'][0]['plus_code']
#         print(f"Plus code {plus_code}")
# except:
#     pass