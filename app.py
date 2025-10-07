from flask import Flask, jsonify, render_template, request
from flask_pymongo import PyMongo
from bson import ObjectId

from flask_cors import CORS

app = Flask(__name__)
CORS(app)

app = Flask(__name__)
app.config["MONGO_URI"]= "mongodb://localhost:27017/segunda_base_java"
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

    name = data.get("name") # Obtiene los valores de name y email
    email = data.get("email")
    if name and email: #Si se completan ambos campos se guarda en Mongo
        result = mongo.db.users.insert_one({"name": name, "email": email})
        return jsonify({"id": str(result.inserted_id), "name": name, "email": email}),201
    return jsonify({"error": "LLENA TODOS LOS DATOS"}),400 #Si falla, devuelve error 400



#ACTUALIZAR UN USUARIO
@app.route('/api/users/<user_id>', methods=['PUT']) #Define ruta para actualizar según su ID
def update_user(user_id): #Recibe los nuevos datos
    data = request.get_json()
    name = data.get("name")
    email = data.get("email")

    #Actualiza el documento con los nuevos valores
    mongo.db.users.update_one(
        {"_id": ObjectId(user_id)},
        {"$set": {"name": name, "email": email}}
    )
    return jsonify({"id": user_id, "name":name, "email": email}) #Devuelve el usuario actualizado


#ELIMINAR UN USUARIO
@app.route('/api/users/<user_id>', methods=['DELETE'])#Define ruta para eliminar según su ID
def delete_user(user_id): #Elimina el usuario y manda mensaje de confirmación
    mongo.db.users.delete_one({"_id": ObjectId(user_id)})
    return jsonify({"message": "Usuario eliminado"}), 200


@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)
