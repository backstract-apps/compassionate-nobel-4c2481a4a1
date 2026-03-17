from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    activity_level: Optional[str]=None
    dietary_preference: Optional[str]=None
    current_weight: Optional[float]=None
    target_weight: Optional[float]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    activity_level: Optional[str]=None
    dietary_preference: Optional[str]=None
    current_weight: Optional[float]=None
    target_weight: Optional[float]=None
    class Config:
        from_attributes = True


class Recipes(BaseModel):
    title: Optional[str]=None
    instructions: Optional[str]=None
    ingredients_json: Optional[str]=None
    macros_json: Optional[str]=None
    calories: Optional[Union[int, float]]=None


class ReadRecipes(BaseModel):
    title: Optional[str]=None
    instructions: Optional[str]=None
    ingredients_json: Optional[str]=None
    macros_json: Optional[str]=None
    calories: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class MealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    plan_date_dt: Optional[Any]=None
    meal_type: Optional[str]=None
    is_completed: Optional[Union[int, float]]=None


class ReadMealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    plan_date_dt: Optional[Any]=None
    meal_type: Optional[str]=None
    is_completed: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class WeightLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    weight: Optional[float]=None
    log_date_dt: Optional[Any]=None


class ReadWeightLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    weight: Optional[float]=None
    log_date_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostRecipes(BaseModel):
    title: Optional[str]=None
    instructions: Optional[str]=None
    ingredients_json: Optional[str]=None
    macros_json: Optional[str]=None
    calories: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutRecipesId(BaseModel):
    id: Union[int, float] = Field(...)
    title: Optional[str]=None
    instructions: Optional[str]=None
    ingredients_json: Optional[str]=None
    macros_json: Optional[str]=None
    calories: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostMealPlans(BaseModel):
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    plan_date_dt: Optional[str]=None
    meal_type: Optional[str]=None
    is_completed: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutMealPlansId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    recipe_id: Optional[Union[int, float]]=None
    plan_date_dt: Optional[str]=None
    meal_type: Optional[str]=None
    is_completed: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostWeightLogs(BaseModel):
    user_id: Optional[Union[int, float]]=None
    weight: Optional[Any]=None
    log_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWeightLogsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    weight: Optional[Any]=None
    log_date_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    activity_level: Optional[str]=None
    dietary_preference: Optional[str]=None
    current_weight: Optional[Any]=None
    target_weight: Optional[Any]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    activity_level: Optional[str]=None
    dietary_preference: Optional[str]=None
    current_weight: Optional[Any]=None
    target_weight: Optional[Any]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuth2faEmailLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuth2faEmailVerify(BaseModel):
    email: str = Field(..., max_length=100)
    otp: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuth2faEmailRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetRecipesIdQueryParams(BaseModel):
    """Query parameter validation for get_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRecipesIdQueryParams(BaseModel):
    """Query parameter validation for delete_recipes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for get_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMealPlansIdQueryParams(BaseModel):
    """Query parameter validation for delete_meal_plans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWeightLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_weight_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWeightLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_weight_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
