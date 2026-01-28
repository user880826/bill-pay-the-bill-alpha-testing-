from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import trips, expenses
from app.core.config import supabase

app = FastAPI(title="記帳狗勾 - Bill pay the Bill API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"], 
    allow_headers=["*"], 
)

app.include_router(trips.router)    
app.include_router(expenses.router) 


@app.get("/")
def read_root():
    return {"status": "online", "message": "ok"}

@app.get("/test-db")
async def test_db_connection():
    try:

        response = supabase.table("profiles").select("*").limit(1).execute()
        return {"status": "success", "message": "successfully connected", "data": response.data}
    except Exception as e:
        return {"status": "error", "message": f"connecting failed: {str(e)}"}