from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.promotion_redemption_dto_source_type import check_promotion_redemption_dto_source_type
from ..models.promotion_redemption_dto_source_type import PromotionRedemptionDtoSourceType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="PromotionRedemptionDto")



@_attrs_define
class PromotionRedemptionDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    promotion_id: UUID | Unset = UNSET
    """ Id chương trình khuyến mãi """
    promotion_name: None | str | Unset = UNSET
    """ Tên khuyến mãi """
    promotion_code: None | str | Unset = UNSET
    """ Mã khuyến mãi """
    source_type: PromotionRedemptionDtoSourceType | Unset = UNSET
    """ Nơi áp dụng: `LineBookingOrder` đơn đặt sân, `PackageSubscription` gói, `ProShopOrder` đơn bán lẻ """
    source_id: UUID | Unset = UNSET
    """ Id nguồn """
    source_code: None | str | Unset = UNSET
    """ Mã đơn được áp dụng """
    profile_id: None | Unset | UUID = UNSET
    """ Id người chơi """
    profile_name: None | str | Unset = UNSET
    """ Tên người chơi """
    discount_amount: float | Unset = UNSET
    """ Tiền giảm giá, VND """
    bonus_hours: int | Unset = UNSET
    """ Số giờ được tặng """
    at: datetime.datetime | Unset = UNSET
    """ Thời điểm """
    revoked_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm thu hồi """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        promotion_id: str | Unset = UNSET
        if not isinstance(self.promotion_id, Unset):
            promotion_id = str(self.promotion_id)

        promotion_name: None | str | Unset
        if isinstance(self.promotion_name, Unset):
            promotion_name = UNSET
        else:
            promotion_name = self.promotion_name

        promotion_code: None | str | Unset
        if isinstance(self.promotion_code, Unset):
            promotion_code = UNSET
        else:
            promotion_code = self.promotion_code

        source_type: str | Unset = UNSET
        if not isinstance(self.source_type, Unset):
            source_type = self.source_type


        source_id: str | Unset = UNSET
        if not isinstance(self.source_id, Unset):
            source_id = str(self.source_id)

        source_code: None | str | Unset
        if isinstance(self.source_code, Unset):
            source_code = UNSET
        else:
            source_code = self.source_code

        profile_id: None | str | Unset
        if isinstance(self.profile_id, Unset):
            profile_id = UNSET
        elif isinstance(self.profile_id, UUID):
            profile_id = str(self.profile_id)
        else:
            profile_id = self.profile_id

        profile_name: None | str | Unset
        if isinstance(self.profile_name, Unset):
            profile_name = UNSET
        else:
            profile_name = self.profile_name

        discount_amount = self.discount_amount

        bonus_hours = self.bonus_hours

        at: str | Unset = UNSET
        if not isinstance(self.at, Unset):
            at = self.at.isoformat()

        revoked_at: None | str | Unset
        if isinstance(self.revoked_at, Unset):
            revoked_at = UNSET
        elif isinstance(self.revoked_at, datetime.datetime):
            revoked_at = self.revoked_at.isoformat()
        else:
            revoked_at = self.revoked_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if promotion_id is not UNSET:
            field_dict["promotionId"] = promotion_id
        if promotion_name is not UNSET:
            field_dict["promotionName"] = promotion_name
        if promotion_code is not UNSET:
            field_dict["promotionCode"] = promotion_code
        if source_type is not UNSET:
            field_dict["sourceType"] = source_type
        if source_id is not UNSET:
            field_dict["sourceId"] = source_id
        if source_code is not UNSET:
            field_dict["sourceCode"] = source_code
        if profile_id is not UNSET:
            field_dict["profileId"] = profile_id
        if profile_name is not UNSET:
            field_dict["profileName"] = profile_name
        if discount_amount is not UNSET:
            field_dict["discountAmount"] = discount_amount
        if bonus_hours is not UNSET:
            field_dict["bonusHours"] = bonus_hours
        if at is not UNSET:
            field_dict["at"] = at
        if revoked_at is not UNSET:
            field_dict["revokedAt"] = revoked_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        _promotion_id = d.pop("promotionId", UNSET)
        promotion_id: UUID | Unset
        if isinstance(_promotion_id,  Unset):
            promotion_id = UNSET
        else:
            promotion_id = UUID(_promotion_id)




        def _parse_promotion_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        promotion_name = _parse_promotion_name(d.pop("promotionName", UNSET))


        def _parse_promotion_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        promotion_code = _parse_promotion_code(d.pop("promotionCode", UNSET))


        _source_type = d.pop("sourceType", UNSET)
        source_type: PromotionRedemptionDtoSourceType | Unset
        if isinstance(_source_type,  Unset):
            source_type = UNSET
        else:
            source_type = check_promotion_redemption_dto_source_type(_source_type)




        _source_id = d.pop("sourceId", UNSET)
        source_id: UUID | Unset
        if isinstance(_source_id,  Unset):
            source_id = UNSET
        else:
            source_id = UUID(_source_id)




        def _parse_source_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_code = _parse_source_code(d.pop("sourceCode", UNSET))


        def _parse_profile_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                profile_id_type_0 = UUID(data)



                return profile_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        profile_id = _parse_profile_id(d.pop("profileId", UNSET))


        def _parse_profile_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        profile_name = _parse_profile_name(d.pop("profileName", UNSET))


        discount_amount = d.pop("discountAmount", UNSET)

        bonus_hours = d.pop("bonusHours", UNSET)

        _at = d.pop("at", UNSET)
        at: datetime.datetime | Unset
        if isinstance(_at,  Unset):
            at = UNSET
        else:
            at = datetime.datetime.fromisoformat(_at)




        def _parse_revoked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                revoked_at_type_0 = datetime.datetime.fromisoformat(data)



                return revoked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        revoked_at = _parse_revoked_at(d.pop("revokedAt", UNSET))


        promotion_redemption_dto = cls(
            id=id,
            promotion_id=promotion_id,
            promotion_name=promotion_name,
            promotion_code=promotion_code,
            source_type=source_type,
            source_id=source_id,
            source_code=source_code,
            profile_id=profile_id,
            profile_name=profile_name,
            discount_amount=discount_amount,
            bonus_hours=bonus_hours,
            at=at,
            revoked_at=revoked_at,
        )

        return promotion_redemption_dto

