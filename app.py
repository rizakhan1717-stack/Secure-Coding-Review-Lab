from flask import Flask, request, render_template_string, session, redirect
import sqlite3

app = Flask(__name__)
app.secret_key = "admin123" # Vulnerability: hardcoded weak secret

DB = "users.db"


def init_db():
  conn = sqlite3.connect(DB)
  cur = conn.cursor()
  cur.execute("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, username TEXT, password TEXT, role TEXT)")
  cur.execute("DELETE FROM users")
  # Vulnerability: plaintext password storage
  cur.execute("INSERT INTO users(username, password, role) VALUES ('admin', 'password123', 'admin')")
  cur.execute("INSERT INTO users(username, password, role) VALUES ('student', 'student123', 'user')")
  conn.commit()
  conn.close()


@app.route('/')
def home():
  username = request.args.get('name', 'Guest')
  # Vulnerability: reflected XSS through render_template_string
  return render_template_string(f"<h1>Welcome {username}</h1><p>Try /login</p>")


@app.route('/login', methods=['GET', 'POST'])
def login():
  if request.method == 'POST':
    username = request.form.get('username', '')
    password = request.form.get('password', '')
    conn = sqlite3.connect(DB)
    cur = conn.cursor()
    # Vulnerability: SQL injection via string formatting
    query = f"SELECT username, role FROM users WHERE username='{username}' AND password='{password}'"
    cur.execute(query)
    user = cur.fetchone()
    conn.close()
    if user:
      session['user'] = user[0]
      session['role'] = user[1]
      return redirect('/dashboard')
    return 'Invalid login'
  return '''
    <form method="post">
      <input name="username" placeholder="username">
      <input name="password" placeholder="password" type="password">
      <button>Login</button>
    </form>
  '''


@app.route('/dashboard')
def dashboard():
  if 'user' not in session:
    return redirect('/login')
  return f"Logged in as {session['user']} with role {session.get('role')}"


if __name__ == '__main__':
  init_db()
  # Vulnerability: debug mode can expose stack traces and secrets
  app.run(debug=True)
