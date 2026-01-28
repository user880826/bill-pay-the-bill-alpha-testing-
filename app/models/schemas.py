from pydantic import BaseModel, Field
from typing import List, Optional




class TripCreate(BaseModel):

    name: str = Field(..., example="東京爆買團", description="行程名稱")
    currency: str = Field("TWD", example="JPY", description="預設幣別")

class JoinTripRequest(BaseModel):

    join_code: str = Field(..., example="A1B2C3", description="6位數邀請碼")



class MemberAddRequest(BaseModel):

    trip_id: str = Field(..., description="目標行程 ID")
    user_id: str = Field(..., description="欲加入的成員 ID")
    role: str = Field("member", example="member", description="角色 (admin/member)")



class ExpenseSplitCreate(BaseModel):


    user_id: str = Field(..., description="分擔者的 User ID")
    amount: float = Field(..., gt=0, description="分擔金額 (必須大於 0)")

class ExpenseCreate(BaseModel):


    trip_id: str = Field(..., description="所屬行程 ID")
    payer_id: str = Field(..., description="先墊錢的人 (金主) ID")
    amount: float = Field(..., gt=0, description="總消費金額")
    currency: str = Field("TWD", description="消費幣別")
    category: str = Field("general", description="消費類別 (例如 food, transport)")
    description: Optional[str] = Field(None, description="備註說明")
    

    splits: List[ExpenseSplitCreate]