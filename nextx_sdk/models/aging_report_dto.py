from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
import datetime

if TYPE_CHECKING:
  from ..models.paged_result_of_aging_bucket_row import PagedResultOfAgingBucketRow





T = TypeVar("T", bound="AgingReportDto")



@_attrs_define
class AgingReportDto:
    

    as_of: datetime.datetime | Unset = UNSET
    """ Số liệu tính đến thời điểm """
    party_type: None | str | Unset = UNSET
    """ Bên công nợ: `customer` là khách hàng, `supplier` là nhà cung cấp """
    rows: PagedResultOfAgingBucketRow | Unset = UNSET
    grand_total: float | Unset = UNSET
    """ Tổng công nợ, VND """
    grand_current: float | Unset = UNSET
    """ Tổng nợ chưa đến hạn, VND """
    grand_days_1_to_30: float | Unset = UNSET
    """ Tổng nợ quá hạn 1 đến 30 ngày, VND """
    grand_days_31_to_60: float | Unset = UNSET
    """ Tổng nợ quá hạn 31 đến 60 ngày, VND """
    grand_days_61_to_90: float | Unset = UNSET
    """ Tổng nợ quá hạn 61 đến 90 ngày, VND """
    grand_days_90_plus: float | Unset = UNSET
    """ Tổng nợ quá hạn trên 90 ngày, VND """





    def to_dict(self) -> dict[str, Any]:
        from ..models.paged_result_of_aging_bucket_row import PagedResultOfAgingBucketRow # noqa: PLC0415
        as_of: str | Unset = UNSET
        if not isinstance(self.as_of, Unset):
            as_of = self.as_of.isoformat()

        party_type: None | str | Unset
        if isinstance(self.party_type, Unset):
            party_type = UNSET
        else:
            party_type = self.party_type

        rows: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rows, Unset):
            rows = self.rows.to_dict()

        grand_total = self.grand_total

        grand_current = self.grand_current

        grand_days_1_to_30 = self.grand_days_1_to_30

        grand_days_31_to_60 = self.grand_days_31_to_60

        grand_days_61_to_90 = self.grand_days_61_to_90

        grand_days_90_plus = self.grand_days_90_plus


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if as_of is not UNSET:
            field_dict["asOf"] = as_of
        if party_type is not UNSET:
            field_dict["partyType"] = party_type
        if rows is not UNSET:
            field_dict["rows"] = rows
        if grand_total is not UNSET:
            field_dict["grandTotal"] = grand_total
        if grand_current is not UNSET:
            field_dict["grandCurrent"] = grand_current
        if grand_days_1_to_30 is not UNSET:
            field_dict["grandDays1To30"] = grand_days_1_to_30
        if grand_days_31_to_60 is not UNSET:
            field_dict["grandDays31To60"] = grand_days_31_to_60
        if grand_days_61_to_90 is not UNSET:
            field_dict["grandDays61To90"] = grand_days_61_to_90
        if grand_days_90_plus is not UNSET:
            field_dict["grandDays90Plus"] = grand_days_90_plus

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.paged_result_of_aging_bucket_row import PagedResultOfAgingBucketRow # noqa: PLC0415
        d = dict(src_dict)
        _as_of = d.pop("asOf", UNSET)
        as_of: datetime.datetime | Unset
        if isinstance(_as_of,  Unset):
            as_of = UNSET
        else:
            as_of = datetime.datetime.fromisoformat(_as_of)




        def _parse_party_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        party_type = _parse_party_type(d.pop("partyType", UNSET))


        _rows = d.pop("rows", UNSET)
        rows: PagedResultOfAgingBucketRow | Unset
        if isinstance(_rows,  Unset):
            rows = UNSET
        else:
            rows = PagedResultOfAgingBucketRow.from_dict(_rows)




        grand_total = d.pop("grandTotal", UNSET)

        grand_current = d.pop("grandCurrent", UNSET)

        grand_days_1_to_30 = d.pop("grandDays1To30", UNSET)

        grand_days_31_to_60 = d.pop("grandDays31To60", UNSET)

        grand_days_61_to_90 = d.pop("grandDays61To90", UNSET)

        grand_days_90_plus = d.pop("grandDays90Plus", UNSET)

        aging_report_dto = cls(
            as_of=as_of,
            party_type=party_type,
            rows=rows,
            grand_total=grand_total,
            grand_current=grand_current,
            grand_days_1_to_30=grand_days_1_to_30,
            grand_days_31_to_60=grand_days_31_to_60,
            grand_days_61_to_90=grand_days_61_to_90,
            grand_days_90_plus=grand_days_90_plus,
        )

        return aging_report_dto

