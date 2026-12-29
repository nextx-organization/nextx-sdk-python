from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="QuickReplyItemDto")



@_attrs_define
class QuickReplyItemDto:
    

    label: None | str
    """ Nhãn hiển thị """
    bot_answer: None | str | Unset = UNSET
    escalate: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        label: None | str
        label = self.label

        bot_answer: None | str | Unset
        if isinstance(self.bot_answer, Unset):
            bot_answer = UNSET
        else:
            bot_answer = self.bot_answer

        escalate = self.escalate


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "label": label,
        })
        if bot_answer is not UNSET:
            field_dict["botAnswer"] = bot_answer
        if escalate is not UNSET:
            field_dict["escalate"] = escalate

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_label(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        label = _parse_label(d.pop("label"))


        def _parse_bot_answer(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bot_answer = _parse_bot_answer(d.pop("botAnswer", UNSET))


        escalate = d.pop("escalate", UNSET)

        quick_reply_item_dto = cls(
            label=label,
            bot_answer=bot_answer,
            escalate=escalate,
        )

        return quick_reply_item_dto

