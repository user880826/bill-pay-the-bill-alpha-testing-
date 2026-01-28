import random
import string
from fastapi import APIRouter, HTTPException
from app.core.config import supabase
from app.models.schemas import TripCreate, JoinTripRequest, MemberAddRequest
from pydantic import BaseModel

router = APIRouter(prefix="/trips", tags=["Trips"])


class MemberUpdate(BaseModel):
    new_user_id: str

def generate_join_code(length=6):
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=length))

@router.post("/")
async def create_trip(trip: TripCreate, user_id: str):
    join_code = generate_join_code()
    trip_data = {
        "name": trip.name, "currency": trip.currency, "join_code": join_code, "created_by": user_id
    }
    res = supabase.table("trips").insert(trip_data).execute()
    if not res.data: raise HTTPException(status_code=500, detail="建立行程失敗")
    trip_id = res.data[0]['id']
    try:
        supabase.table("trip_members").insert({"trip_id": trip_id, "user_id": user_id, "role": "admin"}).execute()
    except Exception as e: print(f"Error adding member: {e}")
    return {"status": "success", "trip_id": trip_id, "join_code": join_code, "message": "行程建立成功！"}

@router.post("/join")
async def join_trip(request: JoinTripRequest, user_id: str):
    trip_res = supabase.table("trips").select("id").eq("join_code", request.join_code).execute()
    if not trip_res.data: raise HTTPException(status_code=404, detail="無效的邀請碼")
    trip_id = trip_res.data[0]['id']
    try:
        supabase.table("trip_members").insert({"trip_id": trip_id, "user_id": user_id, "role": "member"}).execute()
        return {"status": "success", "trip_id": trip_id, "message": "成功加入行程！"}
    except Exception: return {"status": "success", "trip_id": trip_id, "message": "您已在行程中"}

@router.post("/members")
async def add_member(request: MemberAddRequest):
    try:
        supabase.table("trip_members").insert({
            "trip_id": request.trip_id, "user_id": request.user_id, "role": request.role
        }).execute()
        return {"status": "success", "message": f"已將 {request.user_id} 加入行程"}
    except Exception as e:
        print(f"Error adding member: {e}")
        return {"status": "error", "message": "該成員已在行程中或發生錯誤"}

@router.get("/{trip_id}/members")
async def get_trip_members(trip_id: str):
    try:
        res = supabase.table("trip_members").select("user_id, role").eq("trip_id", trip_id).execute()
        return {"status": "success", "members": res.data}
    except Exception as e: raise HTTPException(status_code=500, detail=str(e))


@router.put("/{trip_id}/members/{old_user_id}")
async def update_member(trip_id: str, old_user_id: str, update: MemberUpdate):
    """
    成員更名：將舊成員的資料 (記帳、分帳、行程所有權) 全部轉移給新 ID，並刪除舊成員。
    """
    new_user_id = update.new_user_id
    
    try:

        check = supabase.table("trip_members").select("*").eq("trip_id", trip_id).eq("user_id", new_user_id).execute()
        if not check.data:
            supabase.table("trip_members").insert({
                "trip_id": trip_id, "user_id": new_user_id, "role": "member"
            }).execute()


        supabase.table("expenses").update({"payer_id": new_user_id}) \
            .eq("trip_id", trip_id).eq("payer_id", old_user_id).execute()


        exp_res = supabase.table("expenses").select("id").eq("trip_id", trip_id).execute()
        trip_expense_ids = [e['id'] for e in exp_res.data]
        
        if trip_expense_ids:
            supabase.table("expense_splits").update({"user_id": new_user_id}) \
                .in_("expense_id", trip_expense_ids).eq("user_id", old_user_id).execute()


        supabase.table("trips").update({"created_by": new_user_id}) \
            .eq("id", trip_id).eq("created_by", old_user_id).execute()


        supabase.table("trip_members").delete() \
            .eq("trip_id", trip_id).eq("user_id", old_user_id).execute()

        return {"status": "success", "message": f"已將資料從 {old_user_id} 完整轉移至 {new_user_id} 並刪除舊帳號"}

    except Exception as e:
        print(f"Error updating member: {e}")
        raise HTTPException(status_code=500, detail=f"更名失敗: {str(e)}")