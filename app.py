import os, time, pymysql
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

def db():
    for _ in range(10):
        try:
            return pymysql.connect(
                host=os.environ["DB_HOST"], user=os.environ["DB_USER"],
                password=os.environ["DB_PASSWORD"], database=os.environ["DB_NAME"],
                cursorclass=pymysql.cursors.DictCursor, autocommit=True)
        except Exception:
            time.sleep(2)
    raise RuntimeError("database unreachable")

@app.get("/api/health")
def health():
    return {"status": "ok"}

@app.get("/api/items")
def list_items():
    conn = db()
    with conn.cursor() as cur:
        cur.execute("SELECT * FROM items ORDER BY created_at DESC")
        rows = cur.fetchall()
    conn.close()
    for r in rows:
        r["created_at"] = str(r["created_at"])
    return jsonify(rows)

@app.post("/api/items")
def add_item():
    d = request.get_json(force=True)
    if not all(d.get(k) for k in ("title", "location", "status", "contact")):
        return {"error": "missing fields"}, 400
    conn = db()
    with conn.cursor() as cur:
        cur.execute("INSERT INTO items (title,location,status,contact) VALUES (%s,%s,%s,%s)",
                    (d["title"], d["location"], d["status"], d["contact"]))
    conn.close()
    return {"ok": True}, 201

@app.post("/api/items/<int:i>/resolve")
def resolve(i):
    conn = db()
    with conn.cursor() as cur:
        cur.execute("UPDATE items SET resolved=1 WHERE id=%s", (i,))
    conn.close()
    return {"ok": True}
