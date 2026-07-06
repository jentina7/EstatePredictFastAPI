from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from estate_project.db.db import SessionLocal
from estate_project.db.models import Region
from estate_project.db.schema import RegionInputSchema, RegionOutputSchema

region_router = APIRouter(prefix='/region', tags=['Region'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@region_router.post('/', response_model=RegionOutputSchema)
async def create_region(region: RegionInputSchema, db: Session = Depends(get_db)):
    region_db = Region(**region.dict())
    db.add(region_db)
    db.commit()
    db.refresh(region_db)
    return region_db


@region_router.get('/', response_model=List[RegionOutputSchema])
async def list_region(db: Session = Depends(get_db)):
    return db.query(Region).all()


@region_router.get('/{region_id}/', response_model=RegionOutputSchema)
async def detail_region(region_id: int, db: Session = Depends(get_db)):
    region = db.query(Region).filter(Region.id == region_id).first()
    if not region:
        raise HTTPException(detail='Такой региона нет', status_code=400)
    return region


@region_router.put('/{region_id}/', response_model=dict)
async def update_region(region_id: int, region: RegionInputSchema,
                        db: Session = Depends(get_db)):
    region_db = db.query(Region).filter(Region.id == region_id).first()
    if not region_db:
        raise HTTPException(detail='Такого региона нет', status_code=400)

    for region_key, region_value in region.dict().items():
        setattr(region_db, region_key, region_value)

    db.commit()
    db.refresh(region_db)
    return {'message': 'Успешно изменено'}


@region_router.delete('/{region_id}/', response_model=dict)
async def delete_region(region_id: int, db: Session = Depends(get_db)):
    region_db = db.query(Region).filter(Region.id == region_id).first()
    if not region_db:
        raise HTTPException(detail='Такого региона нет', status_code=400)

    db.delete(region_db)
    db.commit()

    return {'message': 'Успешно удалено'}