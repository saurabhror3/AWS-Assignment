from flask import Flask, request, jsonify
from models import db, Incident
from datetime import datetime
import time

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

@app.route('/incidents', methods=['POST'])
def report_incident():
  data = request.get_json()
  required_fields = ['route_id', 'severity', 'description']
  if not all(field in data for field in required_fields):
    return jsonify({'error': 'Missing fields'}), 400

  incident_id = str(time.time())  # simple unique ID using timestamp
  incident = Incident(
    incident_id=incident_id,
    route_id=data['route_id'],
    severity=data['severity'],
    description=data['description'],
    timestamp=datetime.utcnow()
  )
  db.session.add(incident)
  db.session.commit()
  return jsonify({'message': 'Incident reported', 'incident_id': incident_id}), 201

@app.route('/incidents', methods=['GET'])
def get_incidents():
  route = request.args.get('route')
  query = Incident.query
  if route:
    query = query.filter_by(route_id=route)
  incidents = query.all()
  result = []
  for i in incidents:
    result.append({
      'incident_id': i.incident_id,
      'route_id': i.route_id,
      'severity': i.severity,
      'timestamp': i.timestamp.isoformat(),
      'description': i.description
    })
  return jsonify(result), 200

@app.route('/stats', methods=['GET'])
def get_stats():
  incidents = Incident.query.all()
  total = len(incidents)
  if total == 0:
    return jsonify({
      'total_incidents': 0,
      'avg_severity': 0,
      'routes': {}
    })
  avg_severity = round(sum(i.severity for i in incidents) / total, 2)
  route_counts = {}
  for i in incidents:
    route_counts[i.route_id] = route_counts.get(i.route_id, 0) + 1

  return jsonify({
    'total_incidents': total,
    'avg_severity': avg_severity,
    'routes': route_counts
  }), 200

if __name__ == '__main__':
  app.run(debug=True)
