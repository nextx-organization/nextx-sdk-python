from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="UpsertIntegrationContactResultDto")



@_attrs_define
class UpsertIntegrationContactResultDto:
    

    contact_id: UUID | Unset = UNSET
    """ Id khách hàng trong CRM """
    code: None | str | Unset = UNSET
    """ Mã """
    is_new: bool | Unset = UNSET
    """ Vừa được tạo mới """
    updated: bool | Unset = UNSET
    """ Số đã cập nhật """
    matched_by: None | str | Unset = UNSET
    """ Khớp với khách cũ theo tiêu chí nào """





    def to_dict(self) -> dict[str, Any]:
        contact_id: str | Unset = UNSET
        if not isinstance(self.contact_id, Unset):
            contact_id = str(self.contact_id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        is_new = self.is_new

        updated = self.updated

        matched_by: None | str | Unset
        if isinstance(self.matched_by, Unset):
            matched_by = UNSET
        else:
            matched_by = self.matched_by


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if contact_id is not UNSET:
            field_dict["contactId"] = contact_id
        if code is not UNSET:
            field_dict["code"] = code
        if is_new is not UNSET:
            field_dict["isNew"] = is_new
        if updated is not UNSET:
            field_dict["updated"] = updated
        if matched_by is not UNSET:
            field_dict["matchedBy"] = matched_by

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _contact_id = d.pop("contactId", UNSET)
        contact_id: UUID | Unset
        if isinstance(_contact_id,  Unset):
            contact_id = UNSET
        else:
            contact_id = UUID(_contact_id)




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        is_new = d.pop("isNew", UNSET)

        updated = d.pop("updated", UNSET)

        def _parse_matched_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        matched_by = _parse_matched_by(d.pop("matchedBy", UNSET))


        upsert_integration_contact_result_dto = cls(
            contact_id=contact_id,
            code=code,
            is_new=is_new,
            updated=updated,
            matched_by=matched_by,
        )

        return upsert_integration_contact_result_dto

