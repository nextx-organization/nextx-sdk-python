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

if TYPE_CHECKING:
  from ..models.supplier_list_dto_custom_fields_type_0 import SupplierListDtoCustomFieldsType0





T = TypeVar("T", bound="SupplierListDto")



@_attrs_define
class SupplierListDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    supplier_code: None | str | Unset = UNSET
    """ Mã nhà cung cấp """
    name: None | str | Unset = UNSET
    """ Tên """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    email: None | str | Unset = UNSET
    """ Địa chỉ email """
    contact_person: None | str | Unset = UNSET
    """ Người liên hệ """
    contact_phone: None | str | Unset = UNSET
    """ Số điện thoại của khách """
    address: None | str | Unset = UNSET
    """ Địa chỉ """
    category_id: None | Unset | UUID = UNSET
    """ Id danh mục """
    category_name: None | str | Unset = UNSET
    """ Tên danh mục """
    rating: int | None | Unset = UNSET
    """ Đánh giá """
    total_debt: float | Unset = UNSET
    """ Tổng nợ, VND """
    purchase_order_count: int | Unset = UNSET
    """ Số đơn mua """
    total_purchase: float | Unset = UNSET
    """ Tổng tiền mua, VND """
    payment_term_days: int | Unset = UNSET
    """ Số ngày được nợ """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    avatar_key: None | str | Unset = UNSET
    """ Khoá tệp ảnh đại diện đã tải lên """
    avatar_url: None | str | Unset = UNSET
    """ Đường dẫn ảnh đại diện """
    custom_fields: None | SupplierListDtoCustomFieldsType0 | Unset = UNSET
    """ Giá trị các trường tuỳ chỉnh, dạng mã trường và giá trị """
    linked_customer_id: None | Unset | UUID = UNSET
    """ Id khách hàng cùng đối tác """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    last_purchase_date: datetime.date | None | Unset = UNSET
    """ Ngày mua gần nhất """





    def to_dict(self) -> dict[str, Any]:
        from ..models.supplier_list_dto_custom_fields_type_0 import SupplierListDtoCustomFieldsType0 # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        supplier_code: None | str | Unset
        if isinstance(self.supplier_code, Unset):
            supplier_code = UNSET
        else:
            supplier_code = self.supplier_code

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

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

        contact_person: None | str | Unset
        if isinstance(self.contact_person, Unset):
            contact_person = UNSET
        else:
            contact_person = self.contact_person

        contact_phone: None | str | Unset
        if isinstance(self.contact_phone, Unset):
            contact_phone = UNSET
        else:
            contact_phone = self.contact_phone

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        category_id: None | str | Unset
        if isinstance(self.category_id, Unset):
            category_id = UNSET
        elif isinstance(self.category_id, UUID):
            category_id = str(self.category_id)
        else:
            category_id = self.category_id

        category_name: None | str | Unset
        if isinstance(self.category_name, Unset):
            category_name = UNSET
        else:
            category_name = self.category_name

        rating: int | None | Unset
        if isinstance(self.rating, Unset):
            rating = UNSET
        else:
            rating = self.rating

        total_debt = self.total_debt

        purchase_order_count = self.purchase_order_count

        total_purchase = self.total_purchase

        payment_term_days = self.payment_term_days

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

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

        custom_fields: dict[str, Any] | None | Unset
        if isinstance(self.custom_fields, Unset):
            custom_fields = UNSET
        elif isinstance(self.custom_fields, SupplierListDtoCustomFieldsType0):
            custom_fields = self.custom_fields.to_dict()
        else:
            custom_fields = self.custom_fields

        linked_customer_id: None | str | Unset
        if isinstance(self.linked_customer_id, Unset):
            linked_customer_id = UNSET
        elif isinstance(self.linked_customer_id, UUID):
            linked_customer_id = str(self.linked_customer_id)
        else:
            linked_customer_id = self.linked_customer_id

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        last_purchase_date: None | str | Unset
        if isinstance(self.last_purchase_date, Unset):
            last_purchase_date = UNSET
        elif isinstance(self.last_purchase_date, datetime.date):
            last_purchase_date = self.last_purchase_date.isoformat()
        else:
            last_purchase_date = self.last_purchase_date


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if supplier_code is not UNSET:
            field_dict["supplierCode"] = supplier_code
        if name is not UNSET:
            field_dict["name"] = name
        if phone is not UNSET:
            field_dict["phone"] = phone
        if email is not UNSET:
            field_dict["email"] = email
        if contact_person is not UNSET:
            field_dict["contactPerson"] = contact_person
        if contact_phone is not UNSET:
            field_dict["contactPhone"] = contact_phone
        if address is not UNSET:
            field_dict["address"] = address
        if category_id is not UNSET:
            field_dict["categoryId"] = category_id
        if category_name is not UNSET:
            field_dict["categoryName"] = category_name
        if rating is not UNSET:
            field_dict["rating"] = rating
        if total_debt is not UNSET:
            field_dict["totalDebt"] = total_debt
        if purchase_order_count is not UNSET:
            field_dict["purchaseOrderCount"] = purchase_order_count
        if total_purchase is not UNSET:
            field_dict["totalPurchase"] = total_purchase
        if payment_term_days is not UNSET:
            field_dict["paymentTermDays"] = payment_term_days
        if status is not UNSET:
            field_dict["status"] = status
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if avatar_key is not UNSET:
            field_dict["avatarKey"] = avatar_key
        if avatar_url is not UNSET:
            field_dict["avatarUrl"] = avatar_url
        if custom_fields is not UNSET:
            field_dict["customFields"] = custom_fields
        if linked_customer_id is not UNSET:
            field_dict["linkedCustomerId"] = linked_customer_id
        if notes is not UNSET:
            field_dict["notes"] = notes
        if last_purchase_date is not UNSET:
            field_dict["lastPurchaseDate"] = last_purchase_date

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.supplier_list_dto_custom_fields_type_0 import SupplierListDtoCustomFieldsType0 # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_supplier_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        supplier_code = _parse_supplier_code(d.pop("supplierCode", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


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


        def _parse_contact_person(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_person = _parse_contact_person(d.pop("contactPerson", UNSET))


        def _parse_contact_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_phone = _parse_contact_phone(d.pop("contactPhone", UNSET))


        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))


        def _parse_category_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                category_id_type_0 = UUID(data)



                return category_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        category_id = _parse_category_id(d.pop("categoryId", UNSET))


        def _parse_category_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category_name = _parse_category_name(d.pop("categoryName", UNSET))


        def _parse_rating(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rating = _parse_rating(d.pop("rating", UNSET))


        total_debt = d.pop("totalDebt", UNSET)

        purchase_order_count = d.pop("purchaseOrderCount", UNSET)

        total_purchase = d.pop("totalPurchase", UNSET)

        payment_term_days = d.pop("paymentTermDays", UNSET)

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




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


        def _parse_custom_fields(data: object) -> None | SupplierListDtoCustomFieldsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custom_fields_type_0 = SupplierListDtoCustomFieldsType0.from_dict(data)



                return custom_fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SupplierListDtoCustomFieldsType0 | Unset, data)

        custom_fields = _parse_custom_fields(d.pop("customFields", UNSET))


        def _parse_linked_customer_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                linked_customer_id_type_0 = UUID(data)



                return linked_customer_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        linked_customer_id = _parse_linked_customer_id(d.pop("linkedCustomerId", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_last_purchase_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_purchase_date_type_0 = datetime.date.fromisoformat(data)



                return last_purchase_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        last_purchase_date = _parse_last_purchase_date(d.pop("lastPurchaseDate", UNSET))


        supplier_list_dto = cls(
            id=id,
            supplier_code=supplier_code,
            name=name,
            phone=phone,
            email=email,
            contact_person=contact_person,
            contact_phone=contact_phone,
            address=address,
            category_id=category_id,
            category_name=category_name,
            rating=rating,
            total_debt=total_debt,
            purchase_order_count=purchase_order_count,
            total_purchase=total_purchase,
            payment_term_days=payment_term_days,
            status=status,
            created_at=created_at,
            avatar_key=avatar_key,
            avatar_url=avatar_url,
            custom_fields=custom_fields,
            linked_customer_id=linked_customer_id,
            notes=notes,
            last_purchase_date=last_purchase_date,
        )

        return supplier_list_dto

