from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="SyncContractSigningStatusResult")



@_attrs_define
class SyncContractSigningStatusResult:
    

    status: None | str | Unset = UNSET
    """ Trạng thái """
    changed: bool | Unset = UNSET
    """ Có thay đổi """
    signed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm ký """
    signed_pdf_key: None | str | Unset = UNSET
    """ Khoá tệp PDF đã ký """





    def to_dict(self) -> dict[str, Any]:
        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        changed = self.changed

        signed_at: None | str | Unset
        if isinstance(self.signed_at, Unset):
            signed_at = UNSET
        elif isinstance(self.signed_at, datetime.datetime):
            signed_at = self.signed_at.isoformat()
        else:
            signed_at = self.signed_at

        signed_pdf_key: None | str | Unset
        if isinstance(self.signed_pdf_key, Unset):
            signed_pdf_key = UNSET
        else:
            signed_pdf_key = self.signed_pdf_key


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if status is not UNSET:
            field_dict["status"] = status
        if changed is not UNSET:
            field_dict["changed"] = changed
        if signed_at is not UNSET:
            field_dict["signedAt"] = signed_at
        if signed_pdf_key is not UNSET:
            field_dict["signedPdfKey"] = signed_pdf_key

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        changed = d.pop("changed", UNSET)

        def _parse_signed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                signed_at_type_0 = datetime.datetime.fromisoformat(data)



                return signed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        signed_at = _parse_signed_at(d.pop("signedAt", UNSET))


        def _parse_signed_pdf_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        signed_pdf_key = _parse_signed_pdf_key(d.pop("signedPdfKey", UNSET))


        sync_contract_signing_status_result = cls(
            status=status,
            changed=changed,
            signed_at=signed_at,
            signed_pdf_key=signed_pdf_key,
        )

        return sync_contract_signing_status_result

