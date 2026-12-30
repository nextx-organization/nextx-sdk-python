from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="AgentStatusItemDto")



@_attrs_define
class AgentStatusItemDto:
    

    agent_id: UUID | Unset = UNSET
    """ Id nhân viên tổng đài """
    display_name: None | str | Unset = UNSET
    """ Tên hiển thị """
    extension: None | str | Unset = UNSET
    """ Số máy nhánh """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    current_call_id: None | Unset | UUID = UNSET
    """ Id cuộc gọi đang diễn ra """
    status_duration_sec: int | Unset = UNSET
    """ Số giây đã ở trạng thái này """





    def to_dict(self) -> dict[str, Any]:
        agent_id: str | Unset = UNSET
        if not isinstance(self.agent_id, Unset):
            agent_id = str(self.agent_id)

        display_name: None | str | Unset
        if isinstance(self.display_name, Unset):
            display_name = UNSET
        else:
            display_name = self.display_name

        extension: None | str | Unset
        if isinstance(self.extension, Unset):
            extension = UNSET
        else:
            extension = self.extension

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        current_call_id: None | str | Unset
        if isinstance(self.current_call_id, Unset):
            current_call_id = UNSET
        elif isinstance(self.current_call_id, UUID):
            current_call_id = str(self.current_call_id)
        else:
            current_call_id = self.current_call_id

        status_duration_sec = self.status_duration_sec


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if agent_id is not UNSET:
            field_dict["agentId"] = agent_id
        if display_name is not UNSET:
            field_dict["displayName"] = display_name
        if extension is not UNSET:
            field_dict["extension"] = extension
        if status is not UNSET:
            field_dict["status"] = status
        if current_call_id is not UNSET:
            field_dict["currentCallId"] = current_call_id
        if status_duration_sec is not UNSET:
            field_dict["statusDurationSec"] = status_duration_sec

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _agent_id = d.pop("agentId", UNSET)
        agent_id: UUID | Unset
        if isinstance(_agent_id,  Unset):
            agent_id = UNSET
        else:
            agent_id = UUID(_agent_id)




        def _parse_display_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        display_name = _parse_display_name(d.pop("displayName", UNSET))


        def _parse_extension(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        extension = _parse_extension(d.pop("extension", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_current_call_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                current_call_id_type_0 = UUID(data)



                return current_call_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        current_call_id = _parse_current_call_id(d.pop("currentCallId", UNSET))


        status_duration_sec = d.pop("statusDurationSec", UNSET)

        agent_status_item_dto = cls(
            agent_id=agent_id,
            display_name=display_name,
            extension=extension,
            status=status,
            current_call_id=current_call_id,
            status_duration_sec=status_duration_sec,
        )

        return agent_status_item_dto

