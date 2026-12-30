from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.promotion_dto_channels import check_promotion_dto_channels
from ..models.promotion_dto_channels import PromotionDtoChannels
from ..models.promotion_dto_status import check_promotion_dto_status
from ..models.promotion_dto_status import PromotionDtoStatus
from ..models.promotion_dto_type import check_promotion_dto_type
from ..models.promotion_dto_type import PromotionDtoType
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.promotion_benefit_dto import PromotionBenefitDto
  from ..models.promotion_conditions_dto import PromotionConditionsDto
  from ..models.promotion_limits_dto import PromotionLimitsDto





T = TypeVar("T", bound="PromotionDto")



@_attrs_define
class PromotionDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    code: None | str | Unset = UNSET
    """ Mã """
    type_: PromotionDtoType | Unset = UNSET
    """ Loại: `OffPeak` giờ thấp điểm, `Coupon` mã giảm giá, `BulkHours` mua nhiều giờ """
    status: PromotionDtoStatus | Unset = UNSET
    """ Trạng thái """
    channels: PromotionDtoChannels | Unset = UNSET
    """ Nơi áp dụng: `Booking` đặt sân, `Package` gói, `Retail` bán lẻ, `None` không nơi nào """
    benefit: PromotionBenefitDto | Unset = UNSET
    conditions: PromotionConditionsDto | Unset = UNSET
    limits: PromotionLimitsDto | Unset = UNSET
    valid_from: datetime.date | Unset = UNSET
    """ Hiệu lực từ """
    used_count: int | Unset = UNSET
    """ Số lượt đã dùng """
    remaining_usage: int | None | Unset = UNSET
    """ Số lượt còn lại, `null` là không giới hạn """
    is_live: bool | Unset = UNSET
    """ `true` khi đang áp dụng được hôm nay """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """





    def to_dict(self) -> dict[str, Any]:
        from ..models.promotion_benefit_dto import PromotionBenefitDto # noqa: PLC0415
        from ..models.promotion_conditions_dto import PromotionConditionsDto # noqa: PLC0415
        from ..models.promotion_limits_dto import PromotionLimitsDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_


        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        channels: str | Unset = UNSET
        if not isinstance(self.channels, Unset):
            channels = self.channels


        benefit: dict[str, Any] | Unset = UNSET
        if not isinstance(self.benefit, Unset):
            benefit = self.benefit.to_dict()

        conditions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.conditions, Unset):
            conditions = self.conditions.to_dict()

        limits: dict[str, Any] | Unset = UNSET
        if not isinstance(self.limits, Unset):
            limits = self.limits.to_dict()

        valid_from: str | Unset = UNSET
        if not isinstance(self.valid_from, Unset):
            valid_from = self.valid_from.isoformat()

        used_count = self.used_count

        remaining_usage: int | None | Unset
        if isinstance(self.remaining_usage, Unset):
            remaining_usage = UNSET
        else:
            remaining_usage = self.remaining_usage

        is_live = self.is_live

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if code is not UNSET:
            field_dict["code"] = code
        if type_ is not UNSET:
            field_dict["type"] = type_
        if status is not UNSET:
            field_dict["status"] = status
        if channels is not UNSET:
            field_dict["channels"] = channels
        if benefit is not UNSET:
            field_dict["benefit"] = benefit
        if conditions is not UNSET:
            field_dict["conditions"] = conditions
        if limits is not UNSET:
            field_dict["limits"] = limits
        if valid_from is not UNSET:
            field_dict["validFrom"] = valid_from
        if used_count is not UNSET:
            field_dict["usedCount"] = used_count
        if remaining_usage is not UNSET:
            field_dict["remainingUsage"] = remaining_usage
        if is_live is not UNSET:
            field_dict["isLive"] = is_live
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.promotion_benefit_dto import PromotionBenefitDto # noqa: PLC0415
        from ..models.promotion_conditions_dto import PromotionConditionsDto # noqa: PLC0415
        from ..models.promotion_limits_dto import PromotionLimitsDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        _type_ = d.pop("type", UNSET)
        type_: PromotionDtoType | Unset
        if isinstance(_type_,  Unset):
            type_ = UNSET
        else:
            type_ = check_promotion_dto_type(_type_)




        _status = d.pop("status", UNSET)
        status: PromotionDtoStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_promotion_dto_status(_status)




        _channels = d.pop("channels", UNSET)
        channels: PromotionDtoChannels | Unset
        if isinstance(_channels,  Unset):
            channels = UNSET
        else:
            channels = check_promotion_dto_channels(_channels)




        _benefit = d.pop("benefit", UNSET)
        benefit: PromotionBenefitDto | Unset
        if isinstance(_benefit,  Unset):
            benefit = UNSET
        else:
            benefit = PromotionBenefitDto.from_dict(_benefit)




        _conditions = d.pop("conditions", UNSET)
        conditions: PromotionConditionsDto | Unset
        if isinstance(_conditions,  Unset):
            conditions = UNSET
        else:
            conditions = PromotionConditionsDto.from_dict(_conditions)




        _limits = d.pop("limits", UNSET)
        limits: PromotionLimitsDto | Unset
        if isinstance(_limits,  Unset):
            limits = UNSET
        else:
            limits = PromotionLimitsDto.from_dict(_limits)




        _valid_from = d.pop("validFrom", UNSET)
        valid_from: datetime.date | Unset
        if isinstance(_valid_from,  Unset):
            valid_from = UNSET
        else:
            valid_from = datetime.date.fromisoformat(_valid_from)




        used_count = d.pop("usedCount", UNSET)

        def _parse_remaining_usage(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        remaining_usage = _parse_remaining_usage(d.pop("remainingUsage", UNSET))


        is_live = d.pop("isLive", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at,  Unset):
            updated_at = UNSET
        else:
            updated_at = datetime.datetime.fromisoformat(_updated_at)




        promotion_dto = cls(
            id=id,
            name=name,
            code=code,
            type_=type_,
            status=status,
            channels=channels,
            benefit=benefit,
            conditions=conditions,
            limits=limits,
            valid_from=valid_from,
            used_count=used_count,
            remaining_usage=remaining_usage,
            is_live=is_live,
            created_at=created_at,
            updated_at=updated_at,
        )

        return promotion_dto

