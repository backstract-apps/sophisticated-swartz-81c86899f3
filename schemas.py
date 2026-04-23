from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    display_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadCategories(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    display_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class MenuItems(BaseModel):
    category_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    base_price: Optional[float]=None
    is_available: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadMenuItems(BaseModel):
    category_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    base_price: Optional[float]=None
    is_available: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Orders(BaseModel):
    order_number: Optional[str]=None
    customer_name: Optional[str]=None
    status: Optional[str]=None
    items_json: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadOrders(BaseModel):
    order_number: Optional[str]=None
    customer_name: Optional[str]=None
    status: Optional[str]=None
    items_json: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostMenuItems(BaseModel):
    category_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    base_price: Optional[Any]=None
    is_available: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMenuItemsId(BaseModel):
    id: Union[int, float] = Field(...)
    category_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    base_price: Optional[Any]=None
    is_available: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrders(BaseModel):
    order_number: Optional[str]=None
    customer_name: Optional[str]=None
    status: Optional[str]=None
    items_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: Union[int, float] = Field(...)
    order_number: Optional[str]=None
    customer_name: Optional[str]=None
    status: Optional[str]=None
    items_json: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    display_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    slug: Optional[str]=None
    display_order: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetMenuItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_menu_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMenuItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_menu_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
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


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
