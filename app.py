"""Unsafe localhost training app. Never expose to a network."""
from flask import Flask,request,g,render_template_string
import sqlite3
app=Flask(__name__); DB="lab.db"
def db():
 if "db" not in g:
  g.db=sqlite3.connect(DB);g.db.row_factory=sqlite3.Row
  g.db.execute("CREATE TABLE IF NOT EXISTS users(id INTEGER PRIMARY KEY,username TEXT,role TEXT)")
  if g.db.execute("SELECT COUNT(*) FROM users").fetchone()[0]==0:g.db.executemany("INSERT INTO users(username,role) VALUES (?,?)",[("alice","user"),("bob","admin")]);g.db.commit()
 return g.db
@app.teardown_appcontext
def close(_):
 c=g.pop("db",None)
 if c:c.close()
@app.get("/")
def home():return "Vuln Lab local training. Try /search?q=alice, /hello?name=world, /profile?id=1"
@app.get("/search")
def search():
 q=request.args.get("q","")
 # Deliberate SQL injection exercise: unsafe string concatenation.
 rows=db().execute("SELECT id,username,role FROM users WHERE username='"+q+"'").fetchall()
 return {"results":[dict(r) for r in rows]}
@app.get("/hello")
def hello():
 # Deliberate reflected XSS exercise: input enters template source unescaped.
 return render_template_string("<h1>Hello "+request.args.get("name","guest")+"</h1>")
@app.get("/profile")
def profile():
 # Deliberate IDOR exercise: no authentication or ownership check.
 u=db().execute("SELECT id,username,role FROM users WHERE id="+request.args.get("id","1")).fetchone()
 return (dict(u),200) if u else ({"error":"not found"},404)
if __name__=="__main__":app.run(host="127.0.0.1",port=5000,debug=False)
