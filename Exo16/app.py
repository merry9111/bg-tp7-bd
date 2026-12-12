# Création du serveur Web Flask slide 97 et 108
from flask import Flask, render_template, request, redirect
# Importation du connecteur MySQL slide 98
from flaskext.mysql import MySQL
app = Flask(__name__)
# Création du connecteur Flask-MySQL slide 99
mysql = MySQL()
# Configuration de la connexion MySQL slide 101
app.config['MYSQL_DATABASE_HOST'] = 'localhost'
app.config['MYSQL_DATABASE_PORT'] = 3306
app.config['MYSQL_DATABASE_USER'] = 'root'
app.config['MYSQL_DATABASE_PASSWORD'] = 'pass_root'
app.config['MYSQL_DATABASE_DB'] = 'db_persons'
# Initialisation du connecteur MySQL slide 100
mysql.init_app(app)
# Route pour insérer une personne slide 108
@app.route('/addPerson', methods=["POST"])
def doAddPerson():
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']
    conn = mysql.connect()
    curseur = conn.cursor()
    curseur.execute("SELECT MAX(id) FROM person")
    max_ID = curseur.fetchall()[0][0]
    new_ID = max_ID + 1
    curseur.execute("INSERT INTO person VALUES (" + str(new_ID) + ", '" + nom + "', '" + prenom + "', " + points + ")")
    conn.commit()
    curseur.close()
    return redirect('/formAdd')
# Route pour modifier une personne page 37 du TP7
@app.route('/updatePerson', methods=["POST"])
def doUpdatePerson():
    id = request.form['valId']
    nom = request.form['valNom']
    prenom = request.form['valPrenom']
    points = request.form['valPoints']
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("UPDATE person set nom='" + nom + "', prenom='" + prenom + "', points=" + points + " WHERE id=" + id)
    conn.commit()
    cursor.close()
    return redirect('/formUpdate')
@app.route('/deletePerson', methods=["POST"])
def doDeletePerson():
    id = request.form['valId']
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM person WHERE id=" + id)
    conn.commit()
    cursor.close()
    return redirect('/formDelete')
# Affichage du formulaire sur la route /formAdd slide 103
@app.route('/formAdd')
def formAdd():
    return render_template('formAdd.html')
@app.route('/formUpdate')
def formUpdate():
    return render_template('formUpdate.html')
# Affichage du formulaire de suppression page 40 du TP7
@app.route('/formDelete')
def formDelete():
    return render_template('formDelete.html')
# Affichage des personnes page 44 du TP7 
@app.route('/')
def index():
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM person")
    data = cursor.fetchall()
    cursor.close()
    return render_template('index.html', data=data)
@app.route('/dataJson')
def dataJson():
    conn = mysql.connect()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM person")
    data = cursor.fetchall()
    cursor.close()
    return render_template('dataJson.html', data=data)
if __name__ == '__main__':
    app.run(debug=True)
