import os
from flask import Flask
from flask_mysqldb import MySQL
from route import api_bp

app = Flask(__name__)

# moved config BEFORE creating MySQL instance
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'w98QAz:c68BGY'
app.config['MYSQL_DB'] = 'AccuWeather'
app.config['MYSQL_HOST'] = 'localhost'

mysql = MySQL(app)
app.mysql = mysql

def init_db_mysql():
    # ensure we run DB initialization inside the application context
    with app.app_context():
        cursor = mysql.connection.cursor()
        sql_file_path = os.path.join(os.path.dirname(__file__), '..', 'data.sql')
        sql_file_path = os.path.normpath(sql_file_path)

        with open(sql_file_path, 'r', encoding='utf-8') as f:
            sql_commands = f.read().split(';')

            for command in sql_commands:
                if command.strip(): 
                    cursor.execute(command)

        mysql.connection.commit()
        cursor.close()

app.register_blueprint(api_bp, url_prefix='/api')

if __name__ == '__main__':
    init_db_mysql()
    app.run(debug=True)