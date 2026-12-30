from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="DiningPrinting")



@_attrs_define
class DiningPrinting:
    

    kitchen: bool | Unset = UNSET
    void: bool | Unset = UNSET
    label_station_id: None | Unset | UUID = UNSET
    label_size: None | str | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        kitchen = self.kitchen

        void = self.void

        label_station_id: None | str | Unset
        if isinstance(self.label_station_id, Unset):
            label_station_id = UNSET
        elif isinstance(self.label_station_id, UUID):
            label_station_id = str(self.label_station_id)
        else:
            label_station_id = self.label_station_id

        label_size: None | str | Unset
        if isinstance(self.label_size, Unset):
            label_size = UNSET
        else:
            label_size = self.label_size


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if kitchen is not UNSET:
            field_dict["kitchen"] = kitchen
        if void is not UNSET:
            field_dict["void"] = void
        if label_station_id is not UNSET:
            field_dict["labelStationId"] = label_station_id
        if label_size is not UNSET:
            field_dict["labelSize"] = label_size

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kitchen = d.pop("kitchen", UNSET)

        void = d.pop("void", UNSET)

        def _parse_label_station_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                label_station_id_type_0 = UUID(data)



                return label_station_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        label_station_id = _parse_label_station_id(d.pop("labelStationId", UNSET))


        def _parse_label_size(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label_size = _parse_label_size(d.pop("labelSize", UNSET))


        dining_printing = cls(
            kitchen=kitchen,
            void=void,
            label_station_id=label_station_id,
            label_size=label_size,
        )

        return dining_printing

