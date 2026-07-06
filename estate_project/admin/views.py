from sqladmin import ModelView
from estate_project.db.models import UserProfile, Region, City, Property, Images, Review


class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.id, UserProfile.username, UserProfile.email, UserProfile.role, UserProfile.preferred_language]


class RegionAdmin(ModelView, model=Region):
    column_list = [Region.id, Region.region_name]


class CityAdmin(ModelView, model=City):
    column_list = [City.id, City.city_name, City.region_id]


class PropertyAdmin(ModelView, model=Property):
    column_list = [Property.id, Property.title, Property.property_type, Property.address, Property.price,
                   Property.rooms, Property.floor, Property.total_floors, Property.documents, Property.condition_choices,
                   Property.region_id, Property.city_id, Property.seller_id]


class ImagesAdmin(ModelView, model=Images):
    column_list = [Images.id, Images.property_id, Images.images]


class ReviewAdmin(ModelView, model=Review):
    column_list = [Review.id, Review.author_id, Review.seller_id, Review.stars, Review.create_date]