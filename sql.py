from flask import Flask, render_template, request, redirect, url_for 
from flask_sqlalchemy import SQLAlchemy 
 
app = Flask(__name__) 
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///users.db' 
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False 
 
db = SQLAlchemy(app) 
 
# Define model 
class User(db.Model): 
    id = db.Column(db.Integer, primary_key=True) 
    name = db.Column(db.String(100), nullable=False) 
    email = db.Column(db.String(120), unique=True, nullable=False) 
 
    def __repr__(self):
        return f"<User {self.name}>" 
 
# Home: Display users 
@app.route('/') 
def index(): 
    users = User.query.all() 
    return render_template('cruduser.html', users=users) 
 
# Add user 
@app.route('/add', methods=['GET', 'POST']) 
def add(): 
    if request.method == 'POST': 
        name = request.form['name'] 
        email = request.form['email'] 
        new_user = User(name=name, email=email) 
        db.session.add(new_user) 
        db.session.commit() 
        return redirect('/') 
    return render_template('crudform.html', user=None) 
 
# Edit user 
@app.route('/edit/<int:id>', methods=['GET', 'POST']) 
def edit(id): 
    user = User.query.get_or_404(id) 
    if request.method == 'POST': 
        user.name = request.form['name'] 
        user.email = request.form['email']
         db.session.commit() 
        return redirect('/') 
    return render_template('crudform.html', user=user) 
 
# Delete user 
@app.route('/delete/<int:id>') 
def delete(id): 
    user = User.query.get_or_404(id) 
    db.session.delete(user) 
    db.session.commit() 
    return redirect('/') 
    # Create database 
with app.app_context(): 
    db.create_all() 
 
if __name__ == '__main__': 
    app.run(debug=True) 
