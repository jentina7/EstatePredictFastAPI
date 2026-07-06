import uvicorn
from fastapi import FastAPI
from estate_project.api import users, review, region, property, city, image, predict
from estate_project.admin.setup import setup_admin


estate_project = FastAPI(title='Estate Predict')

estate_project.include_router(users.users_router)
estate_project.include_router(region.region_router)
estate_project.include_router(city.city_router)
estate_project.include_router(property.property_router)
estate_project.include_router(image.image_router)
estate_project.include_router(review.review_router)
estate_project.include_router(predict.predict_router)
setup_admin(estate_project)



if __name__ =='__main__':
    uvicorn.run(estate_project, host='127.0.0.1', port=8002)

