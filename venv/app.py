import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
DB_NAME = "streaming_musik.db"

def connectdb():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = connectdb()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS streaming_musik (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Nama_penyanyi VARCHAR(100) NOT NULL,
            Genre_musik VARCHAR(100) NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

@app.route('/')
def index():
    conn = connectdb()
    streaming_musik = conn.execute("SELECT * FROM streaming_musik").fetchall()
    conn.close()
    return render_template('index.html', streaming_musik=streaming_musik)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        Nama_penyanyi = request.form["Nama_penyanyi"]
        Genre_musik = request.form["Gendre_musik"]
        conn = connectdb()
        conn.execute("INSERT INTO streaming_musik (Nama_penyanyi, Genre_musik) VALUES (?, ?)", (Nama_penyanyi, Genre_musik))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = connectdb()
    streaming_musik = conn.execute("SELECT * FROM streaming_musik WHERE id = ?", (id,)).fetchone()
    
    if not streaming_musik:
        return " tidak ditemukan", 404
        
    if request.method == 'POST':
        Nama_penyanyi = request.form["Nama_penyanyi"]
        Genre_musik = request.form["Genre_musik"]
        conn.execute("UPDATE streaming_musik SET Nama_penyanyi = ?, Genre_musik = ? WHERE id = ?", (Nama_penyanyi, Genre_musik, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    
    conn.close()
    return render_template('edit.html', streaming_musik=streaming_musik)

@app.route('/delete/<int:id>')
def delete(id):
    conn = connectdb()
    conn.execute("DELETE FROM streaming_musik WHERE id = ?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=6010, debug=True)