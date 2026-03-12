from datetime import date, datetime

from sqlalchemy.orm import Session

from app.database.session import Base, SessionLocal, engine
from app.models.entities import (
    Role,
    BillOfMaterial,
    Color,
    Customer,
    InventoryProduct,
    Material,
    Order,
    OrderItem,
    Product,
    Sale,
    Size,
    Supplier,
    User,
)
from app.utils.security import hash_password

Base.metadata.create_all(bind=engine)


def run_seed(db: Session):
    if db.query(User).count() > 0:
        return

    users = [
        User(name="Admin", email="admin@factory.local", password_hash=hash_password("admin123"), role=Role.administrator),
        User(name="Manager", email="manager@factory.local", password_hash=hash_password("manager123"), role=Role.manager),
        User(name="Operator", email="operator@factory.local", password_hash=hash_password("operator123"), role=Role.operator),
    ]

    suppliers = [Supplier(name="Cotton Source Ltd"), Supplier(name="Textile Pro")]
    materials = [
        Material(name="Cotton Fabric", unit="meter", current_stock=1200, reorder_point=300, avg_unit_cost=3.4),
        Material(name="Thread", unit="cone", current_stock=250, reorder_point=50, avg_unit_cost=1.1),
        Material(name="Button", unit="piece", current_stock=4000, reorder_point=800, avg_unit_cost=0.08),
    ]
    products = [
        Product(sku="TSH-001", name="Classic T-Shirt", category="Tops", base_price=14.99),
        Product(sku="HDY-002", name="Basic Hoodie", category="Outerwear", base_price=34.99),
    ]
    colors = [Color(name="Black"), Color(name="White"), Color(name="Navy")]
    sizes = [Size(name="S"), Size(name="M"), Size(name="L")]

    db.add_all(users + suppliers + materials + products + colors + sizes)
    db.flush()

    boms = [
        BillOfMaterial(product_id=products[0].id, material_id=materials[0].id, quantity_per_unit=1.2, waste_percent=3),
        BillOfMaterial(product_id=products[0].id, material_id=materials[1].id, quantity_per_unit=0.03, waste_percent=1),
        BillOfMaterial(product_id=products[1].id, material_id=materials[0].id, quantity_per_unit=1.8, waste_percent=4),
        BillOfMaterial(product_id=products[1].id, material_id=materials[1].id, quantity_per_unit=0.05, waste_percent=2),
    ]

    inventory = [
        InventoryProduct(product_id=products[0].id, color_id=colors[0].id, size_id=sizes[1].id, quantity=60),
        InventoryProduct(product_id=products[1].id, color_id=colors[2].id, size_id=sizes[2].id, quantity=20),
    ]

    customer = Customer(name="Urban Style Store", email="buyer@urbanstyle.com", phone="+1-555-100")
    db.add(customer)
    db.flush()

    order = Order(customer_id=customer.id, order_date=datetime.utcnow(), status="confirmed")
    db.add(order)
    db.flush()

    items = [
        OrderItem(order_id=order.id, product_id=products[0].id, quantity=120, unit_price=14.99),
        OrderItem(order_id=order.id, product_id=products[1].id, quantity=45, unit_price=34.99),
    ]
    sale = Sale(order_id=order.id, total_amount=120 * 14.99 + 45 * 34.99)

    db.add_all(boms + inventory + items + [sale])
    db.commit()


if __name__ == "__main__":
    with SessionLocal() as session:
        run_seed(session)
        print("Seed data inserted")
