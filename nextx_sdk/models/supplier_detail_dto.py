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
  from ..models.supplier_detail_dto_custom_fields_type_0 import SupplierDetailDtoCustomFieldsType0





T = TypeVar("T", bound="SupplierDetailDto")



@_attrs_define
class SupplierDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    supplier_code: None | str | Unset = UNSET
    """ Mã nhà cung cấp """
    crm_contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    name: None | str | Unset = UNSET
    """ Tên """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    email: None | str | Unset = UNSET
    """ Địa chỉ email """
    tax_code: None | str | Unset = UNSET
    """ Mã số thuế """
    contact_person: None | str | Unset = UNSET
    """ Người liên hệ """
    contact_phone: None | str | Unset = UNSET
    """ Số điện thoại của khách """
    province_code: None | str | Unset = UNSET
    """ Mã tỉnh, thành """
    district_code: None | str | Unset = UNSET
    """ Mã quận, huyện cũ """
    ward_code: None | str | Unset = UNSET
    """ Mã phường, xã """
    province_code_2_level: None | str | Unset = UNSET
    """ Mã tỉnh, thành theo địa giới mới """
    ward_code_2_level: None | str | Unset = UNSET
    """ Mã phường, xã theo địa giới mới """
    address: None | str | Unset = UNSET
    """ Địa chỉ """
    category_id: None | Unset | UUID = UNSET
    """ Id danh mục """
    category_name: None | str | Unset = UNSET
    """ Tên danh mục """
    bank_name: None | str | Unset = UNSET
    """ Tên ngân hàng """
    bank_account_number: None | str | Unset = UNSET
    """ Số tài khoản ngân hàng """
    bank_account_name: None | str | Unset = UNSET
    """ Tên chủ tài khoản """
    rating: int | None | Unset = UNSET
    """ Đánh giá """
    total_debt: float | Unset = UNSET
    """ Tổng nợ, VND """
    payment_term_days: int | Unset = UNSET
    """ Số ngày được nợ """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    avatar_key: None | str | Unset = UNSET
    """ Khoá tệp ảnh đại diện đã tải lên """
    avatar_url: None | str | Unset = UNSET
    """ Đường dẫn ảnh đại diện """
    linked_customer_id: None | Unset | UUID = UNSET
    """ Id khách hàng cùng đối tác """
    linked_customer_code: None | str | Unset = UNSET
    """ Mã khách hàng cùng đối tác """
    linked_customer_name: None | str | Unset = UNSET
    """ Khách hàng cùng đối tác """
    dob: datetime.date | None | Unset = UNSET
    """ Ngày sinh """
    gender: None | str | Unset = UNSET
    """ Giới tính """
    source: None | str | Unset = UNSET
    """ Nguồn """
    custom_fields: None | SupplierDetailDtoCustomFieldsType0 | Unset = UNSET
    """ Giá trị các trường tuỳ chỉnh, dạng mã trường và giá trị """





    def to_dict(self) -> dict[str, Any]:
        from ..models.supplier_detail_dto_custom_fields_type_0 import SupplierDetailDtoCustomFieldsType0 # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        supplier_code: None | str | Unset
        if isinstance(self.supplier_code, Unset):
            supplier_code = UNSET
        else:
            supplier_code = self.supplier_code

        crm_contact_id: str | Unset = UNSET
        if not isinstance(self.crm_contact_id, Unset):
            crm_contact_id = str(self.crm_contact_id)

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

        tax_code: None | str | Unset
        if isinstance(self.tax_code, Unset):
            tax_code = UNSET
        else:
            tax_code = self.tax_code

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

        province_code: None | str | Unset
        if isinstance(self.province_code, Unset):
            province_code = UNSET
        else:
            province_code = self.province_code

        district_code: None | str | Unset
        if isinstance(self.district_code, Unset):
            district_code = UNSET
        else:
            district_code = self.district_code

        ward_code: None | str | Unset
        if isinstance(self.ward_code, Unset):
            ward_code = UNSET
        else:
            ward_code = self.ward_code

        province_code_2_level: None | str | Unset
        if isinstance(self.province_code_2_level, Unset):
            province_code_2_level = UNSET
        else:
            province_code_2_level = self.province_code_2_level

        ward_code_2_level: None | str | Unset
        if isinstance(self.ward_code_2_level, Unset):
            ward_code_2_level = UNSET
        else:
            ward_code_2_level = self.ward_code_2_level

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

        bank_name: None | str | Unset
        if isinstance(self.bank_name, Unset):
            bank_name = UNSET
        else:
            bank_name = self.bank_name

        bank_account_number: None | str | Unset
        if isinstance(self.bank_account_number, Unset):
            bank_account_number = UNSET
        else:
            bank_account_number = self.bank_account_number

        bank_account_name: None | str | Unset
        if isinstance(self.bank_account_name, Unset):
            bank_account_name = UNSET
        else:
            bank_account_name = self.bank_account_name

        rating: int | None | Unset
        if isinstance(self.rating, Unset):
            rating = UNSET
        else:
            rating = self.rating

        total_debt = self.total_debt

        payment_term_days = self.payment_term_days

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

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

        linked_customer_id: None | str | Unset
        if isinstance(self.linked_customer_id, Unset):
            linked_customer_id = UNSET
        elif isinstance(self.linked_customer_id, UUID):
            linked_customer_id = str(self.linked_customer_id)
        else:
            linked_customer_id = self.linked_customer_id

        linked_customer_code: None | str | Unset
        if isinstance(self.linked_customer_code, Unset):
            linked_customer_code = UNSET
        else:
            linked_customer_code = self.linked_customer_code

        linked_customer_name: None | str | Unset
        if isinstance(self.linked_customer_name, Unset):
            linked_customer_name = UNSET
        else:
            linked_customer_name = self.linked_customer_name

        dob: None | str | Unset
        if isinstance(self.dob, Unset):
            dob = UNSET
        elif isinstance(self.dob, datetime.date):
            dob = self.dob.isoformat()
        else:
            dob = self.dob

        gender: None | str | Unset
        if isinstance(self.gender, Unset):
            gender = UNSET
        else:
            gender = self.gender

        source: None | str | Unset
        if isinstance(self.source, Unset):
            source = UNSET
        else:
            source = self.source

        custom_fields: dict[str, Any] | None | Unset
        if isinstance(self.custom_fields, Unset):
            custom_fields = UNSET
        elif isinstance(self.custom_fields, SupplierDetailDtoCustomFieldsType0):
            custom_fields = self.custom_fields.to_dict()
        else:
            custom_fields = self.custom_fields


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if supplier_code is not UNSET:
            field_dict["supplierCode"] = supplier_code
        if crm_contact_id is not UNSET:
            field_dict["crmContactId"] = crm_contact_id
        if name is not UNSET:
            field_dict["name"] = name
        if phone is not UNSET:
            field_dict["phone"] = phone
        if email is not UNSET:
            field_dict["email"] = email
        if tax_code is not UNSET:
            field_dict["taxCode"] = tax_code
        if contact_person is not UNSET:
            field_dict["contactPerson"] = contact_person
        if contact_phone is not UNSET:
            field_dict["contactPhone"] = contact_phone
        if province_code is not UNSET:
            field_dict["provinceCode"] = province_code
        if district_code is not UNSET:
            field_dict["districtCode"] = district_code
        if ward_code is not UNSET:
            field_dict["wardCode"] = ward_code
        if province_code_2_level is not UNSET:
            field_dict["provinceCode2Level"] = province_code_2_level
        if ward_code_2_level is not UNSET:
            field_dict["wardCode2Level"] = ward_code_2_level
        if address is not UNSET:
            field_dict["address"] = address
        if category_id is not UNSET:
            field_dict["categoryId"] = category_id
        if category_name is not UNSET:
            field_dict["categoryName"] = category_name
        if bank_name is not UNSET:
            field_dict["bankName"] = bank_name
        if bank_account_number is not UNSET:
            field_dict["bankAccountNumber"] = bank_account_number
        if bank_account_name is not UNSET:
            field_dict["bankAccountName"] = bank_account_name
        if rating is not UNSET:
            field_dict["rating"] = rating
        if total_debt is not UNSET:
            field_dict["totalDebt"] = total_debt
        if payment_term_days is not UNSET:
            field_dict["paymentTermDays"] = payment_term_days
        if status is not UNSET:
            field_dict["status"] = status
        if notes is not UNSET:
            field_dict["notes"] = notes
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if avatar_key is not UNSET:
            field_dict["avatarKey"] = avatar_key
        if avatar_url is not UNSET:
            field_dict["avatarUrl"] = avatar_url
        if linked_customer_id is not UNSET:
            field_dict["linkedCustomerId"] = linked_customer_id
        if linked_customer_code is not UNSET:
            field_dict["linkedCustomerCode"] = linked_customer_code
        if linked_customer_name is not UNSET:
            field_dict["linkedCustomerName"] = linked_customer_name
        if dob is not UNSET:
            field_dict["dob"] = dob
        if gender is not UNSET:
            field_dict["gender"] = gender
        if source is not UNSET:
            field_dict["source"] = source
        if custom_fields is not UNSET:
            field_dict["customFields"] = custom_fields

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.supplier_detail_dto_custom_fields_type_0 import SupplierDetailDtoCustomFieldsType0 # noqa: PLC0415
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


        _crm_contact_id = d.pop("crmContactId", UNSET)
        crm_contact_id: UUID | Unset
        if isinstance(_crm_contact_id,  Unset):
            crm_contact_id = UNSET
        else:
            crm_contact_id = UUID(_crm_contact_id)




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


        def _parse_tax_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_code = _parse_tax_code(d.pop("taxCode", UNSET))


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


        def _parse_province_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        province_code = _parse_province_code(d.pop("provinceCode", UNSET))


        def _parse_district_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        district_code = _parse_district_code(d.pop("districtCode", UNSET))


        def _parse_ward_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ward_code = _parse_ward_code(d.pop("wardCode", UNSET))


        def _parse_province_code_2_level(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        province_code_2_level = _parse_province_code_2_level(d.pop("provinceCode2Level", UNSET))


        def _parse_ward_code_2_level(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ward_code_2_level = _parse_ward_code_2_level(d.pop("wardCode2Level", UNSET))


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


        def _parse_bank_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bank_name = _parse_bank_name(d.pop("bankName", UNSET))


        def _parse_bank_account_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bank_account_number = _parse_bank_account_number(d.pop("bankAccountNumber", UNSET))


        def _parse_bank_account_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bank_account_name = _parse_bank_account_name(d.pop("bankAccountName", UNSET))


        def _parse_rating(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        rating = _parse_rating(d.pop("rating", UNSET))


        total_debt = d.pop("totalDebt", UNSET)

        payment_term_days = d.pop("paymentTermDays", UNSET)

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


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


        def _parse_linked_customer_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        linked_customer_code = _parse_linked_customer_code(d.pop("linkedCustomerCode", UNSET))


        def _parse_linked_customer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        linked_customer_name = _parse_linked_customer_name(d.pop("linkedCustomerName", UNSET))


        def _parse_dob(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                dob_type_0 = datetime.date.fromisoformat(data)



                return dob_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        dob = _parse_dob(d.pop("dob", UNSET))


        def _parse_gender(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gender = _parse_gender(d.pop("gender", UNSET))


        def _parse_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source = _parse_source(d.pop("source", UNSET))


        def _parse_custom_fields(data: object) -> None | SupplierDetailDtoCustomFieldsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custom_fields_type_0 = SupplierDetailDtoCustomFieldsType0.from_dict(data)



                return custom_fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SupplierDetailDtoCustomFieldsType0 | Unset, data)

        custom_fields = _parse_custom_fields(d.pop("customFields", UNSET))


        supplier_detail_dto = cls(
            id=id,
            supplier_code=supplier_code,
            crm_contact_id=crm_contact_id,
            name=name,
            phone=phone,
            email=email,
            tax_code=tax_code,
            contact_person=contact_person,
            contact_phone=contact_phone,
            province_code=province_code,
            district_code=district_code,
            ward_code=ward_code,
            province_code_2_level=province_code_2_level,
            ward_code_2_level=ward_code_2_level,
            address=address,
            category_id=category_id,
            category_name=category_name,
            bank_name=bank_name,
            bank_account_number=bank_account_number,
            bank_account_name=bank_account_name,
            rating=rating,
            total_debt=total_debt,
            payment_term_days=payment_term_days,
            status=status,
            notes=notes,
            created_at=created_at,
            avatar_key=avatar_key,
            avatar_url=avatar_url,
            linked_customer_id=linked_customer_id,
            linked_customer_code=linked_customer_code,
            linked_customer_name=linked_customer_name,
            dob=dob,
            gender=gender,
            source=source,
            custom_fields=custom_fields,
        )

        return supplier_detail_dto

