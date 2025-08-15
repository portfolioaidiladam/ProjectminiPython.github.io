import sqlite3
import json

# Connect to database
conn = sqlite3.connect('roster.sqlite')
cur = conn.cursor()

# Drop tables if they exist (fresh start)
cur.execute('DROP TABLE IF EXISTS User')
cur.execute('DROP TABLE IF EXISTS Course')
cur.execute('DROP TABLE IF EXISTS Member')

# Create tables
cur.execute('''
CREATE TABLE User (
    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    name TEXT UNIQUE
)''')

cur.execute('''
CREATE TABLE Course (
    id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT UNIQUE,
    title TEXT UNIQUE
)''')

cur.execute('''
CREATE TABLE Member (
    user_id INTEGER,
    course_id INTEGER,
    role INTEGER,
    PRIMARY KEY (user_id, course_id)
)''')

# Read JSON file
fname = input('Enter file name: ')
if len(fname) < 1:
    fname = 'roster_data.json'

print(f'Opening file: {fname}')

# Load JSON data
try:
    with open(fname, 'r') as fh:
        json_data = json.load(fh)
except FileNotFoundError:
    print(f"Error: File '{fname}' not found!")
    print("Please download the roster.json file from the assignment page.")
    exit()

print(f"Processing {len(json_data)} entries...")

# Process each entry in JSON
for entry in json_data:
    # Extract data from JSON entry
    name = entry[0]  # User name
    title = entry[1]  # Course title
    role = entry[2]  # Member role
    
    print(f'Processing: {name} in {title} as role {role}')
    
    # Insert or get User
    cur.execute('INSERT OR IGNORE INTO User (name) VALUES (?)', (name,))
    cur.execute('SELECT id FROM User WHERE name = ?', (name,))
    user_id = cur.fetchone()[0]
    
    # Insert or get Course
    cur.execute('INSERT OR IGNORE INTO Course (title) VALUES (?)', (title,))
    cur.execute('SELECT id FROM Course WHERE title = ?', (title,))
    course_id = cur.fetchone()[0]
    
    # Insert Member relationship
    cur.execute('''INSERT OR REPLACE INTO Member 
                  (user_id, course_id, role) VALUES (?, ?, ?)''', 
               (user_id, course_id, role))
    
    conn.commit()

print('Database created successfully!')

# Test query 1: Verify data structure
print('\nRunning test query...')
cur.execute('''
SELECT User.name, Course.title, Member.role FROM
User JOIN Member JOIN Course
ON User.id = Member.user_id AND Member.course_id = Course.id
ORDER BY User.name DESC, Course.title DESC, Member.role DESC LIMIT 2
''')

print("Test results (should show Zunera and Zoubeir):")
for row in cur.fetchall():
    print(f'{row[0]} | {row[1]} | {row[2]}')

# Final query: Generate answer code
print('\nGenerating answer code...')
cur.execute('''
SELECT 'XYZZY' || hex(User.name || Course.title || Member.role) AS X FROM
User JOIN Member JOIN Course
ON User.id = Member.user_id AND Member.course_id = Course.id
ORDER BY X LIMIT 1
''')

result = cur.fetchone()
if result:
    answer_code = result[0]
    print(f"\nAnswer code: {answer_code}")
    print(f"Submit this code: {answer_code}")
else:
    print("Error: No results found!")

# Close connection
cur.close()
print("\nProgram completed!")