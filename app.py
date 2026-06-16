from flask import Flask , render_template
import sqlite3 

app = Flask(__name__)


@app.route('/')
def home():
      
    conn = sqlite3.connect('database.db')
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, timestamp, username, event_type, status
    FROM failed_logins
    """)
    data = cursor.fetchall()

    cursor.execute("SELECT COUNT(*) FROM failed_logins")
    total_logins = cursor.fetchone()[0]

    alert = total_logins >= 3

    conn.close()

    return render_template(
        'index.html',
        data=data,
        total_logins=total_logins, 
        alert=alert
    )
if __name__ == '__main__':
    app.run(debug=True)
