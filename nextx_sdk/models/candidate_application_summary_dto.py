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






T = TypeVar("T", bound="CandidateApplicationSummaryDto")



@_attrs_define
class CandidateApplicationSummaryDto:
    

    application_id: UUID | Unset = UNSET
    """ Id lần ứng tuyển """
    job_posting_id: UUID | Unset = UNSET
    """ Id tin tuyển dụng """
    job_title: None | str | Unset = UNSET
    """ Chức danh """
    stage_code: None | str | Unset = UNSET
    """ Mã vòng tuyển """
    stage_label: None | str | Unset = UNSET
    """ Tên vòng tuyển """
    applied_at: datetime.datetime | Unset = UNSET
    """ Lúc ứng tuyển """
    hired_at: datetime.datetime | None | Unset = UNSET
    """ Lúc nhận việc """
    rejected_at: datetime.datetime | None | Unset = UNSET
    """ Từ chối lúc """





    def to_dict(self) -> dict[str, Any]:
        application_id: str | Unset = UNSET
        if not isinstance(self.application_id, Unset):
            application_id = str(self.application_id)

        job_posting_id: str | Unset = UNSET
        if not isinstance(self.job_posting_id, Unset):
            job_posting_id = str(self.job_posting_id)

        job_title: None | str | Unset
        if isinstance(self.job_title, Unset):
            job_title = UNSET
        else:
            job_title = self.job_title

        stage_code: None | str | Unset
        if isinstance(self.stage_code, Unset):
            stage_code = UNSET
        else:
            stage_code = self.stage_code

        stage_label: None | str | Unset
        if isinstance(self.stage_label, Unset):
            stage_label = UNSET
        else:
            stage_label = self.stage_label

        applied_at: str | Unset = UNSET
        if not isinstance(self.applied_at, Unset):
            applied_at = self.applied_at.isoformat()

        hired_at: None | str | Unset
        if isinstance(self.hired_at, Unset):
            hired_at = UNSET
        elif isinstance(self.hired_at, datetime.datetime):
            hired_at = self.hired_at.isoformat()
        else:
            hired_at = self.hired_at

        rejected_at: None | str | Unset
        if isinstance(self.rejected_at, Unset):
            rejected_at = UNSET
        elif isinstance(self.rejected_at, datetime.datetime):
            rejected_at = self.rejected_at.isoformat()
        else:
            rejected_at = self.rejected_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if application_id is not UNSET:
            field_dict["applicationId"] = application_id
        if job_posting_id is not UNSET:
            field_dict["jobPostingId"] = job_posting_id
        if job_title is not UNSET:
            field_dict["jobTitle"] = job_title
        if stage_code is not UNSET:
            field_dict["stageCode"] = stage_code
        if stage_label is not UNSET:
            field_dict["stageLabel"] = stage_label
        if applied_at is not UNSET:
            field_dict["appliedAt"] = applied_at
        if hired_at is not UNSET:
            field_dict["hiredAt"] = hired_at
        if rejected_at is not UNSET:
            field_dict["rejectedAt"] = rejected_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _application_id = d.pop("applicationId", UNSET)
        application_id: UUID | Unset
        if isinstance(_application_id,  Unset):
            application_id = UNSET
        else:
            application_id = UUID(_application_id)




        _job_posting_id = d.pop("jobPostingId", UNSET)
        job_posting_id: UUID | Unset
        if isinstance(_job_posting_id,  Unset):
            job_posting_id = UNSET
        else:
            job_posting_id = UUID(_job_posting_id)




        def _parse_job_title(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        job_title = _parse_job_title(d.pop("jobTitle", UNSET))


        def _parse_stage_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stage_code = _parse_stage_code(d.pop("stageCode", UNSET))


        def _parse_stage_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        stage_label = _parse_stage_label(d.pop("stageLabel", UNSET))


        _applied_at = d.pop("appliedAt", UNSET)
        applied_at: datetime.datetime | Unset
        if isinstance(_applied_at,  Unset):
            applied_at = UNSET
        else:
            applied_at = datetime.datetime.fromisoformat(_applied_at)




        def _parse_hired_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                hired_at_type_0 = datetime.datetime.fromisoformat(data)



                return hired_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        hired_at = _parse_hired_at(d.pop("hiredAt", UNSET))


        def _parse_rejected_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                rejected_at_type_0 = datetime.datetime.fromisoformat(data)



                return rejected_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        rejected_at = _parse_rejected_at(d.pop("rejectedAt", UNSET))


        candidate_application_summary_dto = cls(
            application_id=application_id,
            job_posting_id=job_posting_id,
            job_title=job_title,
            stage_code=stage_code,
            stage_label=stage_label,
            applied_at=applied_at,
            hired_at=hired_at,
            rejected_at=rejected_at,
        )

        return candidate_application_summary_dto

