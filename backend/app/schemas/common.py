from datetime import date, datetime
from pydantic import BaseModel


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserLogin(BaseModel):
    email: str
    password: str


class UserOut(BaseModel):
    id: int
    name: str
    email: str
    role: str

    class Config:
        from_attributes = True


class MaterialBase(BaseModel):
    name: str
    unit: str
    current_stock: float = 0
    reorder_point: float = 0
    avg_unit_cost: float = 0


class MaterialCreate(MaterialBase):
    pass


class MaterialOut(MaterialBase):
    id: int

    class Config:
        from_attributes = True


class ProductBase(BaseModel):
    sku: str
    name: str
    category: str = "Apparel"
    base_price: float = 0


class ProductCreate(ProductBase):
    pass


class ProductOut(ProductBase):
    id: int

    class Config:
        from_attributes = True


class CustomerCreate(BaseModel):
    name: str
    email: str | None = None
    phone: str | None = None


class CustomerOut(CustomerCreate):
    id: int

    class Config:
        from_attributes = True


class SimulatorInput(BaseModel):
    product_id: int
    quantity: int
    labor_cost_per_unit: float = 1.8
    overhead_cost_per_unit: float = 1.2


class DemandForecastPoint(BaseModel):
    product_id: int
    product_name: str
    avg_monthly_demand: float
    next_month_forecast: float


class ProductionPlanSuggestion(BaseModel):
    product_id: int
    product_name: str
    current_stock: int
    target_stock: int
    suggested_production_qty: int

