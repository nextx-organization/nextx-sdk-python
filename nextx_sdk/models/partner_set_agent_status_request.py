from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.partner_set_agent_status_request_status import check_partner_set_agent_status_request_status
from ..models.partner_set_agent_status_request_status import PartnerSetAgentStatusRequestStatus
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PartnerSetAgentStatusRequest")



@_attrs_define
class PartnerSetAgentStatusRequest:
    

    status: PartnerSetAgentStatusRequestStatus
    """ Trạng thái """
    reason: None | str | Unset = UNSET
    """ Lý do """





    def to_dict(self) -> dict[str, Any]:
        status: str = self.status

        reason: None | str | Unset
        if isinstance(self.reason, Unset):
            reason = UNSET
        else:
            reason = self.reason


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "status": status,
        })
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        status = check_partner_set_agent_status_request_status(d.pop("status"))




        def _parse_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reason = _parse_reason(d.pop("reason", UNSET))


        partner_set_agent_status_request = cls(
            status=status,
            reason=reason,
        )

        return partner_set_agent_status_request

