from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="TtsVoicesResult")



@_attrs_define
class TtsVoicesResult:
    

    voices: list[str] | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        voices: list[str] | None | Unset
        if isinstance(self.voices, Unset):
            voices = UNSET
        elif isinstance(self.voices, list):
            voices = self.voices


        else:
            voices = self.voices


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if voices is not UNSET:
            field_dict["voices"] = voices

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_voices(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                voices_type_0 = cast(list[str], data)

                return voices_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        voices = _parse_voices(d.pop("voices", UNSET))


        tts_voices_result = cls(
            voices=voices,
        )

        return tts_voices_result

