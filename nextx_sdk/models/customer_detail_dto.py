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
  from ..models.customer_detail_dto_custom_fields_type_0 import CustomerDetailDtoCustomFieldsType0





T = TypeVar("T", bound="CustomerDetailDto")



@_attrs_define
class CustomerDetailDto:
    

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
    address: None | str | Unset = UNSET
    """ Địa chỉ """
    tax_code: None | str | Unset = UNSET
    """ Mã số thuế """
    customer_type: None | str | Unset = UNSET
    """ Loại khách """
    customer_group_id: None | Unset | UUID = UNSET
    """ Id nhóm khách """
    customer_group_name: None | str | Unset = UNSET
    """ Tên nhóm khách """
    debt_limit: float | Unset = UNSET
    """ Hạn mức nợ, VND """
    payment_terms_days: int | Unset = UNSET
    """ Số ngày được nợ """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    total_debt: float | Unset = UNSET
    """ Tổng nợ, VND """
    total_revenue: float | Unset = UNSET
    """ Tổng doanh thu, VND """
    total_orders: int | Unset = UNSET
    """ Tổng số đơn """
    total_points: int | Unset = UNSET
    """ Tổng điểm """
    last_order_at: datetime.datetime | None | Unset = UNSET
    """ Đơn gần nhất lúc """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    avatar_key: None | str | Unset = UNSET
    """ Khoá tệp ảnh đại diện đã tải lên """
    avatar_url: None | str | Unset = UNSET
    """ Đường dẫn ảnh đại diện """
    linked_supplier_id: None | Unset | UUID = UNSET
    """ Id nhà cung cấp cùng đối tác """
    linked_supplier_code: None | str | Unset = UNSET
    """ Mã nhà cung cấp cùng đối tác """
    linked_supplier_name: None | str | Unset = UNSET
    """ Nhà cung cấp cùng đối tác """
    assigned_to: None | Unset | UUID = UNSET
    """ Id người phụ trách """
    assigned_to_name: None | str | Unset = UNSET
    """ Tên người phụ trách """
    dob: datetime.date | None | Unset = UNSET
    """ Ngày sinh """
    gender: None | str | Unset = UNSET
    """ Giới tính """
    source: None | str | Unset = UNSET
    """ Nguồn """
    company_name: None | str | Unset = UNSET
    """ Tên công ty """
    custom_fields: CustomerDetailDtoCustomFieldsType0 | None | Unset = UNSET
    """ Giá trị các trường tuỳ chỉnh, dạng mã trường và giá trị """
    advance_remaining: float | Unset = UNSET
    """ Tiền trả trước còn lại, VND """
    total_orders_all_statuses: int | Unset = UNSET
    """ Tổng số đơn ở mọi trạng thái """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    invoice_name: None | str | Unset = UNSET
    """ Tên trên hoá đơn """





    def to_dict(self) -> dict[str, Any]:
        from ..models.customer_detail_dto_custom_fields_type_0 import CustomerDetailDtoCustomFieldsType0 # noqa: PLC0415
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

        address: None | str | Unset
        if isinstance(self.address, Unset):
            address = UNSET
        else:
            address = self.address

        tax_code: None | str | Unset
        if isinstance(self.tax_code, Unset):
            tax_code = UNSET
        else:
            tax_code = self.tax_code

        customer_type: None | str | Unset
        if isinstance(self.customer_type, Unset):
            customer_type = UNSET
        else:
            customer_type = self.customer_type

        customer_group_id: None | str | Unset
        if isinstance(self.customer_group_id, Unset):
            customer_group_id = UNSET
        elif isinstance(self.customer_group_id, UUID):
            customer_group_id = str(self.customer_group_id)
        else:
            customer_group_id = self.customer_group_id

        customer_group_name: None | str | Unset
        if isinstance(self.customer_group_name, Unset):
            customer_group_name = UNSET
        else:
            customer_group_name = self.customer_group_name

        debt_limit = self.debt_limit

        payment_terms_days = self.payment_terms_days

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        total_debt = self.total_debt

        total_revenue = self.total_revenue

        total_orders = self.total_orders

        total_points = self.total_points

        last_order_at: None | str | Unset
        if isinstance(self.last_order_at, Unset):
            last_order_at = UNSET
        elif isinstance(self.last_order_at, datetime.datetime):
            last_order_at = self.last_order_at.isoformat()
        else:
            last_order_at = self.last_order_at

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

        linked_supplier_id: None | str | Unset
        if isinstance(self.linked_supplier_id, Unset):
            linked_supplier_id = UNSET
        elif isinstance(self.linked_supplier_id, UUID):
            linked_supplier_id = str(self.linked_supplier_id)
        else:
            linked_supplier_id = self.linked_supplier_id

        linked_supplier_code: None | str | Unset
        if isinstance(self.linked_supplier_code, Unset):
            linked_supplier_code = UNSET
        else:
            linked_supplier_code = self.linked_supplier_code

        linked_supplier_name: None | str | Unset
        if isinstance(self.linked_supplier_name, Unset):
            linked_supplier_name = UNSET
        else:
            linked_supplier_name = self.linked_supplier_name

        assigned_to: None | str | Unset
        if isinstance(self.assigned_to, Unset):
            assigned_to = UNSET
        elif isinstance(self.assigned_to, UUID):
            assigned_to = str(self.assigned_to)
        else:
            assigned_to = self.assigned_to

        assigned_to_name: None | str | Unset
        if isinstance(self.assigned_to_name, Unset):
            assigned_to_name = UNSET
        else:
            assigned_to_name = self.assigned_to_name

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

        company_name: None | str | Unset
        if isinstance(self.company_name, Unset):
            company_name = UNSET
        else:
            company_name = self.company_name

        custom_fields: dict[str, Any] | None | Unset
        if isinstance(self.custom_fields, Unset):
            custom_fields = UNSET
        elif isinstance(self.custom_fields, CustomerDetailDtoCustomFieldsType0):
            custom_fields = self.custom_fields.to_dict()
        else:
            custom_fields = self.custom_fields

        advance_remaining = self.advance_remaining

        total_orders_all_statuses = self.total_orders_all_statuses

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        invoice_name: None | str | Unset
        if isinstance(self.invoice_name, Unset):
            invoice_name = UNSET
        else:
            invoice_name = self.invoice_name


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
        if address is not UNSET:
            field_dict["address"] = address
        if tax_code is not UNSET:
            field_dict["taxCode"] = tax_code
        if customer_type is not UNSET:
            field_dict["customerType"] = customer_type
        if customer_group_id is not UNSET:
            field_dict["customerGroupId"] = customer_group_id
        if customer_group_name is not UNSET:
            field_dict["customerGroupName"] = customer_group_name
        if debt_limit is not UNSET:
            field_dict["debtLimit"] = debt_limit
        if payment_terms_days is not UNSET:
            field_dict["paymentTermsDays"] = payment_terms_days
        if status is not UNSET:
            field_dict["status"] = status
        if total_debt is not UNSET:
            field_dict["totalDebt"] = total_debt
        if total_revenue is not UNSET:
            field_dict["totalRevenue"] = total_revenue
        if total_orders is not UNSET:
            field_dict["totalOrders"] = total_orders
        if total_points is not UNSET:
            field_dict["totalPoints"] = total_points
        if last_order_at is not UNSET:
            field_dict["lastOrderAt"] = last_order_at
        if notes is not UNSET:
            field_dict["notes"] = notes
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if avatar_key is not UNSET:
            field_dict["avatarKey"] = avatar_key
        if avatar_url is not UNSET:
            field_dict["avatarUrl"] = avatar_url
        if linked_supplier_id is not UNSET:
            field_dict["linkedSupplierId"] = linked_supplier_id
        if linked_supplier_code is not UNSET:
            field_dict["linkedSupplierCode"] = linked_supplier_code
        if linked_supplier_name is not UNSET:
            field_dict["linkedSupplierName"] = linked_supplier_name
        if assigned_to is not UNSET:
            field_dict["assignedTo"] = assigned_to
        if assigned_to_name is not UNSET:
            field_dict["assignedToName"] = assigned_to_name
        if dob is not UNSET:
            field_dict["dob"] = dob
        if gender is not UNSET:
            field_dict["gender"] = gender
        if source is not UNSET:
            field_dict["source"] = source
        if company_name is not UNSET:
            field_dict["companyName"] = company_name
        if custom_fields is not UNSET:
            field_dict["customFields"] = custom_fields
        if advance_remaining is not UNSET:
            field_dict["advanceRemaining"] = advance_remaining
        if total_orders_all_statuses is not UNSET:
            field_dict["totalOrdersAllStatuses"] = total_orders_all_statuses
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if invoice_name is not UNSET:
            field_dict["invoiceName"] = invoice_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.customer_detail_dto_custom_fields_type_0 import CustomerDetailDtoCustomFieldsType0 # noqa: PLC0415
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


        def _parse_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        address = _parse_address(d.pop("address", UNSET))


        def _parse_tax_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        tax_code = _parse_tax_code(d.pop("taxCode", UNSET))


        def _parse_customer_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_type = _parse_customer_type(d.pop("customerType", UNSET))


        def _parse_customer_group_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                customer_group_id_type_0 = UUID(data)



                return customer_group_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        customer_group_id = _parse_customer_group_id(d.pop("customerGroupId", UNSET))


        def _parse_customer_group_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_group_name = _parse_customer_group_name(d.pop("customerGroupName", UNSET))


        debt_limit = d.pop("debtLimit", UNSET)

        payment_terms_days = d.pop("paymentTermsDays", UNSET)

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        total_debt = d.pop("totalDebt", UNSET)

        total_revenue = d.pop("totalRevenue", UNSET)

        total_orders = d.pop("totalOrders", UNSET)

        total_points = d.pop("totalPoints", UNSET)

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


        def _parse_linked_supplier_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                linked_supplier_id_type_0 = UUID(data)



                return linked_supplier_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        linked_supplier_id = _parse_linked_supplier_id(d.pop("linkedSupplierId", UNSET))


        def _parse_linked_supplier_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        linked_supplier_code = _parse_linked_supplier_code(d.pop("linkedSupplierCode", UNSET))


        def _parse_linked_supplier_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        linked_supplier_name = _parse_linked_supplier_name(d.pop("linkedSupplierName", UNSET))


        def _parse_assigned_to(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assigned_to_type_0 = UUID(data)



                return assigned_to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        assigned_to = _parse_assigned_to(d.pop("assignedTo", UNSET))


        def _parse_assigned_to_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assigned_to_name = _parse_assigned_to_name(d.pop("assignedToName", UNSET))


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


        def _parse_company_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        company_name = _parse_company_name(d.pop("companyName", UNSET))


        def _parse_custom_fields(data: object) -> CustomerDetailDtoCustomFieldsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custom_fields_type_0 = CustomerDetailDtoCustomFieldsType0.from_dict(data)



                return custom_fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CustomerDetailDtoCustomFieldsType0 | None | Unset, data)

        custom_fields = _parse_custom_fields(d.pop("customFields", UNSET))


        advance_remaining = d.pop("advanceRemaining", UNSET)

        total_orders_all_statuses = d.pop("totalOrdersAllStatuses", UNSET)

        def _parse_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                branch_id_type_0 = UUID(data)



                return branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        branch_id = _parse_branch_id(d.pop("branchId", UNSET))


        def _parse_invoice_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        invoice_name = _parse_invoice_name(d.pop("invoiceName", UNSET))


        customer_detail_dto = cls(
            id=id,
            customer_code=customer_code,
            crm_contact_id=crm_contact_id,
            full_name=full_name,
            phone=phone,
            email=email,
            address=address,
            tax_code=tax_code,
            customer_type=customer_type,
            customer_group_id=customer_group_id,
            customer_group_name=customer_group_name,
            debt_limit=debt_limit,
            payment_terms_days=payment_terms_days,
            status=status,
            total_debt=total_debt,
            total_revenue=total_revenue,
            total_orders=total_orders,
            total_points=total_points,
            last_order_at=last_order_at,
            notes=notes,
            created_at=created_at,
            avatar_key=avatar_key,
            avatar_url=avatar_url,
            linked_supplier_id=linked_supplier_id,
            linked_supplier_code=linked_supplier_code,
            linked_supplier_name=linked_supplier_name,
            assigned_to=assigned_to,
            assigned_to_name=assigned_to_name,
            dob=dob,
            gender=gender,
            source=source,
            company_name=company_name,
            custom_fields=custom_fields,
            advance_remaining=advance_remaining,
            total_orders_all_statuses=total_orders_all_statuses,
            branch_id=branch_id,
            invoice_name=invoice_name,
        )

        return customer_detail_dto

