from calculator import add,substract
from  pydantic  import BaseModel,Field
import asyncio
suppliers =[{"id":10 },
            {"id":11 },
            {"id":12 }]
class SupplierRisk(BaseModel):
    supplier_id:str
    risk_score: float=Field(...,gt=0,lt=1,description="Risk score must be between 0 and 1")
    explanation:str
    requires_approval:bool

risk = SupplierRisk (
    supplier_id = 'thisis supplier risk model',
    risk_score = 0.5,
    explanation = 'sdasd',
    requires_approval=True
)

async def main():
    await asyncio.sleep(3)
    print(add(29,23))
    print(substract(10,18))
    print(risk.model_dump())

    for i in range(6):
        if i ==2:
            break
        print(i)
    for supplier in suppliers:
        if(supplier["id"] %2 == 0):
            print(supplier["id"])
if __name__ == "__main__":
    asyncio.run(main())

