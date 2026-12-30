from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset






T = TypeVar("T", bound="ChatVisibilitySettings")



@_attrs_define
class ChatVisibilitySettings:
    

    follow_crm_owner: bool | Unset = UNSET
    queue_managers_only: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        follow_crm_owner = self.follow_crm_owner

        queue_managers_only = self.queue_managers_only


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if follow_crm_owner is not UNSET:
            field_dict["followCrmOwner"] = follow_crm_owner
        if queue_managers_only is not UNSET:
            field_dict["queueManagersOnly"] = queue_managers_only

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        follow_crm_owner = d.pop("followCrmOwner", UNSET)

        queue_managers_only = d.pop("queueManagersOnly", UNSET)

        chat_visibility_settings = cls(
            follow_crm_owner=follow_crm_owner,
            queue_managers_only=queue_managers_only,
        )

        return chat_visibility_settings

