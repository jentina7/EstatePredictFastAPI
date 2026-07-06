from datetime import datetime, date
from typing import Optional, List
from pydantic import BaseModel, EmailStr, Field, ConfigDict
from estate_project.db.models import (
    RoleChoices,
    PreferredLanguage,
    ConditionChoices,
)


class UserProfileOutSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    age: Optional[int] = None
    phone_number: Optional[str] = None
    role: RoleChoices
    preferred_language: PreferredLanguage
    date_registered: datetime


class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str

    age: Optional[int] = None
    phone_number: Optional[str] = None


class RegionInputSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    region_name: str


class RegionOutputSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    region_name: str


class CityInputSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    city_name: str
    region_id: int


class CityOutputSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    city_name: str
    region_id: int


class ImagesOutSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    property_id: int
    images: str


class ImageInputSchema(BaseModel):
    property_id: int
    images: str


class PropertyOutSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str
    property_type: str
    address: str
    area: str
    district: str
    price: int
    rooms: int
    floor: int
    total_floors: int
    documents: bool
    condition_choices: ConditionChoices

    region_id: int
    city_id: int
    seller_id: int

    created_date: date

    images: List[ImagesOutSchema]


class PropertyInputSchema(BaseModel):
    title: str
    description: str
    property_type: str
    address: str
    area: str
    district: str
    price: int
    rooms: int
    floor: int
    total_floors: Optional[int] = None
    documents: bool
    condition_choices: ConditionChoices

    region_id: int
    city_id: int


class ReviewOutSchema(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    author_id: int
    seller_id: int
    text: str
    stars: int
    create_date: datetime


class ReviewInputSchema(BaseModel):
    seller_id: int
    text: str
    stars: int = Field(..., ge=1, le=5)


class PredictHouseSchema(BaseModel):
    GrLivArea: int
    YearBuilt: int
    GarageCars: int
    TotalBsmtSF: int
    FullBath: int
    OverallQual: int
    Neighborhood: str