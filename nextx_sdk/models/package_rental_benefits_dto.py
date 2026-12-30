from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.rental_item_benefit_dto import RentalItemBenefitDto





T = TypeVar("T", bound="PackageRentalBenefitsDto")



@_attrs_define
class PackageRentalBenefitsDto:
    

    package_id: UUID
    """ Id gói """
    free_session_locker: bool
    """ Có miễn phí tủ đồ theo buổi không """
    free_items: list[RentalItemBenefitDto] | None
    """ Đồ được mượn miễn phí """





    def to_dict(self) -> dict[str, Any]:
        from ..models.rental_item_benefit_dto import RentalItemBenefitDto # noqa: PLC0415
        package_id = str(self.package_id)

        free_session_locker = self.free_session_locker

        free_items: list[dict[str, Any]] | None
        if isinstance(self.free_items, list):
            free_items = []
            for free_items_type_0_item_data in self.free_items:
                free_items_type_0_item = free_items_type_0_item_data.to_dict()
                free_items.append(free_items_type_0_item)


        else:
            free_items = self.free_items


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "packageId": package_id,
            "freeSessionLocker": free_session_locker,
            "freeItems": free_items,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.rental_item_benefit_dto import RentalItemBenefitDto # noqa: PLC0415
        d = dict(src_dict)
        package_id = UUID(d.pop("packageId"))




        free_session_locker = d.pop("freeSessionLocker")

        def _parse_free_items(data: object) -> list[RentalItemBenefitDto] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                free_items_type_0 = []
                _free_items_type_0 = data
                for free_items_type_0_item_data in (_free_items_type_0):
                    free_items_type_0_item = RentalItemBenefitDto.from_dict(free_items_type_0_item_data)



                    free_items_type_0.append(free_items_type_0_item)

                return free_items_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[RentalItemBenefitDto] | None, data)

        free_items = _parse_free_items(d.pop("freeItems"))


        package_rental_benefits_dto = cls(
            package_id=package_id,
            free_session_locker=free_session_locker,
            free_items=free_items,
        )

        return package_rental_benefits_dto

