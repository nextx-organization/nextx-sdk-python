from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.integration_branch_ref_dto import IntegrationBranchRefDto





T = TypeVar("T", bound="IntegrationPackageDto")



@_attrs_define
class IntegrationPackageDto:
    

    id: UUID
    """ Id bản ghi """
    name: None | str
    """ Tên """
    package_type: None | str
    """ Loại gói: `STANDARD` tập thường, `PT` huấn luyện viên, `CLASS` lớp """
    package_mode: None | str
    """ Hình thức gói, ví dụ `FLEXIBLE` linh hoạt """
    package_unit: None | str
    """ Đơn vị tính của gói """
    price: float
    """ Giá, VND """
    vat_enabled: bool
    """ Có tính thuế GTGT """
    vat_included: bool
    """ Giá đã gồm thuế GTGT """
    can_freeze: bool
    """ Được bảo lưu """
    can_transfer: bool
    """ Được chuyển nhượng """
    is_active: bool
    """ Đang dùng """
    branches: list[IntegrationBranchRefDto] | None
    """ Các chi nhánh """
    updated_at: datetime.datetime
    """ Thời điểm cập nhật gần nhất """
    duration_months: int | None | Unset = UNSET
    """ Thời hạn, tháng """
    duration_days: int | None | Unset = UNSET
    """ Thời hạn, ngày """
    session_count: int | None | Unset = UNSET
    """ Số buổi """
    bonus_months: int | None | Unset = UNSET
    """ Số tháng tặng """
    bonus_days: int | None | Unset = UNSET
    """ Số ngày tặng """
    bonus_sessions: int | None | Unset = UNSET
    """ Số buổi tặng """
    vat_percent: float | None | Unset = UNSET
    """ Thuế suất GTGT, % """
    max_freeze_times: int | None | Unset = UNSET
    """ Số lần bảo lưu tối đa """
    max_freeze_days: int | None | Unset = UNSET
    """ Số ngày bảo lưu tối đa """
    description: None | str | Unset = UNSET
    """ Mô tả """
    benefits: None | str | Unset = UNSET
    """ Quyền lợi """





    def to_dict(self) -> dict[str, Any]:
        from ..models.integration_branch_ref_dto import IntegrationBranchRefDto # noqa: PLC0415
        id = str(self.id)

        name: None | str
        name = self.name

        package_type: None | str
        package_type = self.package_type

        package_mode: None | str
        package_mode = self.package_mode

        package_unit: None | str
        package_unit = self.package_unit

        price = self.price

        vat_enabled = self.vat_enabled

        vat_included = self.vat_included

        can_freeze = self.can_freeze

        can_transfer = self.can_transfer

        is_active = self.is_active

        branches: list[dict[str, Any]] | None
        if isinstance(self.branches, list):
            branches = []
            for branches_type_0_item_data in self.branches:
                branches_type_0_item = branches_type_0_item_data.to_dict()
                branches.append(branches_type_0_item)


        else:
            branches = self.branches

        updated_at = self.updated_at.isoformat()

        duration_months: int | None | Unset
        if isinstance(self.duration_months, Unset):
            duration_months = UNSET
        else:
            duration_months = self.duration_months

        duration_days: int | None | Unset
        if isinstance(self.duration_days, Unset):
            duration_days = UNSET
        else:
            duration_days = self.duration_days

        session_count: int | None | Unset
        if isinstance(self.session_count, Unset):
            session_count = UNSET
        else:
            session_count = self.session_count

        bonus_months: int | None | Unset
        if isinstance(self.bonus_months, Unset):
            bonus_months = UNSET
        else:
            bonus_months = self.bonus_months

        bonus_days: int | None | Unset
        if isinstance(self.bonus_days, Unset):
            bonus_days = UNSET
        else:
            bonus_days = self.bonus_days

        bonus_sessions: int | None | Unset
        if isinstance(self.bonus_sessions, Unset):
            bonus_sessions = UNSET
        else:
            bonus_sessions = self.bonus_sessions

        vat_percent: float | None | Unset
        if isinstance(self.vat_percent, Unset):
            vat_percent = UNSET
        else:
            vat_percent = self.vat_percent

        max_freeze_times: int | None | Unset
        if isinstance(self.max_freeze_times, Unset):
            max_freeze_times = UNSET
        else:
            max_freeze_times = self.max_freeze_times

        max_freeze_days: int | None | Unset
        if isinstance(self.max_freeze_days, Unset):
            max_freeze_days = UNSET
        else:
            max_freeze_days = self.max_freeze_days

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        benefits: None | str | Unset
        if isinstance(self.benefits, Unset):
            benefits = UNSET
        else:
            benefits = self.benefits


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "id": id,
            "name": name,
            "packageType": package_type,
            "packageMode": package_mode,
            "packageUnit": package_unit,
            "price": price,
            "vatEnabled": vat_enabled,
            "vatIncluded": vat_included,
            "canFreeze": can_freeze,
            "canTransfer": can_transfer,
            "isActive": is_active,
            "branches": branches,
            "updatedAt": updated_at,
        })
        if duration_months is not UNSET:
            field_dict["durationMonths"] = duration_months
        if duration_days is not UNSET:
            field_dict["durationDays"] = duration_days
        if session_count is not UNSET:
            field_dict["sessionCount"] = session_count
        if bonus_months is not UNSET:
            field_dict["bonusMonths"] = bonus_months
        if bonus_days is not UNSET:
            field_dict["bonusDays"] = bonus_days
        if bonus_sessions is not UNSET:
            field_dict["bonusSessions"] = bonus_sessions
        if vat_percent is not UNSET:
            field_dict["vatPercent"] = vat_percent
        if max_freeze_times is not UNSET:
            field_dict["maxFreezeTimes"] = max_freeze_times
        if max_freeze_days is not UNSET:
            field_dict["maxFreezeDays"] = max_freeze_days
        if description is not UNSET:
            field_dict["description"] = description
        if benefits is not UNSET:
            field_dict["benefits"] = benefits

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.integration_branch_ref_dto import IntegrationBranchRefDto # noqa: PLC0415
        d = dict(src_dict)
        id = UUID(d.pop("id"))




        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        def _parse_package_type(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        package_type = _parse_package_type(d.pop("packageType"))


        def _parse_package_mode(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        package_mode = _parse_package_mode(d.pop("packageMode"))


        def _parse_package_unit(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        package_unit = _parse_package_unit(d.pop("packageUnit"))


        price = d.pop("price")

        vat_enabled = d.pop("vatEnabled")

        vat_included = d.pop("vatIncluded")

        can_freeze = d.pop("canFreeze")

        can_transfer = d.pop("canTransfer")

        is_active = d.pop("isActive")

        def _parse_branches(data: object) -> list[IntegrationBranchRefDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                branches_type_0 = []
                _branches_type_0 = data
                for branches_type_0_item_data in (_branches_type_0):
                    branches_type_0_item = IntegrationBranchRefDto.from_dict(branches_type_0_item_data)



                    branches_type_0.append(branches_type_0_item)

                return branches_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[IntegrationBranchRefDto] | None, data)

        branches = _parse_branches(d.pop("branches"))


        updated_at = datetime.datetime.fromisoformat(d.pop("updatedAt"))




        def _parse_duration_months(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        duration_months = _parse_duration_months(d.pop("durationMonths", UNSET))


        def _parse_duration_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        duration_days = _parse_duration_days(d.pop("durationDays", UNSET))


        def _parse_session_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        session_count = _parse_session_count(d.pop("sessionCount", UNSET))


        def _parse_bonus_months(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        bonus_months = _parse_bonus_months(d.pop("bonusMonths", UNSET))


        def _parse_bonus_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        bonus_days = _parse_bonus_days(d.pop("bonusDays", UNSET))


        def _parse_bonus_sessions(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        bonus_sessions = _parse_bonus_sessions(d.pop("bonusSessions", UNSET))


        def _parse_vat_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        vat_percent = _parse_vat_percent(d.pop("vatPercent", UNSET))


        def _parse_max_freeze_times(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_freeze_times = _parse_max_freeze_times(d.pop("maxFreezeTimes", UNSET))


        def _parse_max_freeze_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_freeze_days = _parse_max_freeze_days(d.pop("maxFreezeDays", UNSET))


        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_benefits(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        benefits = _parse_benefits(d.pop("benefits", UNSET))


        integration_package_dto = cls(
            id=id,
            name=name,
            package_type=package_type,
            package_mode=package_mode,
            package_unit=package_unit,
            price=price,
            vat_enabled=vat_enabled,
            vat_included=vat_included,
            can_freeze=can_freeze,
            can_transfer=can_transfer,
            is_active=is_active,
            branches=branches,
            updated_at=updated_at,
            duration_months=duration_months,
            duration_days=duration_days,
            session_count=session_count,
            bonus_months=bonus_months,
            bonus_days=bonus_days,
            bonus_sessions=bonus_sessions,
            vat_percent=vat_percent,
            max_freeze_times=max_freeze_times,
            max_freeze_days=max_freeze_days,
            description=description,
            benefits=benefits,
        )

        return integration_package_dto

