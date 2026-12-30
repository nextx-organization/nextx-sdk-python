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






T = TypeVar("T", bound="IntegrationPingDto")



@_attrs_define
class IntegrationPingDto:
    

    ok: bool | Unset = UNSET
    """ Thành công """
    workspace_id: UUID | Unset = UNSET
    """ Id công ty trên NextX """
    server_time: datetime.datetime | Unset = UNSET
    """ Giờ máy chủ """





    def to_dict(self) -> dict[str, Any]:
        ok = self.ok

        workspace_id: str | Unset = UNSET
        if not isinstance(self.workspace_id, Unset):
            workspace_id = str(self.workspace_id)

        server_time: str | Unset = UNSET
        if not isinstance(self.server_time, Unset):
            server_time = self.server_time.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if ok is not UNSET:
            field_dict["ok"] = ok
        if workspace_id is not UNSET:
            field_dict["workspaceId"] = workspace_id
        if server_time is not UNSET:
            field_dict["serverTime"] = server_time

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ok = d.pop("ok", UNSET)

        _workspace_id = d.pop("workspaceId", UNSET)
        workspace_id: UUID | Unset
        if isinstance(_workspace_id,  Unset):
            workspace_id = UNSET
        else:
            workspace_id = UUID(_workspace_id)




        _server_time = d.pop("serverTime", UNSET)
        server_time: datetime.datetime | Unset
        if isinstance(_server_time,  Unset):
            server_time = UNSET
        else:
            server_time = datetime.datetime.fromisoformat(_server_time)




        integration_ping_dto = cls(
            ok=ok,
            workspace_id=workspace_id,
            server_time=server_time,
        )

        return integration_ping_dto

