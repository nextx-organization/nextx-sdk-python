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
  from ..models.recognition_sessions_dto import RecognitionSessionsDto





T = TypeVar("T", bound="RecognitionRowDto")



@_attrs_define
class RecognitionRowDto:
    

    entitlement_id: UUID | Unset = UNSET
    """ Id gói của khách """
    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    contact_name: None | str | Unset = UNSET
    """ Tên khách """
    contact_phone: None | str | Unset = UNSET
    """ Số điện thoại của khách """
    sold_on: datetime.date | Unset = UNSET
    """ Ngày bán """
    order_code: None | str | Unset = UNSET
    """ Mã đơn hàng """
    price: float | Unset = UNSET
    """ Giá, VND """
    paid: float | Unset = UNSET
    """ Đã thu, VND """
    recognized: float | Unset = UNSET
    """ Doanh thu đã ghi nhận, VND """
    unserved: float | Unset = UNSET
    """ Đã thu nhưng chưa làm, VND """
    closed: bool | Unset = UNSET
    """ `true` khi gói đã đóng """
    posted: bool | Unset = UNSET
    """ `true` khi đã vào sổ kế toán """
    waiting: None | str | Unset = UNSET
    """ Lý do chưa ghi sổ được """
    matched: bool | Unset = UNSET
    """ `true` khi số buổi khớp với sổ """
    sessions: list[RecognitionSessionsDto] | None | Unset = UNSET
    """ Số buổi theo từng dịch vụ """





    def to_dict(self) -> dict[str, Any]:
        from ..models.recognition_sessions_dto import RecognitionSessionsDto # noqa: PLC0415
        entitlement_id: str | Unset = UNSET
        if not isinstance(self.entitlement_id, Unset):
            entitlement_id = str(self.entitlement_id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        contact_id: str | Unset = UNSET
        if not isinstance(self.contact_id, Unset):
            contact_id = str(self.contact_id)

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

        sold_on: str | Unset = UNSET
        if not isinstance(self.sold_on, Unset):
            sold_on = self.sold_on.isoformat()

        order_code: None | str | Unset
        if isinstance(self.order_code, Unset):
            order_code = UNSET
        else:
            order_code = self.order_code

        price = self.price

        paid = self.paid

        recognized = self.recognized

        unserved = self.unserved

        closed = self.closed

        posted = self.posted

        waiting: None | str | Unset
        if isinstance(self.waiting, Unset):
            waiting = UNSET
        else:
            waiting = self.waiting

        matched = self.matched

        sessions: list[dict[str, Any]] | None | Unset
        if isinstance(self.sessions, Unset):
            sessions = UNSET
        elif isinstance(self.sessions, list):
            sessions = []
            for sessions_type_0_item_data in self.sessions:
                sessions_type_0_item = sessions_type_0_item_data.to_dict()
                sessions.append(sessions_type_0_item)


        else:
            sessions = self.sessions


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if entitlement_id is not UNSET:
            field_dict["entitlementId"] = entitlement_id
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if contact_name is not UNSET:
            field_dict["contactName"] = contact_name
        if contact_phone is not UNSET:
            field_dict["contactPhone"] = contact_phone
        if sold_on is not UNSET:
            field_dict["soldOn"] = sold_on
        if order_code is not UNSET:
            field_dict["orderCode"] = order_code
        if price is not UNSET:
            field_dict["price"] = price
        if paid is not UNSET:
            field_dict["paid"] = paid
        if recognized is not UNSET:
            field_dict["recognized"] = recognized
        if unserved is not UNSET:
            field_dict["unserved"] = unserved
        if closed is not UNSET:
            field_dict["closed"] = closed
        if posted is not UNSET:
            field_dict["posted"] = posted
        if waiting is not UNSET:
            field_dict["waiting"] = waiting
        if matched is not UNSET:
            field_dict["matched"] = matched
        if sessions is not UNSET:
            field_dict["sessions"] = sessions

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.recognition_sessions_dto import RecognitionSessionsDto # noqa: PLC0415
        d = dict(src_dict)
        _entitlement_id = d.pop("entitlementId", UNSET)
        entitlement_id: UUID | Unset
        if isinstance(_entitlement_id,  Unset):
            entitlement_id = UNSET
        else:
            entitlement_id = UUID(_entitlement_id)




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        _contact_id = d.pop("contactId", UNSET)
        contact_id: UUID | Unset
        if isinstance(_contact_id,  Unset):
            contact_id = UNSET
        else:
            contact_id = UUID(_contact_id)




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


        _sold_on = d.pop("soldOn", UNSET)
        sold_on: datetime.date | Unset
        if isinstance(_sold_on,  Unset):
            sold_on = UNSET
        else:
            sold_on = datetime.date.fromisoformat(_sold_on)




        def _parse_order_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_code = _parse_order_code(d.pop("orderCode", UNSET))


        price = d.pop("price", UNSET)

        paid = d.pop("paid", UNSET)

        recognized = d.pop("recognized", UNSET)

        unserved = d.pop("unserved", UNSET)

        closed = d.pop("closed", UNSET)

        posted = d.pop("posted", UNSET)

        def _parse_waiting(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        waiting = _parse_waiting(d.pop("waiting", UNSET))


        matched = d.pop("matched", UNSET)

        def _parse_sessions(data: object) -> list[RecognitionSessionsDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sessions_type_0 = []
                _sessions_type_0 = data
                for sessions_type_0_item_data in (_sessions_type_0):
                    sessions_type_0_item = RecognitionSessionsDto.from_dict(sessions_type_0_item_data)



                    sessions_type_0.append(sessions_type_0_item)

                return sessions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RecognitionSessionsDto] | None | Unset, data)

        sessions = _parse_sessions(d.pop("sessions", UNSET))


        recognition_row_dto = cls(
            entitlement_id=entitlement_id,
            code=code,
            name=name,
            contact_id=contact_id,
            contact_name=contact_name,
            contact_phone=contact_phone,
            sold_on=sold_on,
            order_code=order_code,
            price=price,
            paid=paid,
            recognized=recognized,
            unserved=unserved,
            closed=closed,
            posted=posted,
            waiting=waiting,
            matched=matched,
            sessions=sessions,
        )

        return recognition_row_dto

