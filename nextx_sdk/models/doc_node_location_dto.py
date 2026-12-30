from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.doc_node_location_dto_node_type import check_doc_node_location_dto_node_type
from ..models.doc_node_location_dto_node_type import DocNodeLocationDtoNodeType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="DocNodeLocationDto")



@_attrs_define
class DocNodeLocationDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    node_type: DocNodeLocationDtoNodeType | Unset = UNSET
    """ Loại mục trong Tài liệu """
    name: None | str | Unset = UNSET
    """ Tên """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        node_type: str | Unset = UNSET
        if not isinstance(self.node_type, Unset):
            node_type = self.node_type


        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if node_type is not UNSET:
            field_dict["nodeType"] = node_type
        if name is not UNSET:
            field_dict["name"] = name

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




        _node_type = d.pop("nodeType", UNSET)
        node_type: DocNodeLocationDtoNodeType | Unset
        if isinstance(_node_type,  Unset):
            node_type = UNSET
        else:
            node_type = check_doc_node_location_dto_node_type(_node_type)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        doc_node_location_dto = cls(
            id=id,
            node_type=node_type,
            name=name,
        )

        return doc_node_location_dto

