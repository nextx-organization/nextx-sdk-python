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






T = TypeVar("T", bound="CallbackDto")



@_attrs_define
class CallbackDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    phone_number: None | str | Unset = UNSET
    """ Số điện thoại """
    queue_id: None | Unset | UUID = UNSET
    """ Id nhóm trực tổng đài """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    attempts: int | Unset = UNSET
    """ Số lần đã thử """
    scheduled_at: datetime.datetime | Unset = UNSET
    """ Thời điểm hẹn """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    result_call_id: None | Unset | UUID = UNSET
    """ Id cuộc gọi lại đã thực hiện """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        phone_number: None | str | Unset
        if isinstance(self.phone_number, Unset):
            phone_number = UNSET
        else:
            phone_number = self.phone_number

        queue_id: None | str | Unset
        if isinstance(self.queue_id, Unset):
            queue_id = UNSET
        elif isinstance(self.queue_id, UUID):
            queue_id = str(self.queue_id)
        else:
            queue_id = self.queue_id

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        attempts = self.attempts

        scheduled_at: str | Unset = UNSET
        if not isinstance(self.scheduled_at, Unset):
            scheduled_at = self.scheduled_at.isoformat()

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        result_call_id: None | str | Unset
        if isinstance(self.result_call_id, Unset):
            result_call_id = UNSET
        elif isinstance(self.result_call_id, UUID):
            result_call_id = str(self.result_call_id)
        else:
            result_call_id = self.result_call_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if phone_number is not UNSET:
            field_dict["phoneNumber"] = phone_number
        if queue_id is not UNSET:
            field_dict["queueId"] = queue_id
        if status is not UNSET:
            field_dict["status"] = status
        if attempts is not UNSET:
            field_dict["attempts"] = attempts
        if scheduled_at is not UNSET:
            field_dict["scheduledAt"] = scheduled_at
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if result_call_id is not UNSET:
            field_dict["resultCallId"] = result_call_id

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




        def _parse_phone_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_number = _parse_phone_number(d.pop("phoneNumber", UNSET))


        def _parse_queue_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                queue_id_type_0 = UUID(data)



                return queue_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        queue_id = _parse_queue_id(d.pop("queueId", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        attempts = d.pop("attempts", UNSET)

        _scheduled_at = d.pop("scheduledAt", UNSET)
        scheduled_at: datetime.datetime | Unset
        if isinstance(_scheduled_at,  Unset):
            scheduled_at = UNSET
        else:
            scheduled_at = datetime.datetime.fromisoformat(_scheduled_at)




        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_result_call_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                result_call_id_type_0 = UUID(data)



                return result_call_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        result_call_id = _parse_result_call_id(d.pop("resultCallId", UNSET))


        callback_dto = cls(
            id=id,
            phone_number=phone_number,
            queue_id=queue_id,
            status=status,
            attempts=attempts,
            scheduled_at=scheduled_at,
            created_at=created_at,
            result_call_id=result_call_id,
        )

        return callback_dto

