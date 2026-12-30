from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.project_bom_dto_status import check_project_bom_dto_status
from ..models.project_bom_dto_status import ProjectBomDtoStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ProjectBomDto")



@_attrs_define
class ProjectBomDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    version: int | Unset = UNSET
    """ Phiên bản """
    status: ProjectBomDtoStatus | Unset = UNSET
    """ Trạng thái """
    draft_version: int | None | Unset = UNSET
    """ Phiên bản định mức đang soạn """
    change_id: None | Unset | UUID = UNSET
    """ Id phiếu thay đổi kỹ thuật đang mở """
    change_code: None | str | Unset = UNSET
    """ Mã phiếu thay đổi kỹ thuật đang mở """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        version = self.version

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        draft_version: int | None | Unset
        if isinstance(self.draft_version, Unset):
            draft_version = UNSET
        else:
            draft_version = self.draft_version

        change_id: None | str | Unset
        if isinstance(self.change_id, Unset):
            change_id = UNSET
        elif isinstance(self.change_id, UUID):
            change_id = str(self.change_id)
        else:
            change_id = self.change_id

        change_code: None | str | Unset
        if isinstance(self.change_code, Unset):
            change_code = UNSET
        else:
            change_code = self.change_code


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if version is not UNSET:
            field_dict["version"] = version
        if status is not UNSET:
            field_dict["status"] = status
        if draft_version is not UNSET:
            field_dict["draftVersion"] = draft_version
        if change_id is not UNSET:
            field_dict["changeId"] = change_id
        if change_code is not UNSET:
            field_dict["changeCode"] = change_code

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        version = d.pop("version", UNSET)

        _status = d.pop("status", UNSET)
        status: ProjectBomDtoStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_project_bom_dto_status(_status)




        def _parse_draft_version(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        draft_version = _parse_draft_version(d.pop("draftVersion", UNSET))


        def _parse_change_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                change_id_type_0 = UUID(data)



                return change_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        change_id = _parse_change_id(d.pop("changeId", UNSET))


        def _parse_change_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        change_code = _parse_change_code(d.pop("changeCode", UNSET))


        project_bom_dto = cls(
            id=id,
            code=code,
            version=version,
            status=status,
            draft_version=draft_version,
            change_id=change_id,
            change_code=change_code,
        )

        return project_bom_dto

