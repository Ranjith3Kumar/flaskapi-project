from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
import os

app = Flask(__name__) 



basedir = os.path.abspath(os.path.dirname(__file__))
app.config["SQLALCHEMY_DATABASE_URI"]='sqlite:///'+os.path.join(basedir,'db.sqlite')
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False


db = SQLAlchemy(app)
ma = Marshmallow(app)


class User(db.Model):
    id= db.Column(db.Integer, primary_key=True)
    name= db.Column(db.String(100))
    contact= db.Column(db.Integer,unique=True)

    def __init__(self,name,contact):
        self.name=name
        self.contact=contact
    

class UserSchema(ma.Schema):
    class Meta:
        fields = ('id','name','contact')

user_schema = UserSchema()
users_schema = UserSchema(many=True)



@app.route('/')
def index():
    return jsonify(message='hello python flask!'), 200


@app.route('/user')
def user():
    return jsonify(message='hello Guest!'), 200 

#Url parameter 

@app.route('/urlparameter/<string:name>/<int:age>')
def urlparameter(name, age):

    if age > 18:
        return jsonify(message='Your age is 18+ Welcome!'), 200
    else:
        return jsonify(message='Not allowed! Your age is under 18!'), 401
    

@app.cli.command('create_db')
def create_db_command():
    """Creates the database tables."""
    db.create_all()
    print("Database tables created!")


@app.route('/user1',methods=['POST'])
def add_user():
    name=request.form['name']
    contact=int(request.form['contact'])
    new_user = User(name,contact)
    db.session.add(new_user)
    db.session.commit()
    return user_schema.jsonify(new_user), 201

if __name__=="__main__":
    app.run(debug=True)
