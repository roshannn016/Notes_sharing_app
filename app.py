from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///notes.db'

db = SQLAlchemy(app)

from models import *

@app.route('/')
def home():
    notes = Note.query.all()
    return render_template('home.html', notes=notes)

@app.route('/add', methods=['GET', 'POST'])
def add_note():
    if request.method == 'POST':
        content = request.form['content']
        note = Note(content=content)
        db.session.add(note)
        db.session.commit()
        return redirect('/')
    return render_template('add_note.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_note(id):
    note = Note.query.get(id)
    if request.method == 'POST':
        note.content = request.form['content']
        db.session.commit()
        return redirect('/')
    return render_template('edit_note.html', note=note)

@app.route('/delete/<int:id>')
def delete_note(id):
    note = Note.query.get(id)
    db.session.delete(note)
    db.session.commit()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)