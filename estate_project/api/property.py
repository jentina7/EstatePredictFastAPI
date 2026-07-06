from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from estate_project.db.db import SessionLocal
from estate_project.db.models import Property
from estate_project.db.schema import PropertyOutSchema, PropertyInputSchema

property_router = APIRouter(prefix='/property', tags=['Property'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@property_router.post('/', response_model=PropertyOutSchema)
async def create_property(property: PropertyInputSchema, db: Session = Depends(get_db)):
    property_db = Property(**property.dict())
    db.add(property_db)
    db.commit()
    db.refresh(property_db)
    return property_db


@property_router.get('/', response_model=List[PropertyOutSchema])
async def list_property(db: Session = Depends(get_db)):
    return db.query(Property).all()


@property_router.get('/{property_id}/', response_model=PropertyOutSchema)
async def detail_property(property_id: int, db: Session = Depends(get_db)):
    property_obj = db.query(Property).filter(Property.id == property_id).first()
    if not property_obj:
        raise HTTPException(detail='Такого объекта недвижимости нет', status_code=400)
    return property_obj


@property_router.put('/{property_id}/', response_model=dict)
async def update_property(property_id: int, property: PropertyInputSchema,
                          db: Session = Depends(get_db)):
    property_db = db.query(Property).filter(Property.id == property_id).first()
    if not property_db:
        raise HTTPException(detail='Такого объекта недвижимости нет', status_code=400)

    for property_key, property_value in property.dict().items():
        setattr(property_db, property_key, property_value)

    db.commit()
    db.refresh(property_db)
    return {'message': 'Успешно изменено'}


@property_router.delete('/{property_id}/', response_model=dict)
async def delete_property(property_id: int, db: Session = Depends(get_db)):
    property_db = db.query(Property).filter(Property.id == property_id).first()
    if not property_db:
        raise HTTPException(detail='Такого объекта недвижимости нет', status_code=400)

    db.delete(property_db)
    db.commit()

    return {'message': 'Успешно удалено'}