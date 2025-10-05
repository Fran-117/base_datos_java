from flask import Flask, jsonify, resquest
from flask_pymongo import PyMongo
from bson import ObjectId

app = Flask(__name__)
app.confing["MONGO_URI"]= "mongodb://localhost:27017/segunda_base_java"
mongo = PyMongo(app)


#RUTA PARA OBTENER TODOS LOS USUARIOS
@app.route('/api/users', methods=['GET']) #Define la ruta que responde aa GET
def get_users(): #Obtiene todos los documentos de la colección Users
    users = mongo.db.users.find()
    user_list = [] #Convierte cada user en un diccionario JSON
    for user in users:
        user_list.append({
            "id": str(user["_id"]),
            "name": user["name"],
            "email": user["email"]
        })
    return jsonify(user_list) #Devuelve la lista como JSON



#CREAR UN NUEVO USUARIO
@app.route('/api/users', methods=['POST']) #Define ruta para crear(POST)
def create_user(): #Recibe los datos enviados en formato JSON
    data = request.get_json()
    name = data.get("name")
    email = data.get("email")
    if name and email:
        result = mongo.db.users.insert_one({"name": name, "email": email})
        return jsonify({"id": str(result.inserted_id), "name": name, "email": email}),201
    return jsonify8({"error": "LLENA TODOS LOS DATOS"}),400


    return jsonify(user_list)

