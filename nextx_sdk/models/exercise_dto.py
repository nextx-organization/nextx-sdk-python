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






T = TypeVar("T", bound="ExerciseDto")



@_attrs_define
class ExerciseDto:
    

    id: UUID
    """ Id bản ghi """
    name: None | str
    """ Tên """
    is_system: bool
    """ Có sẵn của hệ thống """
    created_at: datetime.datetime
    """ Thời điểm tạo """
    is_ad_hoc: bool
    """ Bài tập thêm nhanh trong buổi tập """
    alias: None | str | Unset = UNSET
    """ Tên gợi nhớ """
    description: None | str | Unset = UNSET
    """ Mô tả """
    category_id: None | Unset | UUID = UNSET
    """ Id danh mục """
    category_name: None | str | Unset = UNSET
    """ Tên danh mục """
    muscle_groups: list[str] | None | Unset = UNSET
    """ Các nhóm cơ """
    equipment: None | str | Unset = UNSET
    """ Lọc theo dụng cụ """
    level: None | str | Unset = UNSET
    """ Cấp """
    thumbnail_key: None | str | Unset = UNSET
    """ Mã tệp ảnh đại diện """
    video_key: None | str | Unset = UNSET
    """ Mã tệp video """
    thumbnail_url: None | str | Unset = UNSET
    """ Ảnh thu nhỏ """
    image_urls: list[str] | None | Unset = UNSET
    """ Đường dẫn các ảnh """
    video_url: None | str | Unset = UNSET
    """ Đường dẫn video """
    video_embed_url: None | str | Unset = UNSET
    """ Đường dẫn nhúng video """
    met: float | None | Unset = UNSET
    """ Mức tiêu hao năng lượng (MET) đã khai """
    met_effective: float | None | Unset = UNSET
    """ Mức tiêu hao năng lượng (MET) đang áp dụng """





    def to_dict(self) -> dict[str, Any]:
        id = str(self.id)

        name: None | str
        name = self.name

        is_system = self.is_system

        created_at = self.created_at.isoformat()

        is_ad_hoc = self.is_ad_hoc

        alias: None | str | Unset
        if isinstance(self.alias, Unset):
            alias = UNSET
        else:
            alias = self.alias

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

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

        muscle_groups: list[str] | None | Unset
        if isinstance(self.muscle_groups, Unset):
            muscle_groups = UNSET
        elif isinstance(self.muscle_groups, list):
            muscle_groups = self.muscle_groups


        else:
            muscle_groups = self.muscle_groups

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

        thumbnail_key: None | str | Unset
        if isinstance(self.thumbnail_key, Unset):
            thumbnail_key = UNSET
        else:
            thumbnail_key = self.thumbnail_key

        video_key: None | str | Unset
        if isinstance(self.video_key, Unset):
            video_key = UNSET
        else:
            video_key = self.video_key

        thumbnail_url: None | str | Unset
        if isinstance(self.thumbnail_url, Unset):
            thumbnail_url = UNSET
        else:
            thumbnail_url = self.thumbnail_url

        image_urls: list[str] | None | Unset
        if isinstance(self.image_urls, Unset):
            image_urls = UNSET
        elif isinstance(self.image_urls, list):
            image_urls = self.image_urls


        else:
            image_urls = self.image_urls

        video_url: None | str | Unset
        if isinstance(self.video_url, Unset):
            video_url = UNSET
        else:
            video_url = self.video_url

        video_embed_url: None | str | Unset
        if isinstance(self.video_embed_url, Unset):
            video_embed_url = UNSET
        else:
            video_embed_url = self.video_embed_url

        met: float | None | Unset
        if isinstance(self.met, Unset):
            met = UNSET
        else:
            met = self.met

        met_effective: float | None | Unset
        if isinstance(self.met_effective, Unset):
            met_effective = UNSET
        else:
            met_effective = self.met_effective


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "name": name,
            "isSystem": is_system,
            "createdAt": created_at,
            "isAdHoc": is_ad_hoc,
        })
        if alias is not UNSET:
            field_dict["alias"] = alias
        if description is not UNSET:
            field_dict["description"] = description
        if category_id is not UNSET:
            field_dict["categoryId"] = category_id
        if category_name is not UNSET:
            field_dict["categoryName"] = category_name
        if muscle_groups is not UNSET:
            field_dict["muscleGroups"] = muscle_groups
        if equipment is not UNSET:
            field_dict["equipment"] = equipment
        if level is not UNSET:
            field_dict["level"] = level
        if thumbnail_key is not UNSET:
            field_dict["thumbnailKey"] = thumbnail_key
        if video_key is not UNSET:
            field_dict["videoKey"] = video_key
        if thumbnail_url is not UNSET:
            field_dict["thumbnailUrl"] = thumbnail_url
        if image_urls is not UNSET:
            field_dict["imageUrls"] = image_urls
        if video_url is not UNSET:
            field_dict["videoUrl"] = video_url
        if video_embed_url is not UNSET:
            field_dict["videoEmbedUrl"] = video_embed_url
        if met is not UNSET:
            field_dict["met"] = met
        if met_effective is not UNSET:
            field_dict["metEffective"] = met_effective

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

        created_at = datetime.datetime.fromisoformat(d.pop("createdAt"))




        is_ad_hoc = d.pop("isAdHoc")

        def _parse_alias(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        alias = _parse_alias(d.pop("alias", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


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


        def _parse_thumbnail_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        thumbnail_key = _parse_thumbnail_key(d.pop("thumbnailKey", UNSET))


        def _parse_video_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        video_key = _parse_video_key(d.pop("videoKey", UNSET))


        def _parse_thumbnail_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        thumbnail_url = _parse_thumbnail_url(d.pop("thumbnailUrl", UNSET))


        def _parse_image_urls(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                image_urls_type_0 = cast(list[str], data)

                return image_urls_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        image_urls = _parse_image_urls(d.pop("imageUrls", UNSET))


        def _parse_video_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        video_url = _parse_video_url(d.pop("videoUrl", UNSET))


        def _parse_video_embed_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        video_embed_url = _parse_video_embed_url(d.pop("videoEmbedUrl", UNSET))


        def _parse_met(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        met = _parse_met(d.pop("met", UNSET))


        def _parse_met_effective(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        met_effective = _parse_met_effective(d.pop("metEffective", UNSET))


        exercise_dto = cls(
            id=id,
            name=name,
            is_system=is_system,
            created_at=created_at,
            is_ad_hoc=is_ad_hoc,
            alias=alias,
            description=description,
            category_id=category_id,
            category_name=category_name,
            muscle_groups=muscle_groups,
            equipment=equipment,
            level=level,
            thumbnail_key=thumbnail_key,
            video_key=video_key,
            thumbnail_url=thumbnail_url,
            image_urls=image_urls,
            video_url=video_url,
            video_embed_url=video_embed_url,
            met=met,
            met_effective=met_effective,
        )

        return exercise_dto

