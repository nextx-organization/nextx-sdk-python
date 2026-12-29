from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ExerciseSummaryDto")



@_attrs_define
class ExerciseSummaryDto:
    

    id: UUID
    """ Id bản ghi """
    name: None | str
    """ Tên """
    is_system: bool
    """ Có sẵn của hệ thống """
    has_video: bool
    is_library: bool
    is_ad_hoc: bool
    alias: None | str | Unset = UNSET
    """ Tên gợi nhớ """
    category_id: None | Unset | UUID = UNSET
    """ Id danh mục """
    category_name: None | str | Unset = UNSET
    """ Tên danh mục """
    equipment: None | str | Unset = UNSET
    """ Lọc theo dụng cụ """
    level: None | str | Unset = UNSET
    """ Cấp """
    thumbnail_url: None | str | Unset = UNSET
    """ Ảnh thu nhỏ """
    muscle_groups: list[str] | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name: None | str
        name = self.name

        is_system = self.is_system

        has_video = self.has_video

        is_library = self.is_library

        is_ad_hoc = self.is_ad_hoc

        alias: None | str | Unset
        if isinstance(self.alias, Unset):
            alias = UNSET
        else:
            alias = self.alias

        category_id: None | str | Unset
        if isinstance(self.category_id, Unset):
            category_id = UNSET
        elif isinstance(self.category_id, UUID):
            category_id = str(self.category_id)
        else:
            category_id = self.category_id

        category_name: None | str | Unset
        if isinstance(self.category_name, Unset):
            category_name = UNSET
        else:
            category_name = self.category_name

        equipment: None | str | Unset
        if isinstance(self.equipment, Unset):
            equipment = UNSET
        else:
            equipment = self.equipment

        level: None | str | Unset
        if isinstance(self.level, Unset):
            level = UNSET
        else:
            level = self.level

        thumbnail_url: None | str | Unset
        if isinstance(self.thumbnail_url, Unset):
            thumbnail_url = UNSET
        else:
            thumbnail_url = self.thumbnail_url

        muscle_groups: list[str] | None | Unset
        if isinstance(self.muscle_groups, Unset):
            muscle_groups = UNSET
        elif isinstance(self.muscle_groups, list):
            muscle_groups = self.muscle_groups


        else:
            muscle_groups = self.muscle_groups


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "name": name,
            "isSystem": is_system,
            "hasVideo": has_video,
            "isLibrary": is_library,
            "isAdHoc": is_ad_hoc,
        })
        if alias is not UNSET:
            field_dict["alias"] = alias
        if category_id is not UNSET:
            field_dict["categoryId"] = category_id
        if category_name is not UNSET:
            field_dict["categoryName"] = category_name
        if equipment is not UNSET:
            field_dict["equipment"] = equipment
        if level is not UNSET:
            field_dict["level"] = level
        if thumbnail_url is not UNSET:
            field_dict["thumbnailUrl"] = thumbnail_url
        if muscle_groups is not UNSET:
            field_dict["muscleGroups"] = muscle_groups

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        is_system = d.pop("isSystem")

        has_video = d.pop("hasVideo")

        is_library = d.pop("isLibrary")

        is_ad_hoc = d.pop("isAdHoc")

        def _parse_alias(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alias = _parse_alias(d.pop("alias", UNSET))


        def _parse_category_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                category_id_type_0 = UUID(data)



                return category_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        category_id = _parse_category_id(d.pop("categoryId", UNSET))


        def _parse_category_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category_name = _parse_category_name(d.pop("categoryName", UNSET))


        def _parse_equipment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        equipment = _parse_equipment(d.pop("equipment", UNSET))


        def _parse_level(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        level = _parse_level(d.pop("level", UNSET))


        def _parse_thumbnail_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        thumbnail_url = _parse_thumbnail_url(d.pop("thumbnailUrl", UNSET))


        def _parse_muscle_groups(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                muscle_groups_type_0 = cast(list[str], data)

                return muscle_groups_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        muscle_groups = _parse_muscle_groups(d.pop("muscleGroups", UNSET))


        exercise_summary_dto = cls(
            id=id,
            name=name,
            is_system=is_system,
            has_video=has_video,
            is_library=is_library,
            is_ad_hoc=is_ad_hoc,
            alias=alias,
            category_id=category_id,
            category_name=category_name,
            equipment=equipment,
            level=level,
            thumbnail_url=thumbnail_url,
            muscle_groups=muscle_groups,
        )

        return exercise_summary_dto

