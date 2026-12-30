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






T = TypeVar("T", bound="SegmentDetailDto")



@_attrs_define
class SegmentDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    color: None | str | Unset = UNSET
    """ Màu hiển thị """
    description: None | str | Unset = UNSET
    """ Mô tả """
    filter_rules: None | str | Unset = UNSET
    """ Điều kiện lọc của nhóm, dạng chuỗi JSON """
    result_count: int | Unset = UNSET
    """ Số khách khớp ở lần tính gần nhất """
    last_evaluated_at: datetime.datetime | None | Unset = UNSET
    """ Lần tính lại gần nhất """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    visibility: None | str | Unset = UNSET
    """ Ai thấy nhóm này: `Private` chỉ người tạo, `Workspace` cả công ty """
    owner_id: None | Unset | UUID = UNSET
    """ Id người tạo nhóm """
    is_pinned: bool | Unset = UNSET
    """ Đã ghim """
    is_default: bool | Unset = UNSET
    """ Là mặc định """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        color: None | str | Unset
        if isinstance(self.color, Unset):
            color = UNSET
        else:
            color = self.color

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        filter_rules: None | str | Unset
        if isinstance(self.filter_rules, Unset):
            filter_rules = UNSET
        else:
            filter_rules = self.filter_rules

        result_count = self.result_count

        last_evaluated_at: None | str | Unset
        if isinstance(self.last_evaluated_at, Unset):
            last_evaluated_at = UNSET
        elif isinstance(self.last_evaluated_at, datetime.datetime):
            last_evaluated_at = self.last_evaluated_at.isoformat()
        else:
            last_evaluated_at = self.last_evaluated_at

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        visibility: None | str | Unset
        if isinstance(self.visibility, Unset):
            visibility = UNSET
        else:
            visibility = self.visibility

        owner_id: None | str | Unset
        if isinstance(self.owner_id, Unset):
            owner_id = UNSET
        elif isinstance(self.owner_id, UUID):
            owner_id = str(self.owner_id)
        else:
            owner_id = self.owner_id

        is_pinned = self.is_pinned

        is_default = self.is_default


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if color is not UNSET:
            field_dict["color"] = color
        if description is not UNSET:
            field_dict["description"] = description
        if filter_rules is not UNSET:
            field_dict["filterRules"] = filter_rules
        if result_count is not UNSET:
            field_dict["resultCount"] = result_count
        if last_evaluated_at is not UNSET:
            field_dict["lastEvaluatedAt"] = last_evaluated_at
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if visibility is not UNSET:
            field_dict["visibility"] = visibility
        if owner_id is not UNSET:
            field_dict["ownerId"] = owner_id
        if is_pinned is not UNSET:
            field_dict["isPinned"] = is_pinned
        if is_default is not UNSET:
            field_dict["isDefault"] = is_default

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




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_color(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        color = _parse_color(d.pop("color", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_filter_rules(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        filter_rules = _parse_filter_rules(d.pop("filterRules", UNSET))


        result_count = d.pop("resultCount", UNSET)

        def _parse_last_evaluated_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_evaluated_at_type_0 = datetime.datetime.fromisoformat(data)



                return last_evaluated_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_evaluated_at = _parse_last_evaluated_at(d.pop("lastEvaluatedAt", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_visibility(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        visibility = _parse_visibility(d.pop("visibility", UNSET))


        def _parse_owner_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                owner_id_type_0 = UUID(data)



                return owner_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        owner_id = _parse_owner_id(d.pop("ownerId", UNSET))


        is_pinned = d.pop("isPinned", UNSET)

        is_default = d.pop("isDefault", UNSET)

        segment_detail_dto = cls(
            id=id,
            name=name,
            color=color,
            description=description,
            filter_rules=filter_rules,
            result_count=result_count,
            last_evaluated_at=last_evaluated_at,
            created_at=created_at,
            visibility=visibility,
            owner_id=owner_id,
            is_pinned=is_pinned,
            is_default=is_default,
        )

        return segment_detail_dto

