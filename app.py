from fastapi import FastAPI 
import pandas as pd 
import os 
 
app = FastAPI(title="Red Diploma Service") 
 
CSV_FILE = "graduates.csv" 
 
def load_data(): 
    if os.path.exists(CSV_FILE): 
        return pd.read_csv(CSV_FILE, encoding='utf-8') 
    else: 
        data = { 
            "full_name": ["Анна Ковалёва", "Иван Соколов", "Ольга Петрова", "Пётр Сидоров", "Мария Волкова"], 
            "faculty": ["ИБ", "АСУ", "ЗАС", "КБ", "ЗАС"], 
            "avg_grade": [4.9, 4.7, 4.5, 4.2, 4.95], 
            "has_publications": ["Да", "Нет", "Да", "Нет", "Да"], 
            "has_olympiads": ["Да", "Да", "Нет", "Нет", "Да"], 
            "course": [4, 4, 4, 4, 3] 
        } 
        df = pd.DataFrame(data) 
        df.to_csv(CSV_FILE, index=False) 
        return df 
 
df = load_data() 
 
def is_red_diploma_candidate(row): 
    grade = row["avg_grade"] 
    publications = row["has_publications"] == "Да" 
    olympiads = row["has_olympiads"] == "Да" 
    if grade  return True 
    if grade  and publications: return True 
    if grade  and olympiads: return True 
    return False 
 
@app.get("/") 
def root(): 
    return {"service": "Red Diploma Service", "message": "Я получу красный диплом!"} 
 
@app.get("/health") 
def health(): 
    return {"status": "healthy"} 
 
@app.get("/students") 
def students(): 
    return {"total": len(df), "students": df.to_dict(orient="records")} 
 
@app.get("/candidates") 
def candidates(): 
    df["is_candidate"] = df.apply(is_red_diploma_candidate, axis=1) 
    result = df[df["is_candidate"] == True] 
    return {"total": len(result), "candidates": result.to_dict(orient="records")} 
