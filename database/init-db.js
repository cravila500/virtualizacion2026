db = db.getSiblingDB('wishlist_db');

db.createCollection('items');


db.items.insertMany([
  {
    "product_id": "PROD-INITIAL-01",
    "product_name": "Audífonos Inalámbricos Sony WH-1000XM4",
    "price Q": 3533.00
  },
  {
    "product_id": "PROD-INITIAL-02",
    "product_name": "Monitor Gamer Gigabyte 27\" 144Hz",
    "price Q": 1850.00
  },
  {
    "product_id": "PROD-INITIAL-03",
    "product_name": "Teclado Mecánico Logitech G Pro X",
    "price Q":1598.00
  }
]);
