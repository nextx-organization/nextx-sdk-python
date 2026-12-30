from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.care_milestone_settings_category_days_type_0 import CareMilestoneSettingsCategoryDaysType0
  from ..models.care_milestone_settings_product_days_type_0 import CareMilestoneSettingsProductDaysType0





T = TypeVar("T", bound="CareMilestoneSettings")



@_attrs_define
class CareMilestoneSettings:
    

    enabled: bool | Unset = UNSET
    default_days_per_unit: int | None | Unset = UNSET
    lead_days: int | Unset = UNSET
    """ Thu trước hạn bao nhiêu ngày """
    overdue_after_days: int | Unset = UNSET
    backfill_days: int | Unset = UNSET
    product_days: CareMilestoneSettingsProductDaysType0 | None | Unset = UNSET
    category_days: CareMilestoneSettingsCategoryDaysType0 | None | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.care_milestone_settings_category_days_type_0 import CareMilestoneSettingsCategoryDaysType0 # noqa: PLC0415
        from ..models.care_milestone_settings_product_days_type_0 import CareMilestoneSettingsProductDaysType0 # noqa: PLC0415
        enabled = self.enabled

        default_days_per_unit: int | None | Unset
        if isinstance(self.default_days_per_unit, Unset):
            default_days_per_unit = UNSET
        else:
            default_days_per_unit = self.default_days_per_unit

        lead_days = self.lead_days

        overdue_after_days = self.overdue_after_days

        backfill_days = self.backfill_days

        product_days: dict[str, Any] | None | Unset
        if isinstance(self.product_days, Unset):
            product_days = UNSET
        elif isinstance(self.product_days, CareMilestoneSettingsProductDaysType0):
            product_days = self.product_days.to_dict()
        else:
            product_days = self.product_days

        category_days: dict[str, Any] | None | Unset
        if isinstance(self.category_days, Unset):
            category_days = UNSET
        elif isinstance(self.category_days, CareMilestoneSettingsCategoryDaysType0):
            category_days = self.category_days.to_dict()
        else:
            category_days = self.category_days


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if enabled is not UNSET:
            field_dict["enabled"] = enabled
        if default_days_per_unit is not UNSET:
            field_dict["defaultDaysPerUnit"] = default_days_per_unit
        if lead_days is not UNSET:
            field_dict["leadDays"] = lead_days
        if overdue_after_days is not UNSET:
            field_dict["overdueAfterDays"] = overdue_after_days
        if backfill_days is not UNSET:
            field_dict["backfillDays"] = backfill_days
        if product_days is not UNSET:
            field_dict["productDays"] = product_days
        if category_days is not UNSET:
            field_dict["categoryDays"] = category_days

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.care_milestone_settings_category_days_type_0 import CareMilestoneSettingsCategoryDaysType0 # noqa: PLC0415
        from ..models.care_milestone_settings_product_days_type_0 import CareMilestoneSettingsProductDaysType0 # noqa: PLC0415
        d = dict(src_dict)
        enabled = d.pop("enabled", UNSET)

        def _parse_default_days_per_unit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default_days_per_unit = _parse_default_days_per_unit(d.pop("defaultDaysPerUnit", UNSET))


        lead_days = d.pop("leadDays", UNSET)

        overdue_after_days = d.pop("overdueAfterDays", UNSET)

        backfill_days = d.pop("backfillDays", UNSET)

        def _parse_product_days(data: object) -> CareMilestoneSettingsProductDaysType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                product_days_type_0 = CareMilestoneSettingsProductDaysType0.from_dict(data)



                return product_days_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CareMilestoneSettingsProductDaysType0 | None | Unset, data)

        product_days = _parse_product_days(d.pop("productDays", UNSET))


        def _parse_category_days(data: object) -> CareMilestoneSettingsCategoryDaysType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                category_days_type_0 = CareMilestoneSettingsCategoryDaysType0.from_dict(data)



                return category_days_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(CareMilestoneSettingsCategoryDaysType0 | None | Unset, data)

        category_days = _parse_category_days(d.pop("categoryDays", UNSET))


        care_milestone_settings = cls(
            enabled=enabled,
            default_days_per_unit=default_days_per_unit,
            lead_days=lead_days,
            overdue_after_days=overdue_after_days,
            backfill_days=backfill_days,
            product_days=product_days,
            category_days=category_days,
        )

        return care_milestone_settings

