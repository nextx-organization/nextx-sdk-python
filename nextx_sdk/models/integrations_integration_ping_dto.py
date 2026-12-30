from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="IntegrationsIntegrationPingDto")



@_attrs_define
class IntegrationsIntegrationPingDto:
    

    ok: bool
    """ Thành công """
    workspace_id: UUID
    """ Id công ty trên NextX """
    server_time: datetime.datetime
    """ Giờ máy chủ """





    def to_dict(self) -> dict[str, Any]:
        ok = self.ok

        workspace_id = str(self.workspace_id)

        server_time = self.server_time.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "ok": ok,
            "workspaceId": workspace_id,
            "serverTime": server_time,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        ok = d.pop("ok")

        workspace_id = UUID(d.pop("workspaceId"))




        server_time = datetime.datetime.fromisoformat(d.pop("serverTime"))




        integrations_integration_ping_dto = cls(
            ok=ok,
            workspace_id=workspace_id,
            server_time=server_time,
        )

        return integrations_integration_ping_dto

