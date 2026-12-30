from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.attribute_option_dto_label_type_0 import AttributeOptionDtoLabelType0





T = TypeVar("T", bound="AttributeOptionDto")



@_attrs_define
class AttributeOptionDto:
    

    value: None | str
    """ Giá trị """
    label: AttributeOptionDtoLabelType0 | None
    """ Nhãn hiển thị """





    def to_dict(self) -> dict[str, Any]:
        from ..models.attribute_option_dto_label_type_0 import AttributeOptionDtoLabelType0 # noqa: PLC0415
        value: None | str
        value = self.value

        label: dict[str, Any] | None
        if isinstance(self.label, AttributeOptionDtoLabelType0):
            label = self.label.to_dict()
        else:
            label = self.label


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "value": value,
            "label": label,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.attribute_option_dto_label_type_0 import AttributeOptionDtoLabelType0 # noqa: PLC0415
        d = dict(src_dict)
        def _parse_value(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        value = _parse_value(d.pop("value"))


        def _parse_label(data: object) -> AttributeOptionDtoLabelType0 | None:
            if data is None:
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                label_type_0 = AttributeOptionDtoLabelType0.from_dict(data)



                return label_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AttributeOptionDtoLabelType0 | None, data)

        label = _parse_label(d.pop("label"))


        attribute_option_dto = cls(
            value=value,
            label=label,
        )

        return attribute_option_dto

