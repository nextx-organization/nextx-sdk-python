from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast

if TYPE_CHECKING:
  from ..models.contract_kind_row_dto import ContractKindRowDto





T = TypeVar("T", bound="ContractKindBreakdownDto")



@_attrs_define
class ContractKindBreakdownDto:
    

    total_contracts: int
    """ Tổng số hợp đồng """
    rows: list[ContractKindRowDto] | None
    """ Các dòng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.contract_kind_row_dto import ContractKindRowDto # noqa: PLC0415
        total_contracts = self.total_contracts

        rows: list[dict[str, Any]] | None
        if isinstance(self.rows, list):
            rows = []
            for rows_type_0_item_data in self.rows:
                rows_type_0_item = rows_type_0_item_data.to_dict()
                rows.append(rows_type_0_item)


        else:
            rows = self.rows


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "totalContracts": total_contracts,
            "rows": rows,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contract_kind_row_dto import ContractKindRowDto # noqa: PLC0415
        d = dict(src_dict)
        total_contracts = d.pop("totalContracts")

        def _parse_rows(data: object) -> list[ContractKindRowDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rows_type_0 = []
                _rows_type_0 = data
                for rows_type_0_item_data in (_rows_type_0):
                    rows_type_0_item = ContractKindRowDto.from_dict(rows_type_0_item_data)



                    rows_type_0.append(rows_type_0_item)

                return rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ContractKindRowDto] | None, data)

        rows = _parse_rows(d.pop("rows"))


        contract_kind_breakdown_dto = cls(
            total_contracts=total_contracts,
            rows=rows,
        )

        return contract_kind_breakdown_dto

