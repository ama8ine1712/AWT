import sqlite3
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

DB_PATH = Path(__file__).resolve().parent / 'students.db'


def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    with get_db_connection() as conn:
        conn.execute(
            '''
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                age TEXT
            )
            '''
        )


@app.route('/')
def index():
    with get_db_connection() as conn:
        students = conn.execute('SELECT id, name, age FROM students ORDER BY id').fetchall()
    return render_template('list.html', students=students)


@app.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        age = request.form.get('age', '').strip()
        if name:
            with get_db_connection() as conn:
                conn.execute(
                    'INSERT INTO students (name, age) VALUES (?, ?)',
                    (name, age),
                )
            return redirect(url_for('index'))
    return render_template('form.html', action=url_for('create'))


@app.route('/edit/<int:sid>', methods=['GET', 'POST'])
def edit(sid):
    with get_db_connection() as conn:
        student = conn.execute('SELECT id, name, age FROM students WHERE id = ?', (sid,)).fetchone()

    if not student:
        return redirect(url_for('index'))

    if request.method == 'POST':
        name = request.form.get('name', '').strip()
        age = request.form.get('age', '').strip()
        if name:
            with get_db_connection() as conn:
                conn.execute(
                    'UPDATE students SET name = ?, age = ? WHERE id = ?',
                    (name, age, sid),
                )
            return redirect(url_for('index'))

    return render_template('form.html', action=url_for('edit', sid=sid), student=student)


@app.route('/delete/<int:sid>', methods=['POST'])
def delete(sid):
    with get_db_connection() as conn:
        conn.execute('DELETE FROM students WHERE id = ?', (sid,))
    return redirect(url_for('index'))


if __name__ == '__main__':
    init_db()
    app.run(debug=True)
