from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()
class WeatherForecast(db.Model):
      id = db.Column(db.Integer, primary_key=True)
      temperature = db.Column(db.Float, nullable=False)
      humidity = db.Column(db.Float, nullable=False)
      wind_speed = db.Column(db.Float, nullable=False)
      good_condition = db.Column(db.Boolean, default=False)
      bad_condition = db.Column(db.Boolean, default=False) 
      
