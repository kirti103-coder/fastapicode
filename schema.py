def student_helper(record) -> dict:
    return {
        "id": str(record["_id"]),
        "name": record.get("name"),
        "class_name": record.get("class_name"),
        "subject": record.get("subject"),
        "marks": record.get("marks"),
        "grade": record.get("grade"),
        "pass_fail": record.get("pass_fail"),
        "important": record.get("important", False)
    }