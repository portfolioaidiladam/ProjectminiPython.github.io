import sqlite3
import csv

# Connect to database
conn = sqlite3.connect('music_new.sqlite')  # Use different database name
cur = conn.cursor()

# Drop tables if they exist (untuk fresh start)
cur.execute('DROP TABLE IF EXISTS Track')
cur.execute('DROP TABLE IF EXISTS Album')
cur.execute('DROP TABLE IF EXISTS Artist')
cur.execute('DROP TABLE IF EXISTS Genre')

# Create tables
cur.execute('''
CREATE TABLE Artist (
    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    name TEXT UNIQUE
)''')

cur.execute('''
CREATE TABLE Genre (
    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    name TEXT UNIQUE
)''')

cur.execute('''
CREATE TABLE Album (
    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    artist_id INTEGER,
    title TEXT
)''')

cur.execute('''
CREATE TABLE Track (
    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    title TEXT UNIQUE,
    album_id INTEGER,
    genre_id INTEGER,
    len INTEGER, 
    rating INTEGER, 
    count INTEGER
)''')

# Read CSV file
fname = input('Enter file name: ')
if len(fname) < 1:
    fname = 'tracks.csv'

print(f'Opening file: {fname}')

# Debug: Check first few lines
print("Checking CSV format...")
with open(fname, 'r', encoding='utf-8') as fh:
    for i, line in enumerate(fh):
        if i > 1:  # Only show first 2 lines
            break
        print(f"Line {i}: {repr(line.strip())}")

with open(fname, 'r', encoding='utf-8') as fh:
    reader = csv.reader(fh)  # Use comma delimiter (default)
    
    for line_num, row in enumerate(reader):
        if line_num == 0:  # Skip header
            print(f"Header: {row}")
            continue
            
        # Parse CSV columns - adjust based on actual format
        if len(row) < 7:
            print(f"Skipping row {line_num}: insufficient columns ({len(row)})")
            continue
            
        track_title = row[0].strip() if row[0] else "Unknown"
        artist_name = row[1].strip() if row[1] else "Unknown" 
        album_title = row[2].strip() if row[2] else "Unknown"
        count = int(row[3]) if row[3] and row[3].isdigit() else 0
        rating = int(row[4]) if row[4] and row[4].isdigit() else 0
        length = int(row[5]) if row[5] and row[5].isdigit() else 0
        genre_name = row[6].strip() if row[6] else "Unknown"
        
        print(f'Processing: {track_title} by {artist_name}')
        
        # Insert or get Artist
        cur.execute('SELECT id FROM Artist WHERE name = ?', (artist_name,))
        artist_row = cur.fetchone()
        if artist_row is None:
            cur.execute('INSERT INTO Artist (name) VALUES (?)', (artist_name,))
            artist_id = cur.lastrowid
        else:
            artist_id = artist_row[0]
        
        # Insert or get Genre
        cur.execute('SELECT id FROM Genre WHERE name = ?', (genre_name,))
        genre_row = cur.fetchone()
        if genre_row is None:
            cur.execute('INSERT INTO Genre (name) VALUES (?)', (genre_name,))
            genre_id = cur.lastrowid
        else:
            genre_id = genre_row[0]
        
        # Insert or get Album
        cur.execute('SELECT id FROM Album WHERE title = ? AND artist_id = ?', 
                    (album_title, artist_id))
        album_row = cur.fetchone()
        if album_row is None:
            cur.execute('INSERT INTO Album (title, artist_id) VALUES (?, ?)', 
                       (album_title, artist_id))
            album_id = cur.lastrowid
        else:
            album_id = album_row[0]
        
        # Insert Track
        cur.execute('''INSERT OR REPLACE INTO Track 
                      (title, album_id, genre_id, len, rating, count) 
                      VALUES (?, ?, ?, ?, ?, ?)''', 
                   (track_title, album_id, genre_id, length, rating, count))
        
        conn.commit()

print('Database created successfully!')

# Test query
print('\nRunning test query...')

# Debug: Check what's in each table first
print("Artists in database:")
cur.execute('SELECT id, name FROM Artist LIMIT 5')
for row in cur.fetchall():
    print(f"  {row[0]}: {row[1]}")

print("Genres in database:")
cur.execute('SELECT id, name FROM Genre LIMIT 5')
for row in cur.fetchall():
    print(f"  {row[0]}: {row[1]}")

print("Albums in database:")
cur.execute('SELECT id, title, artist_id FROM Album LIMIT 5')
for row in cur.fetchall():
    print(f"  {row[0]}: {row[1]} (artist_id: {row[2]})")

print("Tracks in database:")
cur.execute('SELECT id, title, album_id, genre_id FROM Track LIMIT 5')
for row in cur.fetchall():
    print(f"  {row[0]}: {row[1]} (album_id: {row[2]}, genre_id: {row[3]})")

# Fixed JOIN query - let's try a different approach
print("Simple query to verify data:")
cur.execute('''
SELECT Track.title, Album.title, Artist.name, Genre.name
FROM Track, Album, Artist, Genre
WHERE Track.album_id = Album.id 
AND Album.artist_id = Artist.id 
AND Track.genre_id = Genre.id
ORDER BY Artist.name LIMIT 3
''')

print("\nSimple JOIN query results:")
for row in cur.fetchall():
    print(f'{row[0]} | {row[2]} | {row[1]} | {row[3]}')

# Also try the explicit JOIN version
cur.execute('''
SELECT Track.title, Artist.name, Album.title, Genre.name
FROM Track 
JOIN Album ON Track.album_id = Album.id
JOIN Artist ON Album.artist_id = Artist.id  
JOIN Genre ON Track.genre_id = Genre.id
ORDER BY Artist.name LIMIT 3
''')

print("\nExplicit JOIN query results:")
for row in cur.fetchall():
    print(f'{row[0]} | {row[1]} | {row[2]} | {row[3]}')

cur.close()