from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List

app = FastAPI()

class UserCreate(BaseModel):
    nombre: str
    apellido: str
    email: str

class ProductCreate(BaseModel):
    nombre: str
    descripcion: str
    precio: float

users = []
products = []

@app.get("/")
def home():
    return {"message": "API de usuarios y productos funcionando"}

@app.post("/users/")
def create_user(user: UserCreate):
    user_id = len(users) + 1
    new_user = {
        "id": user_id,
        "nombre": user.nombre,
        "apellido": user.apellido,
        "email": user.email
    }
    users.append(new_user)
    return new_user

@app.get("/users/{user_id}")
def get_user(user_id: int):
    for user in users:
        if user["id"] == user_id:
            return user
    raise HTTPException(status_code=404, detail="Usuario no encontrado")

@app.post("/products/")
def create_product(product: ProductCreate):
    product_id = len(products) + 1
    new_product = {
        "id": product_id,
        "nombre": product.nombre,
        "descripcion": product.descripcion,
        "precio": product.precio
    }
    products.append(new_product)
    return new_product

@app.get("/products/")
def list_products():
    return products