from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.team_queue_row_dto import TeamQueueRowDto





T = TypeVar("T", bound="TeamQueueSummaryDto")



@_attrs_define
class TeamQueueSummaryDto:
    

    teams: list[TeamQueueRowDto] | None | Unset = UNSET
    """ Các đội """





    def to_dict(self) -> dict[str, Any]:
        from ..models.team_queue_row_dto import TeamQueueRowDto # noqa: PLC0415
        teams: list[dict[str, Any]] | None | Unset
        if isinstance(self.teams, Unset):
            teams = UNSET
        elif isinstance(self.teams, list):
            teams = []
            for teams_type_0_item_data in self.teams:
                teams_type_0_item = teams_type_0_item_data.to_dict()
                teams.append(teams_type_0_item)


        else:
            teams = self.teams


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if teams is not UNSET:
            field_dict["teams"] = teams

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.team_queue_row_dto import TeamQueueRowDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_teams(data: object) -> list[TeamQueueRowDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                teams_type_0 = []
                _teams_type_0 = data
                for teams_type_0_item_data in (_teams_type_0):
                    teams_type_0_item = TeamQueueRowDto.from_dict(teams_type_0_item_data)



                    teams_type_0.append(teams_type_0_item)

                return teams_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TeamQueueRowDto] | None | Unset, data)

        teams = _parse_teams(d.pop("teams", UNSET))


        team_queue_summary_dto = cls(
            teams=teams,
        )

        return team_queue_summary_dto

