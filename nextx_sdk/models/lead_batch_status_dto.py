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






T = TypeVar("T", bound="LeadBatchStatusDto")



@_attrs_define
class LeadBatchStatusDto:
    

    job_id: UUID | Unset = UNSET
    """ Id tác vụ chạy nền """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    total_rows: int | None | Unset = UNSET
    """ Tổng số dòng """
    processed_rows: int | Unset = UNSET
    """ Số dòng đã xử lý """
    failed_rows: int | Unset = UNSET
    """ Số dòng lỗi """
    skipped_rows: int | Unset = UNSET
    """ Số dòng bỏ qua """
    error_message: None | str | Unset = UNSET
    """ Nội dung lỗi """
    completed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm hoàn tất """





    def to_dict(self) -> dict[str, Any]:
        job_id: str | Unset = UNSET
        if not isinstance(self.job_id, Unset):
            job_id = str(self.job_id)

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        total_rows: int | None | Unset
        if isinstance(self.total_rows, Unset):
            total_rows = UNSET
        else:
            total_rows = self.total_rows

        processed_rows = self.processed_rows

        failed_rows = self.failed_rows

        skipped_rows = self.skipped_rows

        error_message: None | str | Unset
        if isinstance(self.error_message, Unset):
            error_message = UNSET
        else:
            error_message = self.error_message

        completed_at: None | str | Unset
        if isinstance(self.completed_at, Unset):
            completed_at = UNSET
        elif isinstance(self.completed_at, datetime.datetime):
            completed_at = self.completed_at.isoformat()
        else:
            completed_at = self.completed_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if job_id is not UNSET:
            field_dict["jobId"] = job_id
        if status is not UNSET:
            field_dict["status"] = status
        if total_rows is not UNSET:
            field_dict["totalRows"] = total_rows
        if processed_rows is not UNSET:
            field_dict["processedRows"] = processed_rows
        if failed_rows is not UNSET:
            field_dict["failedRows"] = failed_rows
        if skipped_rows is not UNSET:
            field_dict["skippedRows"] = skipped_rows
        if error_message is not UNSET:
            field_dict["errorMessage"] = error_message
        if completed_at is not UNSET:
            field_dict["completedAt"] = completed_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _job_id = d.pop("jobId", UNSET)
        job_id: UUID | Unset
        if isinstance(_job_id,  Unset):
            job_id = UNSET
        else:
            job_id = UUID(_job_id)




        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_total_rows(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        total_rows = _parse_total_rows(d.pop("totalRows", UNSET))


        processed_rows = d.pop("processedRows", UNSET)

        failed_rows = d.pop("failedRows", UNSET)

        skipped_rows = d.pop("skippedRows", UNSET)

        def _parse_error_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_message = _parse_error_message(d.pop("errorMessage", UNSET))


        def _parse_completed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                completed_at_type_0 = datetime.datetime.fromisoformat(data)



                return completed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        completed_at = _parse_completed_at(d.pop("completedAt", UNSET))


        lead_batch_status_dto = cls(
            job_id=job_id,
            status=status,
            total_rows=total_rows,
            processed_rows=processed_rows,
            failed_rows=failed_rows,
            skipped_rows=skipped_rows,
            error_message=error_message,
            completed_at=completed_at,
        )

        return lead_batch_status_dto

