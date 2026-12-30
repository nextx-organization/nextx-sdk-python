from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.held_stock_dto import HeldStockDto
  from ..models.usage_decision_dto import UsageDecisionDto





T = TypeVar("T", bound="HeldStockDetailDto")



@_attrs_define
class HeldStockDetailDto:
    

    hold: HeldStockDto | Unset = UNSET
    decisions: list[UsageDecisionDto] | None | Unset = UNSET
    """ Các quyết định xử lý hàng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.held_stock_dto import HeldStockDto # noqa: PLC0415
        from ..models.usage_decision_dto import UsageDecisionDto # noqa: PLC0415
        hold: dict[str, Any] | Unset = UNSET
        if not isinstance(self.hold, Unset):
            hold = self.hold.to_dict()

        decisions: list[dict[str, Any]] | None | Unset
        if isinstance(self.decisions, Unset):
            decisions = UNSET
        elif isinstance(self.decisions, list):
            decisions = []
            for decisions_type_0_item_data in self.decisions:
                decisions_type_0_item = decisions_type_0_item_data.to_dict()
                decisions.append(decisions_type_0_item)


        else:
            decisions = self.decisions


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if hold is not UNSET:
            field_dict["hold"] = hold
        if decisions is not UNSET:
            field_dict["decisions"] = decisions

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.held_stock_dto import HeldStockDto # noqa: PLC0415
        from ..models.usage_decision_dto import UsageDecisionDto # noqa: PLC0415
        d = dict(src_dict)
        _hold = d.pop("hold", UNSET)
        hold: HeldStockDto | Unset
        if isinstance(_hold,  Unset):
            hold = UNSET
        else:
            hold = HeldStockDto.from_dict(_hold)




        def _parse_decisions(data: object) -> list[UsageDecisionDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                decisions_type_0 = []
                _decisions_type_0 = data
                for decisions_type_0_item_data in (_decisions_type_0):
                    decisions_type_0_item = UsageDecisionDto.from_dict(decisions_type_0_item_data)



                    decisions_type_0.append(decisions_type_0_item)

                return decisions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UsageDecisionDto] | None | Unset, data)

        decisions = _parse_decisions(d.pop("decisions", UNSET))


        held_stock_detail_dto = cls(
            hold=hold,
            decisions=decisions,
        )

        return held_stock_detail_dto

