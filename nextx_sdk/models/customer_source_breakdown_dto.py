from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.customer_source_row_dto import CustomerSourceRowDto





T = TypeVar("T", bound="CustomerSourceBreakdownDto")



@_attrs_define
class CustomerSourceBreakdownDto:
    

    total_members: int
    """ Tổng số hội viên """
    rows: list[CustomerSourceRowDto] | None
    """ Các dòng """
    total_contracts: int
    """ Tổng số hợp đồng """
    total_contract_value: float
    """ Tổng giá trị hợp đồng, VND """





    def to_dict(self) -> dict[str, Any]:
        from ..models.customer_source_row_dto import CustomerSourceRowDto # noqa: PLC0415
        total_members = self.total_members

        rows: list[dict[str, Any]] | None
        if isinstance(self.rows, list):
            rows = []
            for rows_type_0_item_data in self.rows:
                rows_type_0_item = rows_type_0_item_data.to_dict()
                rows.append(rows_type_0_item)


        else:
            rows = self.rows

        total_contracts = self.total_contracts

        total_contract_value = self.total_contract_value


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "totalMembers": total_members,
            "rows": rows,
            "totalContracts": total_contracts,
            "totalContractValue": total_contract_value,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.customer_source_row_dto import CustomerSourceRowDto # noqa: PLC0415
        d = dict(src_dict)
        total_members = d.pop("totalMembers")

        def _parse_rows(data: object) -> list[CustomerSourceRowDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rows_type_0 = []
                _rows_type_0 = data
                for rows_type_0_item_data in (_rows_type_0):
                    rows_type_0_item = CustomerSourceRowDto.from_dict(rows_type_0_item_data)



                    rows_type_0.append(rows_type_0_item)

                return rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[CustomerSourceRowDto] | None, data)

        rows = _parse_rows(d.pop("rows"))


        total_contracts = d.pop("totalContracts")

        total_contract_value = d.pop("totalContractValue")

        customer_source_breakdown_dto = cls(
            total_members=total_members,
            rows=rows,
            total_contracts=total_contracts,
            total_contract_value=total_contract_value,
        )

        return customer_source_breakdown_dto

