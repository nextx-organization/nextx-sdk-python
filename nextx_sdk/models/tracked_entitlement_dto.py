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
  from ..models.tracked_service_dto import TrackedServiceDto





T = TypeVar("T", bound="TrackedEntitlementDto")



@_attrs_define
class TrackedEntitlementDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    plan_id: None | Unset | UUID = UNSET
    """ Id mẫu gói """
    plan_name: None | str | Unset = UNSET
    """ Tên gói """
    contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    sold_at: datetime.datetime | Unset = UNSET
    """ Thời điểm bán """
    sold_by: UUID | Unset = UNSET
    """ Id người bán """
    expires_on: datetime.date | None | Unset = UNSET
    """ Ngày hết hạn """
    services: list[TrackedServiceDto] | None | Unset = UNSET
    """ Các dịch vụ """
    last_session_at: datetime.datetime | None | Unset = UNSET
    """ Buổi gần nhất """
    last_staff_resource_id: None | Unset | UUID = UNSET
    """ Id nhân viên làm buổi gần nhất """
    next_visit_at: datetime.datetime | None | Unset = UNSET
    """ Lịch hẹn sắp tới """
    booked_count: int | Unset = UNSET
    """ Số buổi đã đặt lịch """
    price: float | Unset = UNSET
    """ Giá, VND """
    debt: float | Unset = UNSET
    """ Nợ còn lại, VND """
    is_opening: bool | Unset = UNSET
    """ `true` khi là gói nhập số dư ban đầu """
    contact_name: None | str | Unset = UNSET
    """ Tên khách """
    contact_phone: None | str | Unset = UNSET
    """ Số điện thoại của khách """
    order_id: None | Unset | UUID = UNSET
    """ Id đơn hàng """
    order_code: None | str | Unset = UNSET
    """ Mã đơn hàng """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    net_price: float | Unset = UNSET
    """ Giá bán sau giảm, VND """
    unit: None | str | Unset = UNSET
    """ Đơn vị tính """





    def to_dict(self) -> dict[str, Any]:
        from ..models.tracked_service_dto import TrackedServiceDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        plan_id: None | str | Unset
        if isinstance(self.plan_id, Unset):
            plan_id = UNSET
        elif isinstance(self.plan_id, UUID):
            plan_id = str(self.plan_id)
        else:
            plan_id = self.plan_id

        plan_name: None | str | Unset
        if isinstance(self.plan_name, Unset):
            plan_name = UNSET
        else:
            plan_name = self.plan_name

        contact_id: str | Unset = UNSET
        if not isinstance(self.contact_id, Unset):
            contact_id = str(self.contact_id)

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        sold_at: str | Unset = UNSET
        if not isinstance(self.sold_at, Unset):
            sold_at = self.sold_at.isoformat()

        sold_by: str | Unset = UNSET
        if not isinstance(self.sold_by, Unset):
            sold_by = str(self.sold_by)

        expires_on: None | str | Unset
        if isinstance(self.expires_on, Unset):
            expires_on = UNSET
        elif isinstance(self.expires_on, datetime.date):
            expires_on = self.expires_on.isoformat()
        else:
            expires_on = self.expires_on

        services: list[dict[str, Any]] | None | Unset
        if isinstance(self.services, Unset):
            services = UNSET
        elif isinstance(self.services, list):
            services = []
            for services_type_0_item_data in self.services:
                services_type_0_item = services_type_0_item_data.to_dict()
                services.append(services_type_0_item)


        else:
            services = self.services

        last_session_at: None | str | Unset
        if isinstance(self.last_session_at, Unset):
            last_session_at = UNSET
        elif isinstance(self.last_session_at, datetime.datetime):
            last_session_at = self.last_session_at.isoformat()
        else:
            last_session_at = self.last_session_at

        last_staff_resource_id: None | str | Unset
        if isinstance(self.last_staff_resource_id, Unset):
            last_staff_resource_id = UNSET
        elif isinstance(self.last_staff_resource_id, UUID):
            last_staff_resource_id = str(self.last_staff_resource_id)
        else:
            last_staff_resource_id = self.last_staff_resource_id

        next_visit_at: None | str | Unset
        if isinstance(self.next_visit_at, Unset):
            next_visit_at = UNSET
        elif isinstance(self.next_visit_at, datetime.datetime):
            next_visit_at = self.next_visit_at.isoformat()
        else:
            next_visit_at = self.next_visit_at

        booked_count = self.booked_count

        price = self.price

        debt = self.debt

        is_opening = self.is_opening

        contact_name: None | str | Unset
        if isinstance(self.contact_name, Unset):
            contact_name = UNSET
        else:
            contact_name = self.contact_name

        contact_phone: None | str | Unset
        if isinstance(self.contact_phone, Unset):
            contact_phone = UNSET
        else:
            contact_phone = self.contact_phone

        order_id: None | str | Unset
        if isinstance(self.order_id, Unset):
            order_id = UNSET
        elif isinstance(self.order_id, UUID):
            order_id = str(self.order_id)
        else:
            order_id = self.order_id

        order_code: None | str | Unset
        if isinstance(self.order_code, Unset):
            order_code = UNSET
        else:
            order_code = self.order_code

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        net_price = self.net_price

        unit: None | str | Unset
        if isinstance(self.unit, Unset):
            unit = UNSET
        else:
            unit = self.unit


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if plan_id is not UNSET:
            field_dict["planId"] = plan_id
        if plan_name is not UNSET:
            field_dict["planName"] = plan_name
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if status is not UNSET:
            field_dict["status"] = status
        if sold_at is not UNSET:
            field_dict["soldAt"] = sold_at
        if sold_by is not UNSET:
            field_dict["soldBy"] = sold_by
        if expires_on is not UNSET:
            field_dict["expiresOn"] = expires_on
        if services is not UNSET:
            field_dict["services"] = services
        if last_session_at is not UNSET:
            field_dict["lastSessionAt"] = last_session_at
        if last_staff_resource_id is not UNSET:
            field_dict["lastStaffResourceId"] = last_staff_resource_id
        if next_visit_at is not UNSET:
            field_dict["nextVisitAt"] = next_visit_at
        if booked_count is not UNSET:
            field_dict["bookedCount"] = booked_count
        if price is not UNSET:
            field_dict["price"] = price
        if debt is not UNSET:
            field_dict["debt"] = debt
        if is_opening is not UNSET:
            field_dict["isOpening"] = is_opening
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if contact_phone is not UNSET:
            field_dict["contactPhone"] = contact_phone
        if order_id is not UNSET:
            field_dict["orderId"] = order_id
        if order_code is not UNSET:
            field_dict["orderCode"] = order_code
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if net_price is not UNSET:
            field_dict["netPrice"] = net_price
        if unit is not UNSET:
            field_dict["unit"] = unit

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.tracked_service_dto import TrackedServiceDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_plan_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                plan_id_type_0 = UUID(data)



                return plan_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        plan_id = _parse_plan_id(d.pop("planId", UNSET))


        def _parse_plan_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        plan_name = _parse_plan_name(d.pop("planName", UNSET))


        _contact_id = d.pop("contactId", UNSET)
        contact_id: UUID | Unset
        if isinstance(_contact_id,  Unset):
            contact_id = UNSET
        else:
            contact_id = UUID(_contact_id)




        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        _sold_at = d.pop("soldAt", UNSET)
        sold_at: datetime.datetime | Unset
        if isinstance(_sold_at,  Unset):
            sold_at = UNSET
        else:
            sold_at = datetime.datetime.fromisoformat(_sold_at)




        _sold_by = d.pop("soldBy", UNSET)
        sold_by: UUID | Unset
        if isinstance(_sold_by,  Unset):
            sold_by = UNSET
        else:
            sold_by = UUID(_sold_by)




        def _parse_expires_on(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_on_type_0 = datetime.date.fromisoformat(data)



                return expires_on_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        expires_on = _parse_expires_on(d.pop("expiresOn", UNSET))


        def _parse_services(data: object) -> list[TrackedServiceDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                services_type_0 = []
                _services_type_0 = data
                for services_type_0_item_data in (_services_type_0):
                    services_type_0_item = TrackedServiceDto.from_dict(services_type_0_item_data)



                    services_type_0.append(services_type_0_item)

                return services_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TrackedServiceDto] | None | Unset, data)

        services = _parse_services(d.pop("services", UNSET))


        def _parse_last_session_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_session_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_session_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_session_at = _parse_last_session_at(d.pop("lastSessionAt", UNSET))


        def _parse_last_staff_resource_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_staff_resource_id_type_0 = UUID(data)



                return last_staff_resource_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        last_staff_resource_id = _parse_last_staff_resource_id(d.pop("lastStaffResourceId", UNSET))


        def _parse_next_visit_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                next_visit_at_type_0 = datetime.datetime.fromisoformat(data)



                return next_visit_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        next_visit_at = _parse_next_visit_at(d.pop("nextVisitAt", UNSET))


        booked_count = d.pop("bookedCount", UNSET)

        price = d.pop("price", UNSET)

        debt = d.pop("debt", UNSET)

        is_opening = d.pop("isOpening", UNSET)

        def _parse_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_name = _parse_contact_name(d.pop("contactName", UNSET))


        def _parse_contact_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contact_phone = _parse_contact_phone(d.pop("contactPhone", UNSET))


        def _parse_order_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                order_id_type_0 = UUID(data)



                return order_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        order_id = _parse_order_id(d.pop("orderId", UNSET))


        def _parse_order_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_code = _parse_order_code(d.pop("orderCode", UNSET))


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


        net_price = d.pop("netPrice", UNSET)

        def _parse_unit(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit = _parse_unit(d.pop("unit", UNSET))


        tracked_entitlement_dto = cls(
            id=id,
            code=code,
            plan_id=plan_id,
            plan_name=plan_name,
            contact_id=contact_id,
            status=status,
            sold_at=sold_at,
            sold_by=sold_by,
            expires_on=expires_on,
            services=services,
            last_session_at=last_session_at,
            last_staff_resource_id=last_staff_resource_id,
            next_visit_at=next_visit_at,
            booked_count=booked_count,
            price=price,
            debt=debt,
            is_opening=is_opening,
            contact_name=contact_name,
            contact_phone=contact_phone,
            order_id=order_id,
            order_code=order_code,
            branch_id=branch_id,
            net_price=net_price,
            unit=unit,
        )

        return tracked_entitlement_dto

