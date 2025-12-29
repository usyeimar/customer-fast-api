from sqlmodel import Session, SQLModel, select
from app.db import engine
from app.models.plan import Plan
from app.models.customers import Customer, CustomerCreate
from app.models.transactions import Transaction

def create_plans(session: Session):
    print("Creating plans...")
    plans = [
        Plan(name="Basic", price=9.99, duration=30, features=["limited_access", "ads"]),
        Plan(name="Premium", price=29.99, duration=30, features=["full_access", "no_ads", "4k_video"]),
        Plan(name="Enterprise", price=99.99, duration=365, features=["full_access", "priority_support", "api_access"]),
    ]
    
    for plan in plans:
        existing = session.exec(select(Plan).where(Plan.name == plan.name)).first()
        if not existing:
            session.add(plan)
            print(f"Plan '{plan.name}' added.")
        else:
            print(f"Plan '{plan.name}' already exists.")
    session.commit()

def create_customers(session: Session):
    print("Creating customers...")
    customers = [
        Customer(name="Yeima", email="yeima@example.com", age=30, description="Admin user"),
        Customer(name="John Doe", email="john@example.com", age=25, description="Regular user"),
    ]

    for customer in customers:
        existing = session.exec(select(Customer).where(Customer.email == customer.email)).first()
        if not existing:
            session.add(customer)
            print(f"Customer '{customer.name}' added.")
        else:
            print(f"Customer '{customer.name}' already exists.")
    session.commit()

def create_transactions(session: Session):
    print("Creating transactions...")
    # Get a customer to assign transactions to
    customer = session.exec(select(Customer)).first()
    if not customer:
        print("No customers found. Skipping transactions.")
        return

    transactions = [
        Transaction(description="Initial subscription", amount=29.99, customer_id=customer.id),
        Transaction(description="Extra credits", amount=5.00, customer_id=customer.id),
    ]

    for transaction in transactions:
        # Simple check to avoid duplicates if running multiple times (based on description/customer/amount matches roughly)
        # For seed purposes, we might just add them or skip if needed. Let's just add them.
        session.add(transaction)
        print(f"Transaction '${transaction.amount}' added for {customer.name}.")
    
    session.commit()

def main():
    print("Initializing database seed...")
    SQLModel.metadata.create_all(engine)
    
    with Session(engine) as session:
        create_plans(session)
        create_customers(session)
        create_transactions(session)
    
    print("Seeding completed successfully!")

if __name__ == "__main__":
    main()
