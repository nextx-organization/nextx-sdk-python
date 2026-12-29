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
  from ..models.update_appointment_request_custom_fields_type_0 import UpdateAppointmentRequestCustomFieldsType0





T = TypeVar("T", bound="UpdateAppointmentRequest")



@_attrs_define
class UpdateAppointmentRequest:
    

    title: None | str
    """ Tiêu đề """
    appointment_type: None | str
    """ Loại lịch hẹn; nhiều giá trị cách nhau bằng dấu phẩy """
    start_time: datetime.datetime | Unset = UNSET
    """ Giờ bắt đầu """
    end_time: datetime.datetime | Unset = UNSET
    """ Giờ kết thúc """
    location: None | str | Unset = UNSET
    """ Địa điểm """
    location_type: None | str | Unset = UNSET
    """ Hình thức gặp """
    reminder_minutes: int | Unset = UNSET
    """ Nhắc trước bao nhiêu phút """
    assignee_id: None | Unset | UUID = UNSET
    """ Id người được giao """
    custom_fields: None | Unset | UpdateAppointmentRequestCustomFieldsType0 = UNSET
    """ Giá trị các trường tuỳ chỉnh, dạng mã trường và giá trị """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """





    def to_dict(self) -> dict[str, Any]:
        from ..models.update_appointment_request_custom_fields_type_0 import UpdateAppointmentRequestCustomFieldsType0 # noqa: PLC0415
        title: None | str
        title = self.title

        appointment_type: None | str
        appointment_type = self.appointment_type

        start_time: str | Unset = UNSET
        if not isinstance(self.start_time, Unset):
            start_time = self.start_time.isoformat()

        end_time: str | Unset = UNSET
        if not isinstance(self.end_time, Unset):
            end_time = self.end_time.isoformat()

        location: None | str | Unset
        if isinstance(self.location, Unset):
            location = UNSET
        else:
            location = self.location

        location_type: None | str | Unset
        if isinstance(self.location_type, Unset):
            location_type = UNSET
        else:
            location_type = self.location_type

        reminder_minutes = self.reminder_minutes

        assignee_id: None | str | Unset
        if isinstance(self.assignee_id, Unset):
            assignee_id = UNSET
        elif isinstance(self.assignee_id, UUID):
            assignee_id = str(self.assignee_id)
        else:
            assignee_id = self.assignee_id

        custom_fields: dict[str, Any] | None | Unset
        if isinstance(self.custom_fields, Unset):
            custom_fields = UNSET
        elif isinstance(self.custom_fields, UpdateAppointmentRequestCustomFieldsType0):
            custom_fields = self.custom_fields.to_dict()
        else:
            custom_fields = self.custom_fields

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "title": title,
            "appointmentType": appointment_type,
        })
        if start_time is not UNSET:
            field_dict["startTime"] = start_time
        if end_time is not UNSET:
            field_dict["endTime"] = end_time
        if location is not UNSET:
            field_dict["location"] = location
        if location_type is not UNSET:
            field_dict["locationType"] = location_type
        if reminder_minutes is not UNSET:
            field_dict["reminderMinutes"] = reminder_minutes
        if assignee_id is not UNSET:
            field_dict["assigneeId"] = assignee_id
        if custom_fields is not UNSET:
            field_dict["customFields"] = custom_fields
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.update_appointment_request_custom_fields_type_0 import UpdateAppointmentRequestCustomFieldsType0 # noqa: PLC0415
        d = dict(src_dict)
        def _parse_title(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        title = _parse_title(d.pop("title"))


        def _parse_appointment_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        appointment_type = _parse_appointment_type(d.pop("appointmentType"))


        _start_time = d.pop("startTime", UNSET)
        start_time: datetime.datetime | Unset
        if isinstance(_start_time,  Unset):
            start_time = UNSET
        else:
            start_time = datetime.datetime.fromisoformat(_start_time)




        _end_time = d.pop("endTime", UNSET)
        end_time: datetime.datetime | Unset
        if isinstance(_end_time,  Unset):
            end_time = UNSET
        else:
            end_time = datetime.datetime.fromisoformat(_end_time)




        def _parse_location(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location = _parse_location(d.pop("location", UNSET))


        def _parse_location_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        location_type = _parse_location_type(d.pop("locationType", UNSET))


        reminder_minutes = d.pop("reminderMinutes", UNSET)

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


        def _parse_custom_fields(data: object) -> None | Unset | UpdateAppointmentRequestCustomFieldsType0:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                custom_fields_type_0 = UpdateAppointmentRequestCustomFieldsType0.from_dict(data)



                return custom_fields_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UpdateAppointmentRequestCustomFieldsType0, data)

        custom_fields = _parse_custom_fields(d.pop("customFields", UNSET))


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


        update_appointment_request = cls(
            title=title,
            appointment_type=appointment_type,
            start_time=start_time,
            end_time=end_time,
            location=location,
            location_type=location_type,
            reminder_minutes=reminder_minutes,
            assignee_id=assignee_id,
            custom_fields=custom_fields,
            branch_id=branch_id,
        )

        return update_appointment_request

