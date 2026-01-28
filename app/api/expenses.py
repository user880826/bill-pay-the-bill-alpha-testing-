from fastapi import APIRouter, HTTPException
from app.core.config import supabase
from app.models.schemas import ExpenseCreate
from app.services.debt_service import DebtService

router = APIRouter(prefix="/expenses", tags=["Expenses"])

@router.post("/")
async def create_expense(expense: ExpenseCreate):

    try:
        exp_data = expense.dict(exclude={'splits'})
        res_exp = supabase.table("expenses").insert(exp_data).execute()
        
        if not res_exp.data:
            raise HTTPException(status_code=500, detail="寫入記帳失敗")
            
        expense_id = res_exp.data[0]['id']
        split_data = [
            {
                "expense_id": expense_id, 
                "user_id": str(s.user_id), 
                "amount": s.amount
            }
            for s in expense.splits
        ]

        supabase.table("expense_splits").insert(split_data).execute()

        return {
            "status": "success", 
            "message": "記帳成功", 
            "expense_id": expense_id
        }
        
    except Exception as e:
        print(f"Error creating expense: {e}")
        raise HTTPException(status_code=500, detail=f"系統錯誤: {str(e)}")

@router.get("/summary/{trip_id}")
async def get_trip_summary(trip_id: str):

    try:
        exp_res = supabase.table("expenses").select("*").eq("trip_id", trip_id).order("created_at", desc=True).execute()
        expenses = exp_res.data

        expense_ids = [e['id'] for e in expenses]
        splits = []
        
        if expense_ids:
            split_res = supabase.table("expense_splits").select("*").in_("expense_id", expense_ids).execute()
            splits = split_res.data
        total_spent = sum(float(e['amount']) for e in expenses)
        
        balances = DebtService.calculate_balances(expenses, splits)
        
        simplified_debts = DebtService.get_simplified_debts(balances)
        
        return {
            "trip_id": trip_id,
            "total_spent": total_spent,
            "balances": balances,
            "suggested_payments": simplified_debts,
            "expenses": expenses 
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))