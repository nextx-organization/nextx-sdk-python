from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="DeletedCustomerDto")



@_attrs_define
class DeletedCustomerDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    customer_code: None | str | Unset = UNSET
    """ Mã khách hàng """
    crm_contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    full_name: None | str | Unset = UNSET
    """ Họ và tên """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    email: None | str | Unset = UNSET
    """ Địa chỉ email """
    customer_type: None | str | Unset = UNSET
    """ Loại khách """
    customer_group_name: None | str | Unset = UNSET
    """ Tên nhóm khách """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    total_debt: float | Unset = UNSET
    """ Tổng nợ, VND """
    debt_limit: float | Unset = UNSET
    """ Hạn mức nợ, VND """
    total_orders: int | Unset = UNSET
    """ Tổng số đơn """
    total_revenue: float | Unset = UNSET
    """ Tổng doanh thu, VND """
    last_order_at: datetime.datetime | None | Unset = UNSET
    """ Đơn gần nhất lúc """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    deleted_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm xoá """
    avatar_key: None | str | Unset = UNSET
    """ Khoá tệp ảnh đại diện đã tải lên """
    avatar_url: None | str | Unset = UNSET
    """ Đường dẫn ảnh đại diện """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        customer_code: None | str | Unset
        if isinstance(self.customer_code, Unset):
            customer_code = UNSET
        else:
            customer_code = self.customer_code

        crm_contact_id: str | Unset = UNSET
        if not isinstance(self.crm_contact_id, Unset):
            crm_contact_id = str(self.crm_contact_id)

        full_name: None | str | Unset
        if isinstance(self.full_name, Unset):
            full_name = UNSET
        else:
            full_name = self.full_name

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email

        customer_type: None | str | Unset
        if isinstance(self.customer_type, Unset):
            customer_type = UNSET
        else:
            customer_type = self.customer_type

        customer_group_name: None | str | Unset
        if isinstance(self.customer_group_name, Unset):
            customer_group_name = UNSET
        else:
            customer_group_name = self.customer_group_name

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        total_debt = self.total_debt

        debt_limit = self.debt_limit

        total_orders = self.total_orders

        total_revenue = self.total_revenue

        last_order_at: None | str | Unset
        if isinstance(self.last_order_at, Unset):
            last_order_at = UNSET
        elif isinstance(self.last_order_at, datetime.datetime):
            last_order_at = self.last_order_at.isoformat()
        else:
            last_order_at = self.last_order_at

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        deleted_at: None | str | Unset
        if isinstance(self.deleted_at, Unset):
            deleted_at = UNSET
        elif isinstance(self.deleted_at, datetime.datetime):
            deleted_at = self.deleted_at.isoformat()
        else:
            deleted_at = self.deleted_at

        avatar_key: None | str | Unset
        if isinstance(self.avatar_key, Unset):
            avatar_key = UNSET
        else:
            avatar_key = self.avatar_key

        avatar_url: None | str | Unset
        if isinstance(self.avatar_url, Unset):
            avatar_url = UNSET
        else:
            avatar_url = self.avatar_url


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if customer_code is not UNSET:
            field_dict["customerCode"] = customer_code
        if crm_contact_id is not UNSET:
            field_dict["crmContactId"] = crm_contact_id
        if full_name is not UNSET:
            field_dict["fullName"] = full_name
        if phone is not UNSET:
            field_dict["phone"] = phone
        if email is not UNSET:
            field_dict["email"] = email
        if customer_type is not UNSET:
            field_dict["customerType"] = customer_type
        if customer_group_name is not UNSET:
            field_dict["customerGroupName"] = customer_group_name
        if status is not UNSET:
            field_dict["status"] = status
        if total_debt is not UNSET:
            field_dict["totalDebt"] = total_debt
        if debt_limit is not UNSET:
            field_dict["debtLimit"] = debt_limit
        if total_orders is not UNSET:
            field_dict["totalOrders"] = total_orders
        if total_revenue is not UNSET:
            field_dict["totalRevenue"] = total_revenue
        if last_order_at is not UNSET:
            field_dict["lastOrderAt"] = last_order_at
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if deleted_at is not UNSET:
            field_dict["deletedAt"] = deleted_at
        if avatar_key is not UNSET:
            field_dict["avatarKey"] = avatar_key
        if avatar_url is not UNSET:
            field_dict["avatarUrl"] = avatar_url

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_customer_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_code = _parse_customer_code(d.pop("customerCode", UNSET))


        _crm_contact_id = d.pop("crmContactId", UNSET)
        crm_contact_id: UUID | Unset
        if isinstance(_crm_contact_id,  Unset):
            crm_contact_id = UNSET
        else:
            crm_contact_id = UUID(_crm_contact_id)




        def _parse_full_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        full_name = _parse_full_name(d.pop("fullName", UNSET))


        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("phone", UNSET))


        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))


        def _parse_customer_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_type = _parse_customer_type(d.pop("customerType", UNSET))


        def _parse_customer_group_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_group_name = _parse_customer_group_name(d.pop("customerGroupName", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        total_debt = d.pop("totalDebt", UNSET)

        debt_limit = d.pop("debtLimit", UNSET)

        total_orders = d.pop("totalOrders", UNSET)

        total_revenue = d.pop("totalRevenue", UNSET)

        def _parse_last_order_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_order_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_order_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_order_at = _parse_last_order_at(d.pop("lastOrderAt", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_deleted_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                deleted_at_type_0 = datetime.datetime.fromisoformat(data)



                return deleted_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        deleted_at = _parse_deleted_at(d.pop("deletedAt", UNSET))


        def _parse_avatar_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avatar_key = _parse_avatar_key(d.pop("avatarKey", UNSET))


        def _parse_avatar_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        avatar_url = _parse_avatar_url(d.pop("avatarUrl", UNSET))


        deleted_customer_dto = cls(
            id=id,
            customer_code=customer_code,
            crm_contact_id=crm_contact_id,
            full_name=full_name,
            phone=phone,
            email=email,
            customer_type=customer_type,
            customer_group_name=customer_group_name,
            status=status,
            total_debt=total_debt,
            debt_limit=debt_limit,
            total_orders=total_orders,
            total_revenue=total_revenue,
            last_order_at=last_order_at,
            created_at=created_at,
            deleted_at=deleted_at,
            avatar_key=avatar_key,
            avatar_url=avatar_url,
        )

        return deleted_customer_dto

