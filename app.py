from flask import Flask, request, jsonify, render_template
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('backlog.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/')
def index():
    conn = get_db_connection()
    backlog_items = conn.execute('SELECT * FROM backlog').fetchall()
    conn.close()
    return render_template('index.html', backlog_items=backlog_items)

@app.route('/add', methods=['POST'])
def add_item():
    descricao = request.form['descricao']
    valor = request.form['valor']
    status = request.form['status']
    prazo = request.form['prazo']
    
    conn = get_db_connection()
    conn.execute('INSERT INTO backlog (descricao, valor, status, prazo) VALUES (?, ?, ?, ?)',
                 (descricao, valor, status, prazo))
    conn.commit()
    conn.close()
    return jsonify({'status': 'success'})

@app.route('/update/<int:id>', methods=['POST'])
def update_item(id):
    descricao = request.form['descricao']
    valor = request.form['valor']
    status = request.form['status']
    prazo = request.form['prazo']
    
    conn = get_db_connection()
    conn.execute('UPDATE backlog SET descricao = ?, valor = ?, status = ?, prazo = ? WHERE id = ?',
                 (descricao, valor, status, prazo, id))
    conn.commit()
    conn.close()
    return jsonify({'status': 'success'})

@app.route('/delete/<int:id>', methods=['POST'])
def delete_item(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM backlog WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return jsonify({'status': 'success'})

if __name__ == '__main__':
    app.run(debug=True)
