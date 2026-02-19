#Stores the configuration settings for the Flask application, such as the database URI and other settings.
import os
class Config:
    SQLALCHEMY_DATABASE_URI = "sqlite:///inventory.db" #creates a SQLite database named inventory.db in the project directory
    SQLALCHEMY_TRACK_MODIFICATIONS = False #disables a feature of SQLAlchemy that tracks modifications to objects and emits signals, which can consume extra memory and is not needed in this application.
