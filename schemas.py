from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class AppOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    customer_name: Optional[str]=None
    scrub_specs: Optional[str]=None
    embroidery_specs: Optional[str]=None
    total_price: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAppOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    customer_name: Optional[str]=None
    scrub_specs: Optional[str]=None
    embroidery_specs: Optional[str]=None
    total_price: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ScrubOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    customer_name: str
    cell_number: Optional[str]=None
    mailing_address: Optional[str]=None
    gender: Optional[str]=None
    top_size: Optional[str]=None
    bottom_size: Optional[str]=None
    color: Optional[str]=None
    num_pairs: Optional[Union[int, float]]=None
    embroidery_text: Optional[str]=None
    embroidery_designation: Optional[str]=None
    embroidery_logo: Optional[str]=None
    price_per_set: Optional[float]=None
    embroidery_cost: Optional[float]=None
    delivery_fees: Optional[float]=None
    total_price: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadScrubOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    customer_name: str
    cell_number: Optional[str]=None
    mailing_address: Optional[str]=None
    gender: Optional[str]=None
    top_size: Optional[str]=None
    bottom_size: Optional[str]=None
    color: Optional[str]=None
    num_pairs: Optional[Union[int, float]]=None
    embroidery_text: Optional[str]=None
    embroidery_designation: Optional[str]=None
    embroidery_logo: Optional[str]=None
    price_per_set: Optional[float]=None
    embroidery_cost: Optional[float]=None
    delivery_fees: Optional[float]=None
    total_price: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostScrubOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    customer_name: str = Field(..., max_length=255)
    cell_number: Optional[str]=None
    mailing_address: Optional[str]=None
    gender: Optional[str]=None
    top_size: Optional[str]=None
    bottom_size: Optional[str]=None
    color: Optional[str]=None
    num_pairs: Optional[Union[int, float]]=None
    embroidery_text: Optional[str]=None
    embroidery_designation: Optional[str]=None
    embroidery_logo: Optional[str]=None
    price_per_set: Optional[Any]=None
    embroidery_cost: Optional[Any]=None
    delivery_fees: Optional[Any]=None
    total_price: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutScrubOrdersId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    customer_name: str = Field(..., max_length=255)
    cell_number: Optional[str]=None
    mailing_address: Optional[str]=None
    gender: Optional[str]=None
    top_size: Optional[str]=None
    bottom_size: Optional[str]=None
    color: Optional[str]=None
    num_pairs: Optional[Union[int, float]]=None
    embroidery_text: Optional[str]=None
    embroidery_designation: Optional[str]=None
    embroidery_logo: Optional[str]=None
    price_per_set: Optional[Any]=None
    embroidery_cost: Optional[Any]=None
    delivery_fees: Optional[Any]=None
    total_price: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAppOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    customer_name: Optional[str]=None
    scrub_specs: Optional[str]=None
    embroidery_specs: Optional[str]=None
    total_price: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAppOrdersId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Optional[Union[int, float]]=None
    customer_name: Optional[str]=None
    scrub_specs: Optional[str]=None
    embroidery_specs: Optional[str]=None
    total_price: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetScrubOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_scrub_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteScrubOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_scrub_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAppOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_app_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAppOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_app_orders_id"""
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
