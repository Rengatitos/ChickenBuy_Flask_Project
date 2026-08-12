from datetime import date, timedelta
from decimal import Decimal
import random
from uuid import uuid4
from app import create_app
from app.extensions import db
from app.models import User, Product, Inventory, ReplenishmentSetting, Sale, WasteRecord, Role
from app.services.authentication_service import AuthenticationService

import os
import secrets

DEV_PASSWORD = os.getenv('SEED_PASSWORD') or secrets.token_urlsafe(12)
RANDOM_SEED = int(os.getenv('SEED_RANDOM_SEED', '42'))
app = create_app()

with app.app_context():
    db.drop_all()
    db.create_all()

    users = []
    for name, email, role in [
        ('Manager Pollería', 'manager@example.test', Role.POLLERIA_MANAGER),
        ('Manager Inventario', 'inventory@example.test', Role.INVENTORY_MANAGER),
        ('Manager Compras', 'purchasing@example.test', Role.PURCHASING_MANAGER),
    ]:
        users.append(AuthenticationService.create_user(name, email, DEV_PASSWORD, role))

    rng = random.Random(RANDOM_SEED)
    products = [
        ('Pollo entero', 'unidad', 12, 5, 3, 3, 2),
        ('1/4 de pollo', 'unidad', 9, 8, 5, 3, 4),
        ('Papas fritas', 'kg', 6, 5, 4, 3, 2),
        ('Ensalada', 'unidad', 4, 4, 3, 2, 2),
        ('Arroz chaufa', 'kg', 3, 6, 4, 3, 2),
    ]
    today = date.today()
    for index, (name, unit, qty, reorder, analysis, replenish, safety) in enumerate(products):
        p = Product(id=str(uuid4()), name=name, unit=unit, active=True)
        db.session.add(p)
        db.session.flush()
        inventory = Inventory(id=str(uuid4()), product_id=p.id, quantity=qty, reorder_threshold=reorder)
        db.session.add(inventory)
        db.session.add(ReplenishmentSetting(id=str(uuid4()), product_id=p.id, analysis_period_days=analysis * 10, replenishment_days=replenish, safety_stock=safety, stockout_threshold=3))
        analysis_days = analysis * 10
        sales_total = Decimal('0')
        waste_total = Decimal('0')

        for _ in range(rng.randint(5, 9)):
            sale_qty = Decimal(str(rng.randint(1, 6 + index)))
            sale_day = today - timedelta(days=rng.randint(1, analysis_days))
            sales_total += sale_qty
            db.session.add(Sale(
                id=str(uuid4()),
                product_id=p.id,
                quantity=sale_qty,
                sale_date=sale_day,
                recorded_by=users[0].id,
            ))

        for _ in range(rng.randint(1, 4)):
            waste_qty = Decimal(str(rng.randint(0, 3)))
            if waste_qty <= 0:
                continue
            waste_day = today - timedelta(days=rng.randint(1, analysis_days))
            waste_total += waste_qty
            db.session.add(WasteRecord(
                id=str(uuid4()),
                product_id=p.id,
                quantity=waste_qty,
                reason=rng.choice(['Merma de preparación', 'Sobras del servicio', 'Producto dañado']),
                waste_date=waste_day,
                recorded_by=users[0].id,
            ))

        daily_consumption = (sales_total + waste_total) / Decimal(str(analysis_days)) if analysis_days else Decimal('0')
        target_stock = (daily_consumption * Decimal(str(replenish))) + Decimal(str(safety))
        if index % 2 == 0:
            seeded_quantity = max(Decimal('0'), target_stock - Decimal(str(rng.randint(1, 4))))
        else:
            seeded_quantity = max(target_stock + Decimal(str(rng.randint(1, 5))), Decimal(str(qty)))
        inventory.quantity = seeded_quantity

    db.session.commit()
    print('Database seeded.')
    print('Development login for all roles:')
    print('  manager@example.test /', DEV_PASSWORD)
    print('  inventory@example.test /', DEV_PASSWORD)
    print('  purchasing@example.test /', DEV_PASSWORD)
