from .views import *
from fastapi import FastAPI
from sqladmin import Admin
from estate_project.db.db import engine


def setup_admin(estate_project: FastAPI):
    admin = Admin(estate_project, engine)
    admin.add_view(UserProfileAdmin)
    admin.add_view(RegionAdmin)
    admin.add_view(CityAdmin)
    admin.add_view(PropertyAdmin)
    admin.add_view(ImagesAdmin)
    admin.add_view(ReviewAdmin)