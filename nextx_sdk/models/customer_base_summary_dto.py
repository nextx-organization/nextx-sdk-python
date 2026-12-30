from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="CustomerBaseSummaryDto")



@_attrs_define
class CustomerBaseSummaryDto:
    

    total: int | Unset = UNSET
    """ Tổng cộng """
    new: int | Unset = UNSET
    new_previous: int | None | Unset = UNSET
    active: int | Unset = UNSET
    """ Số đang hoạt động """
    cold: int | Unset = UNSET
    with_owner: int | Unset = UNSET
    with_owner_share: float | Unset = UNSET
    with_source: int | Unset = UNSET
    with_source_share: float | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        total = self.total

        new = self.new

        new_previous: int | None | Unset
        if isinstance(self.new_previous, Unset):
            new_previous = UNSET
        else:
            new_previous = self.new_previous

        active = self.active

        cold = self.cold

        with_owner = self.with_owner

        with_owner_share = self.with_owner_share

        with_source = self.with_source

        with_source_share = self.with_source_share


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if total is not UNSET:
            field_dict["total"] = total
        if new is not UNSET:
            field_dict["new"] = new
        if new_previous is not UNSET:
            field_dict["newPrevious"] = new_previous
        if active is not UNSET:
            field_dict["active"] = active
        if cold is not UNSET:
            field_dict["cold"] = cold
        if with_owner is not UNSET:
            field_dict["withOwner"] = with_owner
        if with_owner_share is not UNSET:
            field_dict["withOwnerShare"] = with_owner_share
        if with_source is not UNSET:
            field_dict["withSource"] = with_source
        if with_source_share is not UNSET:
            field_dict["withSourceShare"] = with_source_share

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        total = d.pop("total", UNSET)

        new = d.pop("new", UNSET)

        def _parse_new_previous(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        new_previous = _parse_new_previous(d.pop("newPrevious", UNSET))


        active = d.pop("active", UNSET)

        cold = d.pop("cold", UNSET)

        with_owner = d.pop("withOwner", UNSET)

        with_owner_share = d.pop("withOwnerShare", UNSET)

        with_source = d.pop("withSource", UNSET)

        with_source_share = d.pop("withSourceShare", UNSET)

        customer_base_summary_dto = cls(
            total=total,
            new=new,
            new_previous=new_previous,
            active=active,
            cold=cold,
            with_owner=with_owner,
            with_owner_share=with_owner_share,
            with_source=with_source,
            with_source_share=with_source_share,
        )

        return customer_base_summary_dto

