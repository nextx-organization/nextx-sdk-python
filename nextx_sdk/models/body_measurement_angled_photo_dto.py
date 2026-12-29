from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="BodyMeasurementAngledPhotoDto")



@_attrs_define
class BodyMeasurementAngledPhotoDto:
    

    angle: None | str
    """ Góc chụp ảnh cơ thể """
    key: None | str
    """ Mã """
    url: None | str
    """ Đường dẫn """





    def to_dict(self) -> dict[str, Any]:
        angle: None | str
        angle = self.angle

        key: None | str
        key = self.key

        url: None | str
        url = self.url


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "angle": angle,
            "key": key,
            "url": url,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_angle(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        angle = _parse_angle(d.pop("angle"))


        def _parse_key(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        key = _parse_key(d.pop("key"))


        def _parse_url(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        url = _parse_url(d.pop("url"))


        body_measurement_angled_photo_dto = cls(
            angle=angle,
            key=key,
            url=url,
        )

        return body_measurement_angled_photo_dto

