from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="ContractEsignSummaryDto")



@_attrs_define
class ContractEsignSummaryDto:
    

    status: None | str
    """ Trạng thái """
    sent_at: datetime.datetime
    """ Thời điểm gửi """
    expires_at: datetime.datetime
    """ Hết hạn lúc """
    closed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm đóng """
    close_reason: None | str | Unset = UNSET
    """ Lý do đóng """
    email: None | str | Unset = UNSET
    """ Địa chỉ email """





    def to_dict(self) -> dict[str, Any]:
        status: None | str
        status = self.status

        sent_at = self.sent_at.isoformat()

        expires_at = self.expires_at.isoformat()

        closed_at: None | str | Unset
        if isinstance(self.closed_at, Unset):
            closed_at = UNSET
        elif isinstance(self.closed_at, datetime.datetime):
            closed_at = self.closed_at.isoformat()
        else:
            closed_at = self.closed_at

        close_reason: None | str | Unset
        if isinstance(self.close_reason, Unset):
            close_reason = UNSET
        else:
            close_reason = self.close_reason

        email: None | str | Unset
        if isinstance(self.email, Unset):
            email = UNSET
        else:
            email = self.email


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "status": status,
            "sentAt": sent_at,
            "expiresAt": expires_at,
        })
        if closed_at is not UNSET:
            field_dict["closedAt"] = closed_at
        if close_reason is not UNSET:
            field_dict["closeReason"] = close_reason
        if email is not UNSET:
            field_dict["email"] = email

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_status(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        status = _parse_status(d.pop("status"))


        sent_at = datetime.datetime.fromisoformat(d.pop("sentAt"))




        expires_at = datetime.datetime.fromisoformat(d.pop("expiresAt"))




        def _parse_closed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closed_at_type_0 = datetime.datetime.fromisoformat(data)



                return closed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        closed_at = _parse_closed_at(d.pop("closedAt", UNSET))


        def _parse_close_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        close_reason = _parse_close_reason(d.pop("closeReason", UNSET))


        def _parse_email(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        email = _parse_email(d.pop("email", UNSET))


        contract_esign_summary_dto = cls(
            status=status,
            sent_at=sent_at,
            expires_at=expires_at,
            closed_at=closed_at,
            close_reason=close_reason,
            email=email,
        )

        return contract_esign_summary_dto

