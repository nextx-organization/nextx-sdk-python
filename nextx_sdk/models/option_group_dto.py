from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.option_choice import OptionChoice





T = TypeVar("T", bound="OptionGroupDto")



@_attrs_define
class OptionGroupDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    min_: int | Unset = UNSET
    """ Số lựa chọn tối thiểu """
    max_: int | Unset = UNSET
    """ Số lựa chọn tối đa """
    choices: list[OptionChoice] | None | Unset = UNSET
    """ Các lựa chọn """
    hidden_channels: list[str] | None | Unset = UNSET
    """ Các kênh bán không hiện nhóm này """





    def to_dict(self) -> dict[str, Any]:
        from ..models.option_choice import OptionChoice # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        min_ = self.min_

        max_ = self.max_

        choices: list[dict[str, Any]] | None | Unset
        if isinstance(self.choices, Unset):
            choices = UNSET
        elif isinstance(self.choices, list):
            choices = []
            for choices_type_0_item_data in self.choices:
                choices_type_0_item = choices_type_0_item_data.to_dict()
                choices.append(choices_type_0_item)


        else:
            choices = self.choices

        hidden_channels: list[str] | None | Unset
        if isinstance(self.hidden_channels, Unset):
            hidden_channels = UNSET
        elif isinstance(self.hidden_channels, list):
            hidden_channels = self.hidden_channels


        else:
            hidden_channels = self.hidden_channels


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if min_ is not UNSET:
            field_dict["min"] = min_
        if max_ is not UNSET:
            field_dict["max"] = max_
        if choices is not UNSET:
            field_dict["choices"] = choices
        if hidden_channels is not UNSET:
            field_dict["hiddenChannels"] = hidden_channels

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.option_choice import OptionChoice # noqa: PLC0415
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


        min_ = d.pop("min", UNSET)

        max_ = d.pop("max", UNSET)

        def _parse_choices(data: object) -> list[OptionChoice] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                choices_type_0 = []
                _choices_type_0 = data
                for choices_type_0_item_data in (_choices_type_0):
                    choices_type_0_item = OptionChoice.from_dict(choices_type_0_item_data)



                    choices_type_0.append(choices_type_0_item)

                return choices_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OptionChoice] | None | Unset, data)

        choices = _parse_choices(d.pop("choices", UNSET))


        def _parse_hidden_channels(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                hidden_channels_type_0 = cast(list[str], data)

                return hidden_channels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        hidden_channels = _parse_hidden_channels(d.pop("hiddenChannels", UNSET))


        option_group_dto = cls(
            id=id,
            name=name,
            min_=min_,
            max_=max_,
            choices=choices,
            hidden_channels=hidden_channels,
        )

        return option_group_dto

