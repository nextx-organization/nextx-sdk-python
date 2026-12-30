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
  from ..models.vehicle_card import VehicleCard





T = TypeVar("T", bound="WorkOrderRowDto")



@_attrs_define
class WorkOrderRowDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    group: None | str | Unset = UNSET
    """ Bước xử lý: `received`, `awaiting_customer`, `in_progress`, `waiting`, `qc`, `ready`, `closed` """
    vehicle: VehicleCard | Unset = UNSET
    customer_id: UUID | Unset = UNSET
    """ Id khách hàng """
    customer: None | str | Unset = UNSET
    """ Tên khách """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    payer_kind: None | str | Unset = UNSET
    """ Người trả tiền: `self` khách tự trả, `company` công ty, `insurance` bảo hiểm """
    received_at: datetime.datetime | Unset = UNSET
    """ Thời điểm nhận """
    promised_at: datetime.datetime | None | Unset = UNSET
    """ Hẹn trả xe """
    late: bool | Unset = UNSET
    """ `true` khi trễ hẹn """
    total: int | Unset = UNSET
    """ Tiền các việc khách đã đồng ý, VND """
    pending: int | Unset = UNSET
    """ Tiền các việc khách chưa trả lời, VND """
    insurer_total: int | Unset = UNSET
    """ Phần bảo hiểm trả, VND """
    debt: int | None | Unset = UNSET
    """ Nợ còn lại, VND """
    advisor_user_id: UUID | Unset = UNSET
    """ Id cố vấn dịch vụ """
    bay_id: None | Unset | UUID = UNSET
    """ Id khoang sửa """
    bay: None | str | Unset = UNSET
    """ Tên khoang sửa """
    technicians: list[str] | None | Unset = UNSET
    """ Tên các thợ """
    tasks_done: int | Unset = UNSET
    """ Số việc đã xong """
    tasks_total: int | Unset = UNSET
    """ Tổng số việc """
    is_warranty: bool | Unset = UNSET
    """ `true` khi là việc bảo hành """
    roadside_status: None | str | Unset = UNSET
    """ Tình trạng cứu hộ: `waiting` đang chờ, `going` đang tới, `towing` đang kéo xe, `arrived` đã tới """
    booking_id: None | Unset | UUID = UNSET
    """ Id lượt đặt """
    order_id: None | Unset | UUID = UNSET
    """ Id đơn hàng """
    order_code: None | str | Unset = UNSET
    """ Mã đơn hàng """
    done_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm xong """
    settled_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm thu đủ tiền """
    delivered_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm trả xe """
    collecting: bool | Unset = UNSET
    """ `true` khi đang thu tiền """
    batch_code: None | str | Unset = UNSET
    """ Mã đợt gộp hoá đơn """
    complaint: None | str | Unset = UNSET
    """ Yêu cầu của khách khi mang xe tới """





    def to_dict(self) -> dict[str, Any]:
        from ..models.vehicle_card import VehicleCard # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        group: None | str | Unset
        if isinstance(self.group, Unset):
            group = UNSET
        else:
            group = self.group

        vehicle: dict[str, Any] | Unset = UNSET
        if not isinstance(self.vehicle, Unset):
            vehicle = self.vehicle.to_dict()

        customer_id: str | Unset = UNSET
        if not isinstance(self.customer_id, Unset):
            customer_id = str(self.customer_id)

        customer: None | str | Unset
        if isinstance(self.customer, Unset):
            customer = UNSET
        else:
            customer = self.customer

        phone: None | str | Unset
        if isinstance(self.phone, Unset):
            phone = UNSET
        else:
            phone = self.phone

        payer_kind: None | str | Unset
        if isinstance(self.payer_kind, Unset):
            payer_kind = UNSET
        else:
            payer_kind = self.payer_kind

        received_at: str | Unset = UNSET
        if not isinstance(self.received_at, Unset):
            received_at = self.received_at.isoformat()

        promised_at: None | str | Unset
        if isinstance(self.promised_at, Unset):
            promised_at = UNSET
        elif isinstance(self.promised_at, datetime.datetime):
            promised_at = self.promised_at.isoformat()
        else:
            promised_at = self.promised_at

        late = self.late

        total = self.total

        pending = self.pending

        insurer_total = self.insurer_total

        debt: int | None | Unset
        if isinstance(self.debt, Unset):
            debt = UNSET
        else:
            debt = self.debt

        advisor_user_id: str | Unset = UNSET
        if not isinstance(self.advisor_user_id, Unset):
            advisor_user_id = str(self.advisor_user_id)

        bay_id: None | str | Unset
        if isinstance(self.bay_id, Unset):
            bay_id = UNSET
        elif isinstance(self.bay_id, UUID):
            bay_id = str(self.bay_id)
        else:
            bay_id = self.bay_id

        bay: None | str | Unset
        if isinstance(self.bay, Unset):
            bay = UNSET
        else:
            bay = self.bay

        technicians: list[str] | None | Unset
        if isinstance(self.technicians, Unset):
            technicians = UNSET
        elif isinstance(self.technicians, list):
            technicians = self.technicians


        else:
            technicians = self.technicians

        tasks_done = self.tasks_done

        tasks_total = self.tasks_total

        is_warranty = self.is_warranty

        roadside_status: None | str | Unset
        if isinstance(self.roadside_status, Unset):
            roadside_status = UNSET
        else:
            roadside_status = self.roadside_status

        booking_id: None | str | Unset
        if isinstance(self.booking_id, Unset):
            booking_id = UNSET
        elif isinstance(self.booking_id, UUID):
            booking_id = str(self.booking_id)
        else:
            booking_id = self.booking_id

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

        done_at: None | str | Unset
        if isinstance(self.done_at, Unset):
            done_at = UNSET
        elif isinstance(self.done_at, datetime.datetime):
            done_at = self.done_at.isoformat()
        else:
            done_at = self.done_at

        settled_at: None | str | Unset
        if isinstance(self.settled_at, Unset):
            settled_at = UNSET
        elif isinstance(self.settled_at, datetime.datetime):
            settled_at = self.settled_at.isoformat()
        else:
            settled_at = self.settled_at

        delivered_at: None | str | Unset
        if isinstance(self.delivered_at, Unset):
            delivered_at = UNSET
        elif isinstance(self.delivered_at, datetime.datetime):
            delivered_at = self.delivered_at.isoformat()
        else:
            delivered_at = self.delivered_at

        collecting = self.collecting

        batch_code: None | str | Unset
        if isinstance(self.batch_code, Unset):
            batch_code = UNSET
        else:
            batch_code = self.batch_code

        complaint: None | str | Unset
        if isinstance(self.complaint, Unset):
            complaint = UNSET
        else:
            complaint = self.complaint


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if status is not UNSET:
            field_dict["status"] = status
        if group is not UNSET:
            field_dict["group"] = group
        if vehicle is not UNSET:
            field_dict["vehicle"] = vehicle
        if customer_id is not UNSET:
            field_dict["customerId"] = customer_id
        if customer is not UNSET:
            field_dict["customer"] = customer
        if phone is not UNSET:
            field_dict["phone"] = phone
        if payer_kind is not UNSET:
            field_dict["payerKind"] = payer_kind
        if received_at is not UNSET:
            field_dict["receivedAt"] = received_at
        if promised_at is not UNSET:
            field_dict["promisedAt"] = promised_at
        if late is not UNSET:
            field_dict["late"] = late
        if total is not UNSET:
            field_dict["total"] = total
        if pending is not UNSET:
            field_dict["pending"] = pending
        if insurer_total is not UNSET:
            field_dict["insurerTotal"] = insurer_total
        if debt is not UNSET:
            field_dict["debt"] = debt
        if advisor_user_id is not UNSET:
            field_dict["advisorUserId"] = advisor_user_id
        if bay_id is not UNSET:
            field_dict["bayId"] = bay_id
        if bay is not UNSET:
            field_dict["bay"] = bay
        if technicians is not UNSET:
            field_dict["technicians"] = technicians
        if tasks_done is not UNSET:
            field_dict["tasksDone"] = tasks_done
        if tasks_total is not UNSET:
            field_dict["tasksTotal"] = tasks_total
        if is_warranty is not UNSET:
            field_dict["isWarranty"] = is_warranty
        if roadside_status is not UNSET:
            field_dict["roadsideStatus"] = roadside_status
        if booking_id is not UNSET:
            field_dict["bookingId"] = booking_id
        if order_id is not UNSET:
            field_dict["orderId"] = order_id
        if order_code is not UNSET:
            field_dict["orderCode"] = order_code
        if done_at is not UNSET:
            field_dict["doneAt"] = done_at
        if settled_at is not UNSET:
            field_dict["settledAt"] = settled_at
        if delivered_at is not UNSET:
            field_dict["deliveredAt"] = delivered_at
        if collecting is not UNSET:
            field_dict["collecting"] = collecting
        if batch_code is not UNSET:
            field_dict["batchCode"] = batch_code
        if complaint is not UNSET:
            field_dict["complaint"] = complaint

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.vehicle_card import VehicleCard # noqa: PLC0415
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


        _branch_id = d.pop("branchId", UNSET)
        branch_id: UUID | Unset
        if isinstance(_branch_id,  Unset):
            branch_id = UNSET
        else:
            branch_id = UUID(_branch_id)




        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_group(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        group = _parse_group(d.pop("group", UNSET))


        _vehicle = d.pop("vehicle", UNSET)
        vehicle: VehicleCard | Unset
        if isinstance(_vehicle,  Unset):
            vehicle = UNSET
        else:
            vehicle = VehicleCard.from_dict(_vehicle)




        _customer_id = d.pop("customerId", UNSET)
        customer_id: UUID | Unset
        if isinstance(_customer_id,  Unset):
            customer_id = UNSET
        else:
            customer_id = UUID(_customer_id)




        def _parse_customer(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer = _parse_customer(d.pop("customer", UNSET))


        def _parse_phone(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone = _parse_phone(d.pop("phone", UNSET))


        def _parse_payer_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        payer_kind = _parse_payer_kind(d.pop("payerKind", UNSET))


        _received_at = d.pop("receivedAt", UNSET)
        received_at: datetime.datetime | Unset
        if isinstance(_received_at,  Unset):
            received_at = UNSET
        else:
            received_at = datetime.datetime.fromisoformat(_received_at)




        def _parse_promised_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                promised_at_type_0 = datetime.datetime.fromisoformat(data)



                return promised_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        promised_at = _parse_promised_at(d.pop("promisedAt", UNSET))


        late = d.pop("late", UNSET)

        total = d.pop("total", UNSET)

        pending = d.pop("pending", UNSET)

        insurer_total = d.pop("insurerTotal", UNSET)

        def _parse_debt(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        debt = _parse_debt(d.pop("debt", UNSET))


        _advisor_user_id = d.pop("advisorUserId", UNSET)
        advisor_user_id: UUID | Unset
        if isinstance(_advisor_user_id,  Unset):
            advisor_user_id = UNSET
        else:
            advisor_user_id = UUID(_advisor_user_id)




        def _parse_bay_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                bay_id_type_0 = UUID(data)



                return bay_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        bay_id = _parse_bay_id(d.pop("bayId", UNSET))


        def _parse_bay(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bay = _parse_bay(d.pop("bay", UNSET))


        def _parse_technicians(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                technicians_type_0 = cast(list[str], data)

                return technicians_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        technicians = _parse_technicians(d.pop("technicians", UNSET))


        tasks_done = d.pop("tasksDone", UNSET)

        tasks_total = d.pop("tasksTotal", UNSET)

        is_warranty = d.pop("isWarranty", UNSET)

        def _parse_roadside_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        roadside_status = _parse_roadside_status(d.pop("roadsideStatus", UNSET))


        def _parse_booking_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                booking_id_type_0 = UUID(data)



                return booking_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        booking_id = _parse_booking_id(d.pop("bookingId", UNSET))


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


        def _parse_done_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                done_at_type_0 = datetime.datetime.fromisoformat(data)



                return done_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        done_at = _parse_done_at(d.pop("doneAt", UNSET))


        def _parse_settled_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                settled_at_type_0 = datetime.datetime.fromisoformat(data)



                return settled_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        settled_at = _parse_settled_at(d.pop("settledAt", UNSET))


        def _parse_delivered_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                delivered_at_type_0 = datetime.datetime.fromisoformat(data)



                return delivered_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        delivered_at = _parse_delivered_at(d.pop("deliveredAt", UNSET))


        collecting = d.pop("collecting", UNSET)

        def _parse_batch_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        batch_code = _parse_batch_code(d.pop("batchCode", UNSET))


        def _parse_complaint(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        complaint = _parse_complaint(d.pop("complaint", UNSET))


        work_order_row_dto = cls(
            id=id,
            code=code,
            branch_id=branch_id,
            status=status,
            group=group,
            vehicle=vehicle,
            customer_id=customer_id,
            customer=customer,
            phone=phone,
            payer_kind=payer_kind,
            received_at=received_at,
            promised_at=promised_at,
            late=late,
            total=total,
            pending=pending,
            insurer_total=insurer_total,
            debt=debt,
            advisor_user_id=advisor_user_id,
            bay_id=bay_id,
            bay=bay,
            technicians=technicians,
            tasks_done=tasks_done,
            tasks_total=tasks_total,
            is_warranty=is_warranty,
            roadside_status=roadside_status,
            booking_id=booking_id,
            order_id=order_id,
            order_code=order_code,
            done_at=done_at,
            settled_at=settled_at,
            delivered_at=delivered_at,
            collecting=collecting,
            batch_code=batch_code,
            complaint=complaint,
        )

        return work_order_row_dto

