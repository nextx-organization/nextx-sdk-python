from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.campaign_run_dto_status import CampaignRunDtoStatus
from ..models.campaign_run_dto_status import check_campaign_run_dto_status
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="CampaignRunDto")



@_attrs_define
class CampaignRunDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    campaign_id: UUID | Unset = UNSET
    """ Id chiến dịch """
    status: CampaignRunDtoStatus | Unset = UNSET
    """ Trạng thái """
    started_at: datetime.datetime | Unset = UNSET
    """ Thời điểm bắt đầu """
    ended_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm kết thúc """
    started_by_name: None | str | Unset = UNSET
    """ Người bắt đầu """
    total: int | Unset = UNSET
    """ Tổng cộng """
    dialed: int | Unset = UNSET
    """ Số cuộc đã quay """
    answered: int | Unset = UNSET
    """ Số cuộc đã nghe """
    no_answer: int | Unset = UNSET
    """ Số cuộc không ai nghe """
    wrong_number: int | Unset = UNSET
    """ Số cuộc nhầm số """
    abandoned: int | Unset = UNSET
    """ Số cuộc khách bỏ trước khi được nghe """
    skipped: int | Unset = UNSET
    """ Số bản ghi bỏ qua """
    remaining: int | Unset = UNSET
    """ Số còn lại """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        campaign_id: str | Unset = UNSET
        if not isinstance(self.campaign_id, Unset):
            campaign_id = str(self.campaign_id)

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        started_at: str | Unset = UNSET
        if not isinstance(self.started_at, Unset):
            started_at = self.started_at.isoformat()

        ended_at: None | str | Unset
        if isinstance(self.ended_at, Unset):
            ended_at = UNSET
        elif isinstance(self.ended_at, datetime.datetime):
            ended_at = self.ended_at.isoformat()
        else:
            ended_at = self.ended_at

        started_by_name: None | str | Unset
        if isinstance(self.started_by_name, Unset):
            started_by_name = UNSET
        else:
            started_by_name = self.started_by_name

        total = self.total

        dialed = self.dialed

        answered = self.answered

        no_answer = self.no_answer

        wrong_number = self.wrong_number

        abandoned = self.abandoned

        skipped = self.skipped

        remaining = self.remaining


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if campaign_id is not UNSET:
            field_dict["campaignId"] = campaign_id
        if status is not UNSET:
            field_dict["status"] = status
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if ended_at is not UNSET:
            field_dict["endedAt"] = ended_at
        if started_by_name is not UNSET:
            field_dict["startedByName"] = started_by_name
        if total is not UNSET:
            field_dict["total"] = total
        if dialed is not UNSET:
            field_dict["dialed"] = dialed
        if answered is not UNSET:
            field_dict["answered"] = answered
        if no_answer is not UNSET:
            field_dict["noAnswer"] = no_answer
        if wrong_number is not UNSET:
            field_dict["wrongNumber"] = wrong_number
        if abandoned is not UNSET:
            field_dict["abandoned"] = abandoned
        if skipped is not UNSET:
            field_dict["skipped"] = skipped
        if remaining is not UNSET:
            field_dict["remaining"] = remaining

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




        _campaign_id = d.pop("campaignId", UNSET)
        campaign_id: UUID | Unset
        if isinstance(_campaign_id,  Unset):
            campaign_id = UNSET
        else:
            campaign_id = UUID(_campaign_id)




        _status = d.pop("status", UNSET)
        status: CampaignRunDtoStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_campaign_run_dto_status(_status)




        _started_at = d.pop("startedAt", UNSET)
        started_at: datetime.datetime | Unset
        if isinstance(_started_at,  Unset):
            started_at = UNSET
        else:
            started_at = datetime.datetime.fromisoformat(_started_at)




        def _parse_ended_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                ended_at_type_0 = datetime.datetime.fromisoformat(data)



                return ended_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        ended_at = _parse_ended_at(d.pop("endedAt", UNSET))


        def _parse_started_by_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        started_by_name = _parse_started_by_name(d.pop("startedByName", UNSET))


        total = d.pop("total", UNSET)

        dialed = d.pop("dialed", UNSET)

        answered = d.pop("answered", UNSET)

        no_answer = d.pop("noAnswer", UNSET)

        wrong_number = d.pop("wrongNumber", UNSET)

        abandoned = d.pop("abandoned", UNSET)

        skipped = d.pop("skipped", UNSET)

        remaining = d.pop("remaining", UNSET)

        campaign_run_dto = cls(
            id=id,
            campaign_id=campaign_id,
            status=status,
            started_at=started_at,
            ended_at=ended_at,
            started_by_name=started_by_name,
            total=total,
            dialed=dialed,
            answered=answered,
            no_answer=no_answer,
            wrong_number=wrong_number,
            abandoned=abandoned,
            skipped=skipped,
            remaining=remaining,
        )

        return campaign_run_dto

