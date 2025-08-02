from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)

# Connexion MongoDB
client = MongoClient(os.getenv("MONGO_URI"))
db = client['portfolio_db']

@app.route('/')
def index():
    infos = db.infos.find_one()
    return render_template('index.html', infos=infos)

@app.route('/projects')
def projects():
    projets = db.projects.find()
    return render_template('projects.html', projets=projets)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        db.contacts.insert_one({
            'name': request.form['name'],
            'email': request.form['email'],
            'message': request.form['message']
        })
        return redirect('/')
    return render_template('contact.html')

if __name__ == '__main__':
    app.run(debug=True)
