import sqlite3
import csv

# Connect to database
conn = sqlite3.connect('tracks.sqlite')
cur = conn.cursor()

# Drop tables if they exist
cur.execute('DROP TABLE IF EXISTS Track')
cur.execute('DROP TABLE IF EXISTS Album') 
cur.execute('DROP TABLE IF EXISTS Artist')
cur.execute('DROP TABLE IF EXISTS Genre')

# Create tables exactly as specified in assignment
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
    title TEXT UNIQUE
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

# Simple CSV reading without complex parsing
with open(fname, 'r') as fh:
    reader = csv.reader(fh)
    
    for line_num, row in enumerate(reader):
        if line_num == 0:  # Skip header
            continue
            
        if len(row) < 7:
            continue
            
        track_title = row[0]
        artist_name = row[1]
        album_title = row[2]
        count = int(row[3]) if row[3].isdigit() else 0
        rating = int(row[4]) if row[4].isdigit() else 0
        length = int(row[5]) if row[5].isdigit() else 0
        genre_name = row[6]
        
        if line_num % 50 == 0:  # Progress indicator
            print(f'Processing line {line_num}: {track_title}')
        
        # Insert or get Artist
        cur.execute('INSERT OR IGNORE INTO Artist (name) VALUES (?)', (artist_name,))
        cur.execute('SELECT id FROM Artist WHERE name = ?', (artist_name,))
        artist_id = cur.fetchone()[0]
        
        # Insert or get Genre
        cur.execute('INSERT OR IGNORE INTO Genre (name) VALUES (?)', (genre_name,))
        cur.execute('SELECT id FROM Genre WHERE name = ?', (genre_name,))
        genre_id = cur.fetchone()[0]
        
        # Insert or get Album
        cur.execute('INSERT OR IGNORE INTO Album (title, artist_id) VALUES (?, ?)', 
                   (album_title, artist_id))
        cur.execute('SELECT id FROM Album WHERE title = ? AND artist_id = ?', 
                   (album_title, artist_id))
        album_id = cur.fetchone()[0]
        
        # Insert Track
        cur.execute('''INSERT OR IGNORE INTO Track 
                      (title, album_id, genre_id, len, rating, count) 
                      VALUES (?, ?, ?, ?, ?, ?)''', 
                   (track_title, album_id, genre_id, length, rating, count))
        
        conn.commit()

print('Database created successfully!')

# Final test
cur.execute('''
SELECT Track.title, Artist.name, Album.title, Genre.name
FROM Track, Album, Artist, Genre
WHERE Track.album_id = Album.id 
AND Album.artist_id = Artist.id 
AND Track.genre_id = Genre.id
ORDER BY Artist.name LIMIT 3
''')

print("\nFinal results:")
for row in cur.fetchall():
    print(f'{row[0]} | {row[1]} | {row[2]} | {row[3]}')

cur.close()