from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.member_goal_dto import MemberGoalDto





T = TypeVar("T", bound="MemberGoalsDto")



@_attrs_define
class MemberGoalsDto:
    

    history: list[MemberGoalDto] | None
    """ Lịch sử """
    current: MemberGoalDto | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.member_goal_dto import MemberGoalDto # noqa: PLC0415
        history: list[dict[str, Any]] | None
        if isinstance(self.history, list):
            history = []
            for history_type_0_item_data in self.history:
                history_type_0_item = history_type_0_item_data.to_dict()
                history.append(history_type_0_item)


        else:
            history = self.history

        current: dict[str, Any] | Unset = UNSET
        if not isinstance(self.current, Unset):
            current = self.current.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "history": history,
        })
        if current is not UNSET:
            field_dict["current"] = current

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.member_goal_dto import MemberGoalDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_history(data: object) -> list[MemberGoalDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                history_type_0 = []
                _history_type_0 = data
                for history_type_0_item_data in (_history_type_0):
                    history_type_0_item = MemberGoalDto.from_dict(history_type_0_item_data)



                    history_type_0.append(history_type_0_item)

                return history_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MemberGoalDto] | None, data)

        history = _parse_history(d.pop("history"))


        _current = d.pop("current", UNSET)
        current: MemberGoalDto | Unset
        if isinstance(_current,  Unset):
            current = UNSET
        else:
            current = MemberGoalDto.from_dict(_current)




        member_goals_dto = cls(
            history=history,
            current=current,
        )

        return member_goals_dto

