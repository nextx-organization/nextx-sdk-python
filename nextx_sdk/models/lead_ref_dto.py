from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="LeadRefDto")



@_attrs_define
class LeadRefDto:
    

    lead_id: UUID | Unset = UNSET
    """ Id lead """
    code: None | str | Unset = UNSET
    """ Mã """
    is_new: bool | Unset = UNSET
    """ Vừa được tạo mới """





    def to_dict(self) -> dict[str, Any]:
        lead_id: str | Unset = UNSET
        if not isinstance(self.lead_id, Unset):
            lead_id = str(self.lead_id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        is_new = self.is_new


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if lead_id is not UNSET:
            field_dict["leadId"] = lead_id
        if code is not UNSET:
            field_dict["code"] = code
        if is_new is not UNSET:
            field_dict["isNew"] = is_new

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _lead_id = d.pop("leadId", UNSET)
        lead_id: UUID | Unset
        if isinstance(_lead_id,  Unset):
            lead_id = UNSET
        else:
            lead_id = UUID(_lead_id)




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        is_new = d.pop("isNew", UNSET)

        lead_ref_dto = cls(
            lead_id=lead_id,
            code=code,
            is_new=is_new,
        )

        return lead_ref_dto

