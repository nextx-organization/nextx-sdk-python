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
  from ..models.care_reason_dto import CareReasonDto
  from ..models.last_contact import LastContact





T = TypeVar("T", bound="CareRowDto")



@_attrs_define
class CareRowDto:
    

    contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    name: None | str | Unset = UNSET
    """ Tên """
    phone: None | str | Unset = UNSET
    """ Số điện thoại """
    assignee_id: None | Unset | UUID = UNSET
    """ Id người được giao """
    reasons: list[CareReasonDto] | None | Unset = UNSET
    """ Lý do nên gọi lại """
    last_at: datetime.datetime | None | Unset = UNSET
    """ Lần gần nhất """
    remaining: int | None | Unset = UNSET
    """ Số còn lại """
    total: int | None | Unset = UNSET
    """ Tổng cộng """
    last_contact: LastContact | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.care_reason_dto import CareReasonDto # noqa: PLC0415
        from ..models.last_contact import LastContact # noqa: PLC0415
        contact_id: str | Unset = UNSET
        if not isinstance(self.contact_id, Unset):
            contact_id = str(self.contact_id)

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

        assignee_id: None | str | Unset
        if isinstance(self.assignee_id, Unset):
            assignee_id = UNSET
        elif isinstance(self.assignee_id, UUID):
            assignee_id = str(self.assignee_id)
        else:
            assignee_id = self.assignee_id

        reasons: list[dict[str, Any]] | None | Unset
        if isinstance(self.reasons, Unset):
            reasons = UNSET
        elif isinstance(self.reasons, list):
            reasons = []
            for reasons_type_0_item_data in self.reasons:
                reasons_type_0_item = reasons_type_0_item_data.to_dict()
                reasons.append(reasons_type_0_item)


        else:
            reasons = self.reasons

        last_at: None | str | Unset
        if isinstance(self.last_at, Unset):
            last_at = UNSET
        elif isinstance(self.last_at, datetime.datetime):
            last_at = self.last_at.isoformat()
        else:
            last_at = self.last_at

        remaining: int | None | Unset
        if isinstance(self.remaining, Unset):
            remaining = UNSET
        else:
            remaining = self.remaining

        total: int | None | Unset
        if isinstance(self.total, Unset):
            total = UNSET
        else:
            total = self.total

        last_contact: dict[str, Any] | Unset = UNSET
        if not isinstance(self.last_contact, Unset):
            last_contact = self.last_contact.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if name is not UNSET:
            field_dict["name"] = name
        if phone is not UNSET:
            field_dict["phone"] = phone
        if assignee_id is not UNSET:
            field_dict["assigneeId"] = assignee_id
        if reasons is not UNSET:
            field_dict["reasons"] = reasons
        if last_at is not UNSET:
            field_dict["lastAt"] = last_at
        if remaining is not UNSET:
            field_dict["remaining"] = remaining
        if total is not UNSET:
            field_dict["total"] = total
        if last_contact is not UNSET:
            field_dict["lastContact"] = last_contact

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.care_reason_dto import CareReasonDto # noqa: PLC0415
        from ..models.last_contact import LastContact # noqa: PLC0415
        d = dict(src_dict)
        _contact_id = d.pop("contactId", UNSET)
        contact_id: UUID | Unset
        if isinstance(_contact_id,  Unset):
            contact_id = UNSET
        else:
            contact_id = UUID(_contact_id)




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


        def _parse_assignee_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assignee_id_type_0 = UUID(data)



                return assignee_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        assignee_id = _parse_assignee_id(d.pop("assigneeId", UNSET))


        def _parse_reasons(data: object) -> list[CareReasonDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                reasons_type_0 = []
                _reasons_type_0 = data
                for reasons_type_0_item_data in (_reasons_type_0):
                    reasons_type_0_item = CareReasonDto.from_dict(reasons_type_0_item_data)



                    reasons_type_0.append(reasons_type_0_item)

                return reasons_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CareReasonDto] | None | Unset, data)

        reasons = _parse_reasons(d.pop("reasons", UNSET))


        def _parse_last_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_at = _parse_last_at(d.pop("lastAt", UNSET))


        def _parse_remaining(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        remaining = _parse_remaining(d.pop("remaining", UNSET))


        def _parse_total(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        total = _parse_total(d.pop("total", UNSET))


        _last_contact = d.pop("lastContact", UNSET)
        last_contact: LastContact | Unset
        if isinstance(_last_contact,  Unset):
            last_contact = UNSET
        else:
            last_contact = LastContact.from_dict(_last_contact)




        care_row_dto = cls(
            contact_id=contact_id,
            name=name,
            phone=phone,
            assignee_id=assignee_id,
            reasons=reasons,
            last_at=last_at,
            remaining=remaining,
            total=total,
            last_contact=last_contact,
        )

        return care_row_dto

