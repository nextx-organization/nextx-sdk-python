from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.record_filter_conjunction import check_record_filter_conjunction
from ..models.record_filter_conjunction import RecordFilterConjunction
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.filter_condition import FilterCondition





T = TypeVar("T", bound="RecordFilter")



@_attrs_define
class RecordFilter:
    

    conjunction: RecordFilterConjunction
    """ Cách nối các điều kiện: `and` hoặc `or` """
    conditions: list[FilterCondition] | None
    """ Các điều kiện lọc """
    groups: list[RecordFilter] | None | Unset = UNSET
    """ Các nhóm điều kiện """
    has_criteria: bool | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.filter_condition import FilterCondition # noqa: PLC0415
        conjunction: str = self.conjunction

        conditions: list[dict[str, Any]] | None
        if isinstance(self.conditions, list):
            conditions = []
            for conditions_type_0_item_data in self.conditions:
                conditions_type_0_item = conditions_type_0_item_data.to_dict()
                conditions.append(conditions_type_0_item)


        else:
            conditions = self.conditions

        groups: list[dict[str, Any]] | None | Unset
        if isinstance(self.groups, Unset):
            groups = UNSET
        elif isinstance(self.groups, list):
            groups = []
            for groups_type_0_item_data in self.groups:
                groups_type_0_item = groups_type_0_item_data.to_dict()
                groups.append(groups_type_0_item)


        else:
            groups = self.groups

        has_criteria = self.has_criteria


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "conjunction": conjunction,
            "conditions": conditions,
        })
        if groups is not UNSET:
            field_dict["groups"] = groups
        if has_criteria is not UNSET:
            field_dict["hasCriteria"] = has_criteria

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.filter_condition import FilterCondition # noqa: PLC0415
        d = dict(src_dict)
        conjunction = check_record_filter_conjunction(d.pop("conjunction"))




        def _parse_conditions(data: object) -> list[FilterCondition] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                conditions_type_0 = []
                _conditions_type_0 = data
                for conditions_type_0_item_data in (_conditions_type_0):
                    conditions_type_0_item = FilterCondition.from_dict(conditions_type_0_item_data)



                    conditions_type_0.append(conditions_type_0_item)

                return conditions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[FilterCondition] | None, data)

        conditions = _parse_conditions(d.pop("conditions"))


        def _parse_groups(data: object) -> list[RecordFilter] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                groups_type_0 = []
                _groups_type_0 = data
                for groups_type_0_item_data in (_groups_type_0):
                    groups_type_0_item = RecordFilter.from_dict(groups_type_0_item_data)



                    groups_type_0.append(groups_type_0_item)

                return groups_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RecordFilter] | None | Unset, data)

        groups = _parse_groups(d.pop("groups", UNSET))


        has_criteria = d.pop("hasCriteria", UNSET)

        record_filter = cls(
            conjunction=conjunction,
            conditions=conditions,
            groups=groups,
            has_criteria=has_criteria,
        )

        return record_filter

