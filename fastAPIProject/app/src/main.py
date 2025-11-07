from fastapi import Depends, FastAPI, UploadFile, File
from typing import List
from models import Product
from config import session, engine
import database_models
from sqlalchemy.orm import Session


api = FastAPI()

#Telling database to create table
database_models.Base.metadata.create_all(bind=engine)

products_list = [
    Product(id=1, name='Pixel 7pro', description='A smartphone by Google', price=50000, quantity=7),
    Product(id=2, name='Pixel 8pro', description='A smartphone by Google', price=70000, quantity=8),
    Product(id=3, name='iPhone 17pro Max', description='The latest and greatest from Apple', price=190000, quantity=10),
    Product(id=4, name='Samsung Galaxy S25 Ultra', description="Samsungs's latest and greatest" , price=120000, quantity=4)
]

def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()    


#Initializing Database
def init_db():
    db = session()
    count = db.query(database_models.Product).count
    if count==0:
        for product in products_list:
            db.add(database_models.Product(**product.model_dump()))
        db.commit()
init_db()


@api.get('/')
def greet():
    return("Welcome to FastAPI project Home")

@api.get('/products')
def get_all_products(db:Session = Depends(get_db)):
    
    db_products = db.query(database_models.Product).all()
    return db_products



@api.get('/products/{product_id}')
def get_single_product(product_id : int, db:Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id==product_id).first()
    if db_product:
        return db_product
    return("No Product found")



@api.post('/products')
def add_product(product : Product, db : Session = Depends(get_db)):
    db.add(database_models.Product(**product.model_dump()))
    db.commit()
    
    return (
        "Product added successfully", \
        product
    )



@api.put('/products/{product_id}')
def update_product(product_id: int, product: Product, db : Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id==product_id).first()
    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity
        db.commit()
        return ("Product Updated successfully")
    else:
        return ("Product not in inventory")



@api.delete('/products/{product_id}')
def delete_product(product_id: int, db : Session = Depends(get_db)):
    db_product = db.query(database_models.Product).filter(database_models.Product.id==product_id).first()
    if db_product:
        db.delete(db_product)
        db.commit()
        return ("Product deleted successfully")
    else:
        return ("No product found")
    


#Upload single file

@api.post("/uploadfiles")
def upload_single_file(file : UploadFile = File(...)):
    return {"filename": file.filename}



# # Uploading Multiple Files

# @api.post("/upload/multiplefiles")
# def upload_files(files : List[UploadFile] = File(...)):
#     return {"filename": [file.filename for file in files]}

# Saving uploaded file

@api.post("/savefiles")
def save_upload_file(file : UploadFile = File(...)):
    with open (f'/home/bs00858/FastApiProject/src/uploads/{file.filename}', 'wb') as f:
        f.write(file.file.read())
    return {"message" : f"File '{file.filename}' saved successfully"}






