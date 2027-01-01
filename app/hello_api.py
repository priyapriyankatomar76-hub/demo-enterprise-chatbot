from fastapi import FastAPI
from pydantic import BaseModel
from app.database import get_connection, init_db, get_all_notes, get_note_by_id
init_db()

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello from FastAPI"}

@app.get("/hello/{name}")
def say_hello(name: str):
    return {"greeting": f"Hello, {name}!"}

@app.get("/add/{a}/{b}")
def add(a: int, b:int):
    return {"sum": a + b}

class Note(BaseModel):
    title: str
    content: str
    important: bool

# notes = []

# @app.post("/notes")
# def create_notes(note: Note):
#     notes.append(note)
#     return{"message": "saved", "total notes": len(notes), "note": note}

# @app.get("/notes")
# def get_notes():
#     return notes



from app.database import get_connection, init_db



@app.post("/notes")
def create_note(note: Note):
    conn = get_connection()
    cursor = conn.execute(
        "INSERT INTO notes (title, content, important) VALUES (?, ?, ?)",
        (note.title, note.content, int(note.important)),
    )
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return {"message": "Note saved", "id": new_id}

@app.get("/notes")
def list_notes():
    return get_all_notes()

@app.get("/notes/{note_id}")
def read_note(note_id: int):
    note = get_note_by_id(note_id)
    if note is None:
        return {"error": "Note not found"}
    return note

