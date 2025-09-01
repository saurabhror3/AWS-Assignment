from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Incident(db.Model):
  __tablename__ = 'incidents'
  incident_id = db.Column(db.String, primary_key=True)
  route_id = db.Column(db.String, nullable=False)
  severity = db.Column(db.Integer, nullable=False)
  description = db.Column(db.String, nullable=False)
  timestamp = db.Column(db.DateTime, default=datetime.utcnow)
