from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="PtSessionMemberRequest")



@_attrs_define
class PtSessionMemberRequest:
    

    gym_profile_id: UUID
    """ Id hồ sơ hội viên """
    subscription_id: UUID
    """ Id gói đã đăng ký """
    service_code: None | str | Unset = UNSET
    """ Mã dịch vụ """





    def to_dict(self) -> dict[str, Any]:
        gym_profile_id = str(self.gym_profile_id)

        subscription_id = str(self.subscription_id)

        service_code: None | str | Unset
        if isinstance(self.service_code, Unset):
            service_code = UNSET
        else:
            service_code = self.service_code


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "gymProfileId": gym_profile_id,
            "subscriptionId": subscription_id,
        })
        if service_code is not UNSET:
            field_dict["serviceCode"] = service_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        gym_profile_id = UUID(d.pop("gymProfileId"))




        subscription_id = UUID(d.pop("subscriptionId"))




        def _parse_service_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_code = _parse_service_code(d.pop("serviceCode", UNSET))


        pt_session_member_request = cls(
            gym_profile_id=gym_profile_id,
            subscription_id=subscription_id,
            service_code=service_code,
        )

        return pt_session_member_request

