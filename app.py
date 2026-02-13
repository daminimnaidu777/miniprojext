import os
from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy

# Paths for templates, static, and database
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
template_dir = os.path.join(base_dir, 'frontend', 'templates')
static_dir = os.path.join(base_dir, 'frontend', 'static')
db_path = os.path.join(base_dir, 'database', 'portfolio.db')

# Flask app
app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + db_path
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Database
db = SQLAlchemy(app)

# Models
class Certificate(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    file_name = db.Column(db.String(200))

class Contact(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(100))
    message = db.Column(db.Text)

# Create tables automatically
with app.app_context():
    db.create_all()

# Routes
@app.route('/')
def index():
    certificates = Certificate.query.all()
    return render_template('index.html', certificates=certificates)

@app.route('/contact', methods=['POST'])
def contact():
    name = request.form['name']
    email = request.form['email']
    message = request.form['message']

    new_contact = Contact(name=name, email=email, message=message)
    db.session.add(new_contact)
    db.session.commit()

    return render_template('success.html', name=name,email=email,message=message)

# Run app
if __name__ == '__main__':
    app.run(debug=True)
    