from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.monthly_leave_balance_dto_used_by_symbol_type_0 import MonthlyLeaveBalanceDtoUsedBySymbolType0





T = TypeVar("T", bound="MonthlyLeaveBalanceDto")



@_attrs_define
class MonthlyLeaveBalanceDto:
    

    employee_id: UUID | Unset = UNSET
    """ Id nhân viên """
    year: int | Unset = UNSET
    """ Năm """
    month: int | Unset = UNSET
    """ Tháng, 1 đến 12 """
    accrued_this_month: float | Unset = UNSET
    """ Phép cộng thêm trong tháng """
    used_ytd: float | Unset = UNSET
    """ Đã nghỉ từ đầu năm """
    remaining_this_month: float | Unset = UNSET
    """ Phép còn lại đến tháng này """
    annual_quota_this_year: float | Unset = UNSET
    """ Phép năm của năm nay """
    mp_quota_this_year: float | Unset = UNSET
    mp_used_ytd: float | Unset = UNSET
    mp_remaining_this_year: float | Unset = UNSET
    advance_allowed: bool | Unset = UNSET
    """ Được ứng phép trước """
    used_by_symbol: MonthlyLeaveBalanceDtoUsedBySymbolType0 | None | Unset = UNSET
    """ Đã nghỉ theo từng ký hiệu """





    def to_dict(self) -> dict[str, Any]:
        from ..models.monthly_leave_balance_dto_used_by_symbol_type_0 import MonthlyLeaveBalanceDtoUsedBySymbolType0 # noqa: PLC0415
        employee_id: str | Unset = UNSET
        if not isinstance(self.employee_id, Unset):
            employee_id = str(self.employee_id)

        year = self.year

        month = self.month

        accrued_this_month = self.accrued_this_month

        used_ytd = self.used_ytd

        remaining_this_month = self.remaining_this_month

        annual_quota_this_year = self.annual_quota_this_year

        mp_quota_this_year = self.mp_quota_this_year

        mp_used_ytd = self.mp_used_ytd

        mp_remaining_this_year = self.mp_remaining_this_year

        advance_allowed = self.advance_allowed

        used_by_symbol: dict[str, Any] | None | Unset
        if isinstance(self.used_by_symbol, Unset):
            used_by_symbol = UNSET
        elif isinstance(self.used_by_symbol, MonthlyLeaveBalanceDtoUsedBySymbolType0):
            used_by_symbol = self.used_by_symbol.to_dict()
        else:
            used_by_symbol = self.used_by_symbol


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if employee_id is not UNSET:
            field_dict["employeeId"] = employee_id
        if year is not UNSET:
            field_dict["year"] = year
        if month is not UNSET:
            field_dict["month"] = month
        if accrued_this_month is not UNSET:
            field_dict["accruedThisMonth"] = accrued_this_month
        if used_ytd is not UNSET:
            field_dict["usedYtd"] = used_ytd
        if remaining_this_month is not UNSET:
            field_dict["remainingThisMonth"] = remaining_this_month
        if annual_quota_this_year is not UNSET:
            field_dict["annualQuotaThisYear"] = annual_quota_this_year
        if mp_quota_this_year is not UNSET:
            field_dict["mpQuotaThisYear"] = mp_quota_this_year
        if mp_used_ytd is not UNSET:
            field_dict["mpUsedYtd"] = mp_used_ytd
        if mp_remaining_this_year is not UNSET:
            field_dict["mpRemainingThisYear"] = mp_remaining_this_year
        if advance_allowed is not UNSET:
            field_dict["advanceAllowed"] = advance_allowed
        if used_by_symbol is not UNSET:
            field_dict["usedBySymbol"] = used_by_symbol

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.monthly_leave_balance_dto_used_by_symbol_type_0 import MonthlyLeaveBalanceDtoUsedBySymbolType0 # noqa: PLC0415
        d = dict(src_dict)
        _employee_id = d.pop("employeeId", UNSET)
        employee_id: UUID | Unset
        if isinstance(_employee_id,  Unset):
            employee_id = UNSET
        else:
            employee_id = UUID(_employee_id)




        year = d.pop("year", UNSET)

        month = d.pop("month", UNSET)

        accrued_this_month = d.pop("accruedThisMonth", UNSET)

        used_ytd = d.pop("usedYtd", UNSET)

        remaining_this_month = d.pop("remainingThisMonth", UNSET)

        annual_quota_this_year = d.pop("annualQuotaThisYear", UNSET)

        mp_quota_this_year = d.pop("mpQuotaThisYear", UNSET)

        mp_used_ytd = d.pop("mpUsedYtd", UNSET)

        mp_remaining_this_year = d.pop("mpRemainingThisYear", UNSET)

        advance_allowed = d.pop("advanceAllowed", UNSET)

        def _parse_used_by_symbol(data: object) -> MonthlyLeaveBalanceDtoUsedBySymbolType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                used_by_symbol_type_0 = MonthlyLeaveBalanceDtoUsedBySymbolType0.from_dict(data)



                return used_by_symbol_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(MonthlyLeaveBalanceDtoUsedBySymbolType0 | None | Unset, data)

        used_by_symbol = _parse_used_by_symbol(d.pop("usedBySymbol", UNSET))


        monthly_leave_balance_dto = cls(
            employee_id=employee_id,
            year=year,
            month=month,
            accrued_this_month=accrued_this_month,
            used_ytd=used_ytd,
            remaining_this_month=remaining_this_month,
            annual_quota_this_year=annual_quota_this_year,
            mp_quota_this_year=mp_quota_this_year,
            mp_used_ytd=mp_used_ytd,
            mp_remaining_this_year=mp_remaining_this_year,
            advance_allowed=advance_allowed,
            used_by_symbol=used_by_symbol,
        )

        return monthly_leave_balance_dto

