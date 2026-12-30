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






T = TypeVar("T", bound="MissedFollowupItemDto")



@_attrs_define
class MissedFollowupItemDto:
    

    phone_number: None | str | Unset = UNSET
    """ Số điện thoại """
    crm_contact_id: None | Unset | UUID = UNSET
    """ Id khách hàng trong CRM """
    crm_contact_name: None | str | Unset = UNSET
    """ Tên khách trong CRM """
    queue_id: None | Unset | UUID = UNSET
    """ Id nhóm trực tổng đài """
    first_missed_at: datetime.datetime | Unset = UNSET
    """ Lần gọi nhỡ đầu tiên """
    last_missed_at: datetime.datetime | Unset = UNSET
    """ Lần gọi nhỡ gần nhất """
    missed_count: int | Unset = UNSET
    """ Số cuộc nhỡ """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    followup_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm liên hệ lại """
    followup_user_id: None | Unset | UUID = UNSET
    """ Id người liên hệ lại """
    minutes_to_followup: int | None | Unset = UNSET
    """ Số phút đến khi liên hệ lại """
    assignee_user_id: None | Unset | UUID = UNSET
    """ Id tài khoản người phụ trách """
    assignee_team_id: None | Unset | UUID = UNSET
    """ Id đội phụ trách """
    assignee_team_name: None | str | Unset = UNSET
    """ Tên đội phụ trách """





    def to_dict(self) -> dict[str, Any]:
        phone_number: None | str | Unset
        if isinstance(self.phone_number, Unset):
            phone_number = UNSET
        else:
            phone_number = self.phone_number

        crm_contact_id: None | str | Unset
        if isinstance(self.crm_contact_id, Unset):
            crm_contact_id = UNSET
        elif isinstance(self.crm_contact_id, UUID):
            crm_contact_id = str(self.crm_contact_id)
        else:
            crm_contact_id = self.crm_contact_id

        crm_contact_name: None | str | Unset
        if isinstance(self.crm_contact_name, Unset):
            crm_contact_name = UNSET
        else:
            crm_contact_name = self.crm_contact_name

        queue_id: None | str | Unset
        if isinstance(self.queue_id, Unset):
            queue_id = UNSET
        elif isinstance(self.queue_id, UUID):
            queue_id = str(self.queue_id)
        else:
            queue_id = self.queue_id

        first_missed_at: str | Unset = UNSET
        if not isinstance(self.first_missed_at, Unset):
            first_missed_at = self.first_missed_at.isoformat()

        last_missed_at: str | Unset = UNSET
        if not isinstance(self.last_missed_at, Unset):
            last_missed_at = self.last_missed_at.isoformat()

        missed_count = self.missed_count

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        followup_at: None | str | Unset
        if isinstance(self.followup_at, Unset):
            followup_at = UNSET
        elif isinstance(self.followup_at, datetime.datetime):
            followup_at = self.followup_at.isoformat()
        else:
            followup_at = self.followup_at

        followup_user_id: None | str | Unset
        if isinstance(self.followup_user_id, Unset):
            followup_user_id = UNSET
        elif isinstance(self.followup_user_id, UUID):
            followup_user_id = str(self.followup_user_id)
        else:
            followup_user_id = self.followup_user_id

        minutes_to_followup: int | None | Unset
        if isinstance(self.minutes_to_followup, Unset):
            minutes_to_followup = UNSET
        else:
            minutes_to_followup = self.minutes_to_followup

        assignee_user_id: None | str | Unset
        if isinstance(self.assignee_user_id, Unset):
            assignee_user_id = UNSET
        elif isinstance(self.assignee_user_id, UUID):
            assignee_user_id = str(self.assignee_user_id)
        else:
            assignee_user_id = self.assignee_user_id

        assignee_team_id: None | str | Unset
        if isinstance(self.assignee_team_id, Unset):
            assignee_team_id = UNSET
        elif isinstance(self.assignee_team_id, UUID):
            assignee_team_id = str(self.assignee_team_id)
        else:
            assignee_team_id = self.assignee_team_id

        assignee_team_name: None | str | Unset
        if isinstance(self.assignee_team_name, Unset):
            assignee_team_name = UNSET
        else:
            assignee_team_name = self.assignee_team_name


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if phone_number is not UNSET:
            field_dict["phoneNumber"] = phone_number
        if crm_contact_id is not UNSET:
            field_dict["crmContactId"] = crm_contact_id
        if crm_contact_name is not UNSET:
            field_dict["crmContactName"] = crm_contact_name
        if queue_id is not UNSET:
            field_dict["queueId"] = queue_id
        if first_missed_at is not UNSET:
            field_dict["firstMissedAt"] = first_missed_at
        if last_missed_at is not UNSET:
            field_dict["lastMissedAt"] = last_missed_at
        if missed_count is not UNSET:
            field_dict["missedCount"] = missed_count
        if status is not UNSET:
            field_dict["status"] = status
        if followup_at is not UNSET:
            field_dict["followupAt"] = followup_at
        if followup_user_id is not UNSET:
            field_dict["followupUserId"] = followup_user_id
        if minutes_to_followup is not UNSET:
            field_dict["minutesToFollowup"] = minutes_to_followup
        if assignee_user_id is not UNSET:
            field_dict["assigneeUserId"] = assignee_user_id
        if assignee_team_id is not UNSET:
            field_dict["assigneeTeamId"] = assignee_team_id
        if assignee_team_name is not UNSET:
            field_dict["assigneeTeamName"] = assignee_team_name

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_phone_number(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        phone_number = _parse_phone_number(d.pop("phoneNumber", UNSET))


        def _parse_crm_contact_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                crm_contact_id_type_0 = UUID(data)



                return crm_contact_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        crm_contact_id = _parse_crm_contact_id(d.pop("crmContactId", UNSET))


        def _parse_crm_contact_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        crm_contact_name = _parse_crm_contact_name(d.pop("crmContactName", UNSET))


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


        _first_missed_at = d.pop("firstMissedAt", UNSET)
        first_missed_at: datetime.datetime | Unset
        if isinstance(_first_missed_at,  Unset):
            first_missed_at = UNSET
        else:
            first_missed_at = datetime.datetime.fromisoformat(_first_missed_at)




        _last_missed_at = d.pop("lastMissedAt", UNSET)
        last_missed_at: datetime.datetime | Unset
        if isinstance(_last_missed_at,  Unset):
            last_missed_at = UNSET
        else:
            last_missed_at = datetime.datetime.fromisoformat(_last_missed_at)




        missed_count = d.pop("missedCount", UNSET)

        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_followup_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                followup_at_type_0 = datetime.datetime.fromisoformat(data)



                return followup_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        followup_at = _parse_followup_at(d.pop("followupAt", UNSET))


        def _parse_followup_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                followup_user_id_type_0 = UUID(data)



                return followup_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        followup_user_id = _parse_followup_user_id(d.pop("followupUserId", UNSET))


        def _parse_minutes_to_followup(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        minutes_to_followup = _parse_minutes_to_followup(d.pop("minutesToFollowup", UNSET))


        def _parse_assignee_user_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assignee_user_id_type_0 = UUID(data)



                return assignee_user_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        assignee_user_id = _parse_assignee_user_id(d.pop("assigneeUserId", UNSET))


        def _parse_assignee_team_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                assignee_team_id_type_0 = UUID(data)



                return assignee_team_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        assignee_team_id = _parse_assignee_team_id(d.pop("assigneeTeamId", UNSET))


        def _parse_assignee_team_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        assignee_team_name = _parse_assignee_team_name(d.pop("assigneeTeamName", UNSET))


        missed_followup_item_dto = cls(
            phone_number=phone_number,
            crm_contact_id=crm_contact_id,
            crm_contact_name=crm_contact_name,
            queue_id=queue_id,
            first_missed_at=first_missed_at,
            last_missed_at=last_missed_at,
            missed_count=missed_count,
            status=status,
            followup_at=followup_at,
            followup_user_id=followup_user_id,
            minutes_to_followup=minutes_to_followup,
            assignee_user_id=assignee_user_id,
            assignee_team_id=assignee_team_id,
            assignee_team_name=assignee_team_name,
        )

        return missed_followup_item_dto

