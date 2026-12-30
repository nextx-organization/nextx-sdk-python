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






T = TypeVar("T", bound="ReportExportStatusDto")



@_attrs_define
class ReportExportStatusDto:
    

    job_id: UUID | Unset = UNSET
    """ Id tác vụ chạy nền """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    download_url: None | str | Unset = UNSET
    """ Đường dẫn tải về """
    expires_at: datetime.datetime | None | Unset = UNSET
    """ Hết hạn lúc """
    error_message: None | str | Unset = UNSET
    """ Nội dung lỗi """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    report_type: None | str | Unset = UNSET
    """ Loại báo cáo """
    format_: None | str | Unset = UNSET
    """ Định dạng tệp """
    supported_formats: list[str] | None | Unset = UNSET
    """ Các định dạng tải được """
    download_blocked_reason: None | str | Unset = UNSET
    """ Lý do không tải được """





    def to_dict(self) -> dict[str, Any]:
        job_id: str | Unset = UNSET
        if not isinstance(self.job_id, Unset):
            job_id = str(self.job_id)

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        download_url: None | str | Unset
        if isinstance(self.download_url, Unset):
            download_url = UNSET
        else:
            download_url = self.download_url

        expires_at: None | str | Unset
        if isinstance(self.expires_at, Unset):
            expires_at = UNSET
        elif isinstance(self.expires_at, datetime.datetime):
            expires_at = self.expires_at.isoformat()
        else:
            expires_at = self.expires_at

        error_message: None | str | Unset
        if isinstance(self.error_message, Unset):
            error_message = UNSET
        else:
            error_message = self.error_message

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        report_type: None | str | Unset
        if isinstance(self.report_type, Unset):
            report_type = UNSET
        else:
            report_type = self.report_type

        format_: None | str | Unset
        if isinstance(self.format_, Unset):
            format_ = UNSET
        else:
            format_ = self.format_

        supported_formats: list[str] | None | Unset
        if isinstance(self.supported_formats, Unset):
            supported_formats = UNSET
        elif isinstance(self.supported_formats, list):
            supported_formats = self.supported_formats


        else:
            supported_formats = self.supported_formats

        download_blocked_reason: None | str | Unset
        if isinstance(self.download_blocked_reason, Unset):
            download_blocked_reason = UNSET
        else:
            download_blocked_reason = self.download_blocked_reason


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if job_id is not UNSET:
            field_dict["jobId"] = job_id
        if status is not UNSET:
            field_dict["status"] = status
        if download_url is not UNSET:
            field_dict["downloadUrl"] = download_url
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if error_message is not UNSET:
            field_dict["errorMessage"] = error_message
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if report_type is not UNSET:
            field_dict["reportType"] = report_type
        if format_ is not UNSET:
            field_dict["format"] = format_
        if supported_formats is not UNSET:
            field_dict["supportedFormats"] = supported_formats
        if download_blocked_reason is not UNSET:
            field_dict["downloadBlockedReason"] = download_blocked_reason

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


        def _parse_download_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        download_url = _parse_download_url(d.pop("downloadUrl", UNSET))


        def _parse_expires_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expires_at_type_0 = datetime.datetime.fromisoformat(data)



                return expires_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        expires_at = _parse_expires_at(d.pop("expiresAt", UNSET))


        def _parse_error_message(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        error_message = _parse_error_message(d.pop("errorMessage", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_report_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        report_type = _parse_report_type(d.pop("reportType", UNSET))


        def _parse_format_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        format_ = _parse_format_(d.pop("format", UNSET))


        def _parse_supported_formats(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                supported_formats_type_0 = cast(list[str], data)

                return supported_formats_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        supported_formats = _parse_supported_formats(d.pop("supportedFormats", UNSET))


        def _parse_download_blocked_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        download_blocked_reason = _parse_download_blocked_reason(d.pop("downloadBlockedReason", UNSET))


        report_export_status_dto = cls(
            job_id=job_id,
            status=status,
            download_url=download_url,
            expires_at=expires_at,
            error_message=error_message,
            created_at=created_at,
            report_type=report_type,
            format_=format_,
            supported_formats=supported_formats,
            download_blocked_reason=download_blocked_reason,
        )

        return report_export_status_dto

