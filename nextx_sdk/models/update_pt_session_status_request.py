from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.update_pt_session_status_request_new_status import check_update_pt_session_status_request_new_status
from ..models.update_pt_session_status_request_new_status import UpdatePtSessionStatusRequestNewStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.member_attendance_request import MemberAttendanceRequest





T = TypeVar("T", bound="UpdatePtSessionStatusRequest")



@_attrs_define
class UpdatePtSessionStatusRequest:
    

    new_status: UpdatePtSessionStatusRequestNewStatus
    """ Trạng thái mới """
    cancel_reason: None | str | Unset = UNSET
    """ Lý do huỷ """
    attendances: list[MemberAttendanceRequest] | None | Unset = UNSET
    """ Điểm danh từng hội viên trong buổi. Cần ít nhất một người `ATTENDED` khi hoàn tất buổi mà chưa ai điểm danh.
    """
    assign_pt_user_id: None | Unset | UUID = UNSET
    """ Id huấn luyện viên được gán cho buổi. Bắt buộc khi xác nhận buổi chưa có huấn luyện viên. """
    no_show_note: None | str | Unset = UNSET
    """ Ghi chú khi hội viên không đến """





    def to_dict(self) -> dict[str, Any]:
        from ..models.member_attendance_request import MemberAttendanceRequest # noqa: PLC0415
        new_status: str = self.new_status

        cancel_reason: None | str | Unset
        if isinstance(self.cancel_reason, Unset):
            cancel_reason = UNSET
        else:
            cancel_reason = self.cancel_reason

        attendances: list[dict[str, Any]] | None | Unset
        if isinstance(self.attendances, Unset):
            attendances = UNSET
        elif isinstance(self.attendances, list):
            attendances = []
            for attendances_type_0_item_data in self.attendances:
                attendances_type_0_item = attendances_type_0_item_data.to_dict()
                attendances.append(attendances_type_0_item)


        else:
            attendances = self.attendances

        assign_pt_user_id: None | str | Unset
        if isinstance(self.assign_pt_user_id, Unset):
            assign_pt_user_id = UNSET
        elif isinstance(self.assign_pt_user_id, UUID):
            assign_pt_user_id = str(self.assign_pt_user_id)
        else:
            assign_pt_user_id = self.assign_pt_user_id

        no_show_note: None | str | Unset
        if isinstance(self.no_show_note, Unset):
            no_show_note = UNSET
        else:
            no_show_note = self.no_show_note


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "newStatus": new_status,
        })
        if cancel_reason is not UNSET:
            field_dict["cancelReason"] = cancel_reason
        if attendances is not UNSET:
            field_dict["attendances"] = attendances
        if assign_pt_user_id is not UNSET:
            field_dict["assignPtUserId"] = assign_pt_user_id
        if no_show_note is not UNSET:
            field_dict["noShowNote"] = no_show_note

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.member_attendance_request import MemberAttendanceRequest # noqa: PLC0415
        d = dict(src_dict)
        new_status = check_update_pt_session_status_request_new_status(d.pop("newStatus"))




        def _parse_cancel_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        cancel_reason = _parse_cancel_reason(d.pop("cancelReason", UNSET))


        def _parse_attendances(data: object) -> list[MemberAttendanceRequest] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                attendances_type_0 = []
                _attendances_type_0 = data
                for attendances_type_0_item_data in (_attendances_type_0):
                    attendances_type_0_item = MemberAttendanceRequest.from_dict(attendances_type_0_item_data)



                    attendances_type_0.append(attendances_type_0_item)

                return attendances_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MemberAttendanceRequest] | None | Unset, data)

        attendances = _parse_attendances(d.pop("attendances", UNSET))


        def _parse_assign_pt_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assign_pt_user_id_type_0 = UUID(data)



                return assign_pt_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        assign_pt_user_id = _parse_assign_pt_user_id(d.pop("assignPtUserId", UNSET))


        def _parse_no_show_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        no_show_note = _parse_no_show_note(d.pop("noShowNote", UNSET))


        update_pt_session_status_request = cls(
            new_status=new_status,
            cancel_reason=cancel_reason,
            attendances=attendances,
            assign_pt_user_id=assign_pt_user_id,
            no_show_note=no_show_note,
        )

        return update_pt_session_status_request

