from flask import Flask
from flask_cors import CORS
from routes.student import student_bp
from routes.company import company_bp
from routes.admin import admin_bp
from routes.application import application_bp

app = Flask(__name__)
CORS(app)  # Allow frontend requests

app.register_blueprint(student_bp, url_prefix='/student')
app.register_blueprint(company_bp, url_prefix='/company')
app.register_blueprint(admin_bp, url_prefix='/admin')
app.register_blueprint(application_bp, url_prefix='/application')

if __name__ == '__main__':
    app.run(debug=True, port=5000)