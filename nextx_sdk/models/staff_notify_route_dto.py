from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="StaffNotifyRouteDto")



@_attrs_define
class StaffNotifyRouteDto:
    

    job: None | str
    """ Loại thông báo """
    roles: list[str] | None
    """ Các vai trò đang nhận """
    is_default: bool
    """ Là mặc định """
    default_roles: list[str] | None
    """ Các vai trò nhận theo mặc định """





    def to_dict(self) -> dict[str, Any]:
        job: None | str
        job = self.job

        roles: list[str] | None
        if isinstance(self.roles, list):
            roles = self.roles


        else:
            roles = self.roles

        is_default = self.is_default

        default_roles: list[str] | None
        if isinstance(self.default_roles, list):
            default_roles = self.default_roles


        else:
            default_roles = self.default_roles


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "job": job,
            "roles": roles,
            "isDefault": is_default,
            "defaultRoles": default_roles,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_job(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        job = _parse_job(d.pop("job"))


        def _parse_roles(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                roles_type_0 = cast(list[str], data)

                return roles_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        roles = _parse_roles(d.pop("roles"))


        is_default = d.pop("isDefault")

        def _parse_default_roles(data: object) -> list[str] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                default_roles_type_0 = cast(list[str], data)

                return default_roles_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None, data)

        default_roles = _parse_default_roles(d.pop("defaultRoles"))


        staff_notify_route_dto = cls(
            job=job,
            roles=roles,
            is_default=is_default,
            default_roles=default_roles,
        )

        return staff_notify_route_dto

