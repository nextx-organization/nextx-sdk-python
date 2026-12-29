from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.lead_batch_rejected_row import LeadBatchRejectedRow





T = TypeVar("T", bound="SubmitLeadBatchResponse")



@_attrs_define
class SubmitLeadBatchResponse:
    

    job_id: UUID | Unset = UNSET
    """ Id tác vụ chạy nền """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    message: None | str | Unset = UNSET
    """ Nội dung """
    unmatched_sources: list[str] | None | Unset = UNSET
    """ Các nguồn không nhận ra """
    accepted: int | Unset = UNSET
    """ Số bản ghi đã nhận """
    rejected_rows: list[LeadBatchRejectedRow] | None | Unset = UNSET
    """ Các dòng bị từ chối """





    def to_dict(self) -> dict[str, Any]:
        from ..models.lead_batch_rejected_row import LeadBatchRejectedRow # noqa: PLC0415
        job_id: str | Unset = UNSET
        if not isinstance(self.job_id, Unset):
            job_id = str(self.job_id)

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        message: None | str | Unset
        if isinstance(self.message, Unset):
            message = UNSET
        else:
            message = self.message

        unmatched_sources: list[str] | None | Unset
        if isinstance(self.unmatched_sources, Unset):
            unmatched_sources = UNSET
        elif isinstance(self.unmatched_sources, list):
            unmatched_sources = self.unmatched_sources


        else:
            unmatched_sources = self.unmatched_sources

        accepted = self.accepted

        rejected_rows: list[dict[str, Any]] | None | Unset
        if isinstance(self.rejected_rows, Unset):
            rejected_rows = UNSET
        elif isinstance(self.rejected_rows, list):
            rejected_rows = []
            for rejected_rows_type_0_item_data in self.rejected_rows:
                rejected_rows_type_0_item = rejected_rows_type_0_item_data.to_dict()
                rejected_rows.append(rejected_rows_type_0_item)


        else:
            rejected_rows = self.rejected_rows


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if job_id is not UNSET:
            field_dict["jobId"] = job_id
        if status is not UNSET:
            field_dict["status"] = status
        if message is not UNSET:
            field_dict["message"] = message
        if unmatched_sources is not UNSET:
            field_dict["unmatchedSources"] = unmatched_sources
        if accepted is not UNSET:
            field_dict["accepted"] = accepted
        if rejected_rows is not UNSET:
            field_dict["rejectedRows"] = rejected_rows

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.lead_batch_rejected_row import LeadBatchRejectedRow # noqa: PLC0415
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


        def _parse_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        message = _parse_message(d.pop("message", UNSET))


        def _parse_unmatched_sources(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                unmatched_sources_type_0 = cast(list[str], data)

                return unmatched_sources_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        unmatched_sources = _parse_unmatched_sources(d.pop("unmatchedSources", UNSET))


        accepted = d.pop("accepted", UNSET)

        def _parse_rejected_rows(data: object) -> list[LeadBatchRejectedRow] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rejected_rows_type_0 = []
                _rejected_rows_type_0 = data
                for rejected_rows_type_0_item_data in (_rejected_rows_type_0):
                    rejected_rows_type_0_item = LeadBatchRejectedRow.from_dict(rejected_rows_type_0_item_data)



                    rejected_rows_type_0.append(rejected_rows_type_0_item)

                return rejected_rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[LeadBatchRejectedRow] | None | Unset, data)

        rejected_rows = _parse_rejected_rows(d.pop("rejectedRows", UNSET))


        submit_lead_batch_response = cls(
            job_id=job_id,
            status=status,
            message=message,
            unmatched_sources=unmatched_sources,
            accepted=accepted,
            rejected_rows=rejected_rows,
        )

        return submit_lead_batch_response

