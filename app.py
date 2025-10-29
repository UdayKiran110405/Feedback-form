from flask import Flask, request, render_template
import sqlite3
import os

app = Flask(__name__)
DB_PATH = os.path.join(os.path.dirname(__file__), 'feedback.db')

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute('CREATE TABLE IF NOT EXISTS feedback (id INTEGER PRIMARY KEY, name TEXT, comments TEXT)')
    conn.close()

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        name = request.form['name']
        comments = request.form['comments']
        conn = sqlite3.connect(DB_PATH)
        conn.execute('INSERT INTO feedback (name, comments) VALUES (?, ?)', (name, comments))
        conn.commit()
        conn.close()
        return render_template('index.html', message="Thanks for your feedback!")
    return render_template('index.html')

@app.route('/admin')
def admin():
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute('SELECT * FROM feedback').fetchall()
    conn.close()
    return render_template('admin.html', feedbacks=rows)

if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000) 
