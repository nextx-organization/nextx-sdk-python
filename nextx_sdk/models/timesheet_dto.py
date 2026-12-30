from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.timesheet_staff_row_dto import TimesheetStaffRowDto





T = TypeVar("T", bound="TimesheetDto")



@_attrs_define
class TimesheetDto:
    

    mode: None | str
    """ Cách tính công của phòng tập """
    from_: datetime.date
    """ Từ ngày """
    to: datetime.date
    """ Đến ngày """
    rows: list[TimesheetStaffRowDto] | None
    """ Bảng công từng nhân viên """





    def to_dict(self) -> dict[str, Any]:
        from ..models.timesheet_staff_row_dto import TimesheetStaffRowDto # noqa: PLC0415
        mode: None | str
        mode = self.mode

        from_ = self.from_.isoformat()

        to = self.to.isoformat()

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
            "mode": mode,
            "from": from_,
            "to": to,
            "rows": rows,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.timesheet_staff_row_dto import TimesheetStaffRowDto # noqa: PLC0415
        d = dict(src_dict)
        def _parse_mode(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        mode = _parse_mode(d.pop("mode"))


        from_ = datetime.date.fromisoformat(d.pop("from"))




        to = datetime.date.fromisoformat(d.pop("to"))




        def _parse_rows(data: object) -> list[TimesheetStaffRowDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                rows_type_0 = []
                _rows_type_0 = data
                for rows_type_0_item_data in (_rows_type_0):
                    rows_type_0_item = TimesheetStaffRowDto.from_dict(rows_type_0_item_data)



                    rows_type_0.append(rows_type_0_item)

                return rows_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[TimesheetStaffRowDto] | None, data)

        rows = _parse_rows(d.pop("rows"))


        timesheet_dto = cls(
            mode=mode,
            from_=from_,
            to=to,
            rows=rows,
        )

        return timesheet_dto

