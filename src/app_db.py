import sqlite3


DB_NAME = 'MoviesInfo.db'

def init_db():
    conn = sqlite3.connect(DB_NAME)
    conn.close()

def create_table():
    query = ''' CREATE TABLE IF NOT EXISTS movies
    (id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT, 
    year TEXT, 
    country TEXT,
    imdb_rate REAL
    )
    '''
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query)
    conn.commit()
    conn.close()

create_table()

def insret_record(title, year, country, imdb_rate):
    query = '''INSERT INTO movies(title, year, country, imdb_rate)
    VALUES(?,?,?,?)
    '''
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query, (title, year, country, imdb_rate))
    conn.commit()
    conn.close()


def select_all_records():
    query = 'SELECT * FROM movies'
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    result = cursor.execute(query).fetchall()
    conn.commit()
    conn.close()
    return result


def update_record_by_id(id ,title, year ,country, imdb_rate):
    query = '''UPDATE movies SET title=?, year=?,country=?,imdb_rate=? WHERE id=?'''
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query,(title,year,country,imdb_rate,id))
    conn.commit()
    conn.close()


def delete_record_by_id(id):
    query = 'DELETE FROM movies WHERE id=?'
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute(query,(id,))
    conn.commit()
    conn.close()