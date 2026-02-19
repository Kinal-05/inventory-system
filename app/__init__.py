# create flask app
from flask import Flask
from flask_sqlalchemy import SQLAlchemy

#creates a database object
db = SQLAlchemy() 

# loads the configuration from the config.py file
def create_app():                # application factory function
    app = Flask(__name__) 
    app.config.from_object("config.Config") 

    # connect the database
    db.init_app(app)             #connect the database to the Flask app

    # register routes
    from app.routes import main   #imports from the routes.py file
    app.register_blueprint(main)

    return app
