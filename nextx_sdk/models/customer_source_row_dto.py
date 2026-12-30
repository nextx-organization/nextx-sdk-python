from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="CustomerSourceRowDto")



@_attrs_define
class CustomerSourceRowDto:
    

    source_name: None | str
    """ Tên nguồn """
    member_count: int
    """ Số thành viên """
    percent: float
    """ Tỷ lệ, % """
    contract_count: int
    """ Số hợp đồng """
    contract_value: float
    """ Giá trị hợp đồng, VND """
    value_percent: float
    """ Tỷ lệ trên tổng giá trị, % """
    source_id: None | Unset | UUID = UNSET
    """ Id nguồn """





    def to_dict(self) -> dict[str, Any]:
        source_name: None | str
        source_name = self.source_name

        member_count = self.member_count

        percent = self.percent

        contract_count = self.contract_count

        contract_value = self.contract_value

        value_percent = self.value_percent

        source_id: None | str | Unset
        if isinstance(self.source_id, Unset):
            source_id = UNSET
        elif isinstance(self.source_id, UUID):
            source_id = str(self.source_id)
        else:
            source_id = self.source_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "sourceName": source_name,
            "memberCount": member_count,
            "percent": percent,
            "contractCount": contract_count,
            "contractValue": contract_value,
            "valuePercent": value_percent,
        })
        if source_id is not UNSET:
            field_dict["sourceId"] = source_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_source_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source_name = _parse_source_name(d.pop("sourceName"))


        member_count = d.pop("memberCount")

        percent = d.pop("percent")

        contract_count = d.pop("contractCount")

        contract_value = d.pop("contractValue")

        value_percent = d.pop("valuePercent")

        def _parse_source_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                source_id_type_0 = UUID(data)



                return source_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        source_id = _parse_source_id(d.pop("sourceId", UNSET))


        customer_source_row_dto = cls(
            source_name=source_name,
            member_count=member_count,
            percent=percent,
            contract_count=contract_count,
            contract_value=contract_value,
            value_percent=value_percent,
            source_id=source_id,
        )

        return customer_source_row_dto

