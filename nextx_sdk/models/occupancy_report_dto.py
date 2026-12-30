from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.occupancy_row_dto import OccupancyRowDto





T = TypeVar("T", bound="OccupancyReportDto")



@_attrs_define
class OccupancyReportDto:
    

    rows: list[OccupancyRowDto] | None | Unset = UNSET
    """ Các dòng """
    total: OccupancyRowDto | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.occupancy_row_dto import OccupancyRowDto # noqa: PLC0415
        rows: list[dict[str, Any]] | None | Unset
        if isinstance(self.rows, Unset):
            rows = UNSET
        elif isinstance(self.rows, list):
            rows = []
            for rows_type_0_item_data in self.rows:
                rows_type_0_item = rows_type_0_item_data.to_dict()
                rows.append(rows_type_0_item)


        else:
            rows = self.rows

        total: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total, Unset):
            total = self.total.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if rows is not UNSET:
            field_dict["rows"] = rows
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.occupancy_row_dto import OccupancyRowDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_rows(data: object) -> list[OccupancyRowDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rows_type_0 = []
                _rows_type_0 = data
                for rows_type_0_item_data in (_rows_type_0):
                    rows_type_0_item = OccupancyRowDto.from_dict(rows_type_0_item_data)



                    rows_type_0.append(rows_type_0_item)

                return rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[OccupancyRowDto] | None | Unset, data)

        rows = _parse_rows(d.pop("rows", UNSET))


        _total = d.pop("total", UNSET)
        total: OccupancyRowDto | Unset
        if isinstance(_total,  Unset):
            total = UNSET
        else:
            total = OccupancyRowDto.from_dict(_total)




        occupancy_report_dto = cls(
            rows=rows,
            total=total,
        )

        return occupancy_report_dto

