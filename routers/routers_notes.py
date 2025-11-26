from fastapi import APIRouter, HTTPException
from bson import ObjectId
from database import students_records
from model import StudentNote
from schema import student_helper

router = APIRouter(prefix="/notes", tags=["Notes"])


# CREATE
@router.post("/")
def create_note(note: StudentNote):
    data = note.model_dump()
    result = students_records.insert_one(data)
    new = students_records.find_one({"_id": result.inserted_id})
    return student_helper(new)
#pushing code


# GET ALL
@router.get("/")
def get_all_notes():
    try:
        records = students_records.find()
        notes = []

        for record in records:
            notes.append(student_helper(record))

        return notes

    except Exception as e:
        return {"error": str(e)}



# GET ONE
@router.get("/{note_id}")
def get_note(note_id: str):
    if not ObjectId.is_valid(note_id):
        raise HTTPException(400, "Invalid ID")
    note = students_records.find_one({"_id": ObjectId(note_id)})
    if not note:
        raise HTTPException(404, "Note not found")
    return student_helper(note)


# PUT (full update)
@router.put("/{note_id}")
def update_note(note_id: str, note: StudentNote):
    if not ObjectId.is_valid(note_id):
        raise HTTPException(400, "Invalid ID")
    data = note.model_dump()
    updated = students_records.update_one(
        {"_id": ObjectId(note_id)}, {"$set": data}
    )
    if updated.matched_count == 0:
        raise HTTPException(404, "Note not found")
    new = students_records.find_one({"_id": ObjectId(note_id)})
    return student_helper(new)


# PATCH (partial update)
@router.patch("/{note_id}")
def patch_note(note_id: str, note: dict):
    if not ObjectId.is_valid(note_id):
        raise HTTPException(400, "Invalid ID")

    updated = students_records.update_one(
        {"_id": ObjectId(note_id)}, {"$set": note}
    )

    if updated.matched_count == 0:
        raise HTTPException(404, "Note not found")

    new = students_records.find_one({"_id": ObjectId(note_id)})
    return student_helper(new)


# DELETE
@router.delete("/{note_id}")
def delete_note(note_id: str):
    if not ObjectId.is_valid(note_id):
        raise HTTPException(400, "Invalid ID")

    deleted = students_records.delete_one({"_id": ObjectId(note_id)})

    if deleted.deleted_count == 0:
        raise HTTPException(404, "Note not found")

    return {"message": "Note deleted"}