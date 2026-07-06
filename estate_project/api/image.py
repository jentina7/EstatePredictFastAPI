from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from estate_project.db.db import SessionLocal
from estate_project.db.models import Images
from estate_project.db.schema import ImagesOutSchema, ImageInputSchema

image_router = APIRouter(prefix='/image', tags=['Images'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@image_router.post('/', response_model=ImagesOutSchema)
async def create_image(image: ImageInputSchema, db: Session = Depends(get_db)):
    image_db = Images(**image.dict())
    db.add(image_db)
    db.commit()
    db.refresh(image_db)
    return image_db


@image_router.get('/', response_model=List[ImagesOutSchema])
async def list_image(db: Session = Depends(get_db)):
    return db.query(Images).all()


@image_router.get('/{image_id}/', response_model=ImagesOutSchema)
async def detail_image(image_id: int, db: Session = Depends(get_db)):
    image = db.query(Images).filter(Images.id == image_id).first()
    if not image:
        raise HTTPException(detail='Такой картинки нет', status_code=400)
    return image


@image_router.put('/{image_id}/', response_model=dict)
async def update_image(image_id: int, image: ImageInputSchema, db: Session = Depends(get_db)):
    image_db = db.query(Images).filter(Images.id == image_id).first()
    if not image_db:
        raise HTTPException(detail='Такой картинки нет', status_code=400)

    for key, value in image.dict().items():
        setattr(image_db, key, value)

    db.commit()
    db.refresh(image_db)
    return {'message': 'Успешно изменено'}


@image_router.delete('/{image_id}/', response_model=dict)
async def delete_image(image_id: int, db: Session = Depends(get_db)):
    image_db = db.query(Images).filter(Images.id == image_id).first()
    if not image_db:
        raise HTTPException(detail='Такой картинки нет', status_code=400)

    db.delete(image_db)
    db.commit()

    return {'message': 'Успешно удалено'}