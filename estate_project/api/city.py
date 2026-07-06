from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from estate_project.db.db import SessionLocal
from estate_project.db.models import City
from estate_project.db.schema import CityInputSchema, CityOutputSchema

city_router = APIRouter(prefix='/city', tags=['City'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@city_router.post('/', response_model=CityOutputSchema)
async def create_city(city: CityInputSchema, db: Session = Depends(get_db)):
    city_db = City(**city.dict())
    db.add(city_db)
    db.commit()
    db.refresh(city_db)
    return city_db


@city_router.get('/', response_model=List[CityOutputSchema])
async def list_city(db: Session = Depends(get_db)):
    return db.query(City).all()


@city_router.get('/{city_id}/', response_model=CityOutputSchema)
async def detail_city(city_id: int, db: Session = Depends(get_db)):
    city = db.query(City).filter(City.id == city_id).first()
    if not city:
        raise HTTPException(detail='Такого города нет', status_code=400)
    return city


@city_router.put('/{city_id}/', response_model=dict)
async def update_city(city_id: int, city: CityInputSchema,
                      db: Session = Depends(get_db)):
    city_db = db.query(City).filter(City.id == city_id).first()
    if not city_db:
        raise HTTPException(detail='Такого города нет', status_code=400)

    for city_key, city_value in city.dict().items():
        setattr(city_db, city_key, city_value)

    db.commit()
    db.refresh(city_db)
    return {'message': 'Успешно изменено'}


@city_router.delete('/{city_id}/', response_model=dict)
async def delete_city(city_id: int, db: Session = Depends(get_db)):
    city_db = db.query(City).filter(City.id == city_id).first()
    if not city_db:
        raise HTTPException(detail='Такого города нет', status_code=400)

    db.delete(city_db)
    db.commit()

    return {'message': 'Успешно удалено'}