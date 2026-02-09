 
from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel 
from typing import List 

from database import SessionLocal, engine 
from models import Base, Note as NoteModel 

Base.metadata.create_all(bind=engine)

app = FastAPI()
class Note(BaseModel): 
    id: int 
    title: str 
    content: str
    
    class Config: 
        orm_mode = True

def get_db(): 
    db = SessionLocal() 
    try: 
        yield db 
    finally: 
        db.close()

@app.post("/notes/", response_model=Note)
def create_note(note: Note, db: Session = Depends(get_db)):
    db_note = NoteModel(id=note.id, title=note.title, content=note.content) 
    existing = db.query(NoteModel).filter(NoteModel.id == note.id).first() 
    if existing: 
        raise HTTPException(status_code=400, detail="Note with this ID already exists") 
    db.add(db_note) 
    db.commit() 
    db.refresh(db_note) 
    return db_note


@app.get("/notes/", response_model=List[Note]) 
def get_notes(db: Session = Depends(get_db)): 
    return db.query(NoteModel).all()

@app.get("/notes/{note_id}", response_model=Note) 
def get_note(note_id: int, db: Session = Depends(get_db)): 
    note = db.query(NoteModel).filter(NoteModel.id == note_id).first() 
    if not note: 
        raise HTTPException(status_code=404, detail="Note not found") 
    return note

@app.put("/notes/{note_id}", response_model=Note) 
def update_note(note_id: int, updated_note: Note, db: Session = Depends(get_db)): 
    note = db.query(NoteModel).filter(NoteModel.id == note_id).first() 
    if not note: 
        raise HTTPException(status_code=404, detail="Note not found") 
    note.title = updated_note.title 
    note.content = updated_note.content 
    db.commit() 
    db.refresh(note) 
    return note


@app.delete("/notes/{note_id}") 
def delete_note(note_id: int, db: Session = Depends(get_db)): 
    note = db.query(NoteModel).filter(NoteModel.id == note_id).first() 
    if not note: 
        raise HTTPException(status_code=404, detail="Note not found") 
    db.delete(note) 
    db.commit() 
    return {"message": "Note deleted successfully"}



