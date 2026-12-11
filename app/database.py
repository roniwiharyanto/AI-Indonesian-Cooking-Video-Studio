import sqlite3, json, os
from datetime import datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")
DB_PATH = os.path.join(DATA_DIR, "cooking_studio.db")

def connect():
    os.makedirs(DATA_DIR, exist_ok=True)
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with connect() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            category TEXT,
            platform TEXT,
            duration INTEGER,
            payload TEXT NOT NULL,
            created_at TEXT,
            updated_at TEXT
        )""")

def list_projects():
    with connect() as con:
        rows = con.execute("SELECT * FROM projects ORDER BY updated_at DESC").fetchall()
    result=[]
    for row in rows:
        payload=json.loads(row["payload"])
        payload.update({"id":row["id"],"name":row["name"],"category":row["category"],"platform":row["platform"],"duration":row["duration"],"updated_at":row["updated_at"]})
        result.append(payload)
    return result

def get_project(pid):
    with connect() as con:
        row=con.execute("SELECT * FROM projects WHERE id=?",(pid,)).fetchone()
    if not row: return None
    payload=json.loads(row["payload"])
    payload.update({"id":row["id"],"name":row["name"],"category":row["category"],"platform":row["platform"],"duration":row["duration"],"updated_at":row["updated_at"]})
    return payload

def save_project(data):
    now=datetime.now().isoformat(timespec="seconds")
    payload=dict(data)
    pid=payload.pop("id",None)
    name=payload.get("name","Untitled")
    category=payload.get("category","")
    platform=payload.get("platform","")
    duration=int(payload.get("duration",45))
    payload_json=json.dumps(payload,ensure_ascii=False)
    with connect() as con:
        if pid:
            con.execute("UPDATE projects SET name=?,category=?,platform=?,duration=?,payload=?,updated_at=? WHERE id=?",
                        (name,category,platform,duration,payload_json,now,pid))
            return pid
        cur=con.execute("INSERT INTO projects(name,category,platform,duration,payload,created_at,updated_at) VALUES(?,?,?,?,?,?,?)",
                        (name,category,platform,duration,payload_json,now,now))
        return cur.lastrowid

def delete_project(pid):
    with connect() as con:
        con.execute("DELETE FROM projects WHERE id=?",(pid,))

def update_task(pid, task, value):
    p=get_project(pid)
    if not p: return
    p.setdefault("tasks",{})[task]=bool(value)
    save_project(p)
