import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from pymongo import MongoClient

app = Flask(__name__)
CORS(app) # Permite que Vue se conecte desde su contenedor

# Conexión usando la variable de entorno de Docker
mongo_uri = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
client = MongoClient(mongo_uri)
db = client.get_default_database()
wishlist_collection = db["items"]

@app.route('/api/wishlist', methods=['GET'])
def get_wishlist():
    try:
        
        raw_items = list(wishlist_collection.find({}, {"_id": 0}))
        
        #
        sanitized_items = []
        for item in raw_items:
            sanitized_items.append({
                "product_id": item.get("product_id", "UNKNOWN"),
                "product_name": item.get("product_name", "Producto sin nombre"),
                "price": float(item.get("price", 0.0))
            })
            
        return jsonify(sanitized_items), 200
    except Exception as e:
        return jsonify({"error": f"Error en la base de datos: {str(e)}"}), 500
    
@app.route('/api/wishlist', methods=['POST'])
def add_to_wishlist():
    data = request.json
    if not data or 'product_name' not in data or 'price' not in data:
        return jsonify({"error": "Datos incompletos"}), 400
    
    new_item = {
        "product_id": data.get("product_id"),
        "product_name": data["product_name"],
        "price": data["price"],
        "store_url": data.get("store_url", "")
    }
    wishlist_collection.insert_one(new_item)
    return jsonify({"message": "Producto añadido a la wishlist"}), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000) # host='0.0.0.0' le dice a Flask que escuche peticiones en TODAS las interfaces de red del contenedor.