from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CrmFieldMapDto")



@_attrs_define
class CrmFieldMapDto:
    

    crm_field: None | str
    """ Trường tương ứng trong CRM """
    create_if_not_exists: bool | Unset = UNSET
    """ Chưa có thì tạo mới """





    def to_dict(self) -> dict[str, Any]:
        crm_field: None | str
        crm_field = self.crm_field

        create_if_not_exists = self.create_if_not_exists


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "crmField": crm_field,
        })
        if create_if_not_exists is not UNSET:
            field_dict["createIfNotExists"] = create_if_not_exists

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_crm_field(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        crm_field = _parse_crm_field(d.pop("crmField"))


        create_if_not_exists = d.pop("createIfNotExists", UNSET)

        crm_field_map_dto = cls(
            crm_field=crm_field,
            create_if_not_exists=create_if_not_exists,
        )

        return crm_field_map_dto

