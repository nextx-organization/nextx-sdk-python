from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.promotion_conditions_dto_audience import check_promotion_conditions_dto_audience
from ..models.promotion_conditions_dto_audience import PromotionConditionsDtoAudience
from ..models.promotion_conditions_dto_order_channel import check_promotion_conditions_dto_order_channel
from ..models.promotion_conditions_dto_order_channel import PromotionConditionsDtoOrderChannel
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="PromotionConditionsDto")



@_attrs_define
class PromotionConditionsDto:
    

    branch_ids: list[UUID] | None | Unset = UNSET
    """ Id các chi nhánh áp dụng, rỗng là mọi chi nhánh """
    sport_type_ids: list[UUID] | None | Unset = UNSET
    """ Id các môn áp dụng, rỗng là mọi môn """
    zone_ids: list[UUID] | None | Unset = UNSET
    """ Id các khu sân áp dụng, rỗng là mọi khu """
    from_time: None | str | Unset = UNSET
    """ Từ giờ """
    to_time: None | str | Unset = UNSET
    """ Đến giờ """
    day_of_week_mask: int | Unset = UNSET
    """ Các ngày áp dụng, cộng dồn: chủ nhật 1, thứ hai 2, thứ ba 4 tới thứ bảy 64; `0` là mọi ngày """
    audience: PromotionConditionsDtoAudience | Unset = UNSET
    """ Áp dụng cho ai: `All` mọi khách, `NewCustomer` khách mới, `Tier` theo hạng, `CustomerGroup` theo nhóm """
    min_tier_id: None | Unset | UUID = UNSET
    """ Id hạng thấp nhất được dùng """
    customer_group_ids: list[UUID] | None | Unset = UNSET
    """ Id các nhóm khách được dùng """
    order_channel: PromotionConditionsDtoOrderChannel | Unset = UNSET
    """ Đặt sân qua đâu: `Both` mọi nơi, `Counter` tại quầy, `App` trên ứng dụng """





    def to_dict(self) -> dict[str, Any]:
        branch_ids: list[str] | None | Unset
        if isinstance(self.branch_ids, Unset):
            branch_ids = UNSET
        elif isinstance(self.branch_ids, list):
            branch_ids = []
            for branch_ids_type_0_item_data in self.branch_ids:
                branch_ids_type_0_item = str(branch_ids_type_0_item_data)
                branch_ids.append(branch_ids_type_0_item)


        else:
            branch_ids = self.branch_ids

        sport_type_ids: list[str] | None | Unset
        if isinstance(self.sport_type_ids, Unset):
            sport_type_ids = UNSET
        elif isinstance(self.sport_type_ids, list):
            sport_type_ids = []
            for sport_type_ids_type_0_item_data in self.sport_type_ids:
                sport_type_ids_type_0_item = str(sport_type_ids_type_0_item_data)
                sport_type_ids.append(sport_type_ids_type_0_item)


        else:
            sport_type_ids = self.sport_type_ids

        zone_ids: list[str] | None | Unset
        if isinstance(self.zone_ids, Unset):
            zone_ids = UNSET
        elif isinstance(self.zone_ids, list):
            zone_ids = []
            for zone_ids_type_0_item_data in self.zone_ids:
                zone_ids_type_0_item = str(zone_ids_type_0_item_data)
                zone_ids.append(zone_ids_type_0_item)


        else:
            zone_ids = self.zone_ids

        from_time: None | str | Unset
        if isinstance(self.from_time, Unset):
            from_time = UNSET
        else:
            from_time = self.from_time

        to_time: None | str | Unset
        if isinstance(self.to_time, Unset):
            to_time = UNSET
        else:
            to_time = self.to_time

        day_of_week_mask = self.day_of_week_mask

        audience: str | Unset = UNSET
        if not isinstance(self.audience, Unset):
            audience = self.audience


        min_tier_id: None | str | Unset
        if isinstance(self.min_tier_id, Unset):
            min_tier_id = UNSET
        elif isinstance(self.min_tier_id, UUID):
            min_tier_id = str(self.min_tier_id)
        else:
            min_tier_id = self.min_tier_id

        customer_group_ids: list[str] | None | Unset
        if isinstance(self.customer_group_ids, Unset):
            customer_group_ids = UNSET
        elif isinstance(self.customer_group_ids, list):
            customer_group_ids = []
            for customer_group_ids_type_0_item_data in self.customer_group_ids:
                customer_group_ids_type_0_item = str(customer_group_ids_type_0_item_data)
                customer_group_ids.append(customer_group_ids_type_0_item)


        else:
            customer_group_ids = self.customer_group_ids

        order_channel: str | Unset = UNSET
        if not isinstance(self.order_channel, Unset):
            order_channel = self.order_channel



        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if branch_ids is not UNSET:
            field_dict["branchIds"] = branch_ids
        if sport_type_ids is not UNSET:
            field_dict["sportTypeIds"] = sport_type_ids
        if zone_ids is not UNSET:
            field_dict["zoneIds"] = zone_ids
        if from_time is not UNSET:
            field_dict["fromTime"] = from_time
        if to_time is not UNSET:
            field_dict["toTime"] = to_time
        if day_of_week_mask is not UNSET:
            field_dict["dayOfWeekMask"] = day_of_week_mask
        if audience is not UNSET:
            field_dict["audience"] = audience
        if min_tier_id is not UNSET:
            field_dict["minTierId"] = min_tier_id
        if customer_group_ids is not UNSET:
            field_dict["customerGroupIds"] = customer_group_ids
        if order_channel is not UNSET:
            field_dict["orderChannel"] = order_channel

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_branch_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                branch_ids_type_0 = []
                _branch_ids_type_0 = data
                for branch_ids_type_0_item_data in (_branch_ids_type_0):
                    branch_ids_type_0_item = UUID(branch_ids_type_0_item_data)



                    branch_ids_type_0.append(branch_ids_type_0_item)

                return branch_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        branch_ids = _parse_branch_ids(d.pop("branchIds", UNSET))


        def _parse_sport_type_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                sport_type_ids_type_0 = []
                _sport_type_ids_type_0 = data
                for sport_type_ids_type_0_item_data in (_sport_type_ids_type_0):
                    sport_type_ids_type_0_item = UUID(sport_type_ids_type_0_item_data)



                    sport_type_ids_type_0.append(sport_type_ids_type_0_item)

                return sport_type_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        sport_type_ids = _parse_sport_type_ids(d.pop("sportTypeIds", UNSET))


        def _parse_zone_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                zone_ids_type_0 = []
                _zone_ids_type_0 = data
                for zone_ids_type_0_item_data in (_zone_ids_type_0):
                    zone_ids_type_0_item = UUID(zone_ids_type_0_item_data)



                    zone_ids_type_0.append(zone_ids_type_0_item)

                return zone_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        zone_ids = _parse_zone_ids(d.pop("zoneIds", UNSET))


        def _parse_from_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        from_time = _parse_from_time(d.pop("fromTime", UNSET))


        def _parse_to_time(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        to_time = _parse_to_time(d.pop("toTime", UNSET))


        day_of_week_mask = d.pop("dayOfWeekMask", UNSET)

        _audience = d.pop("audience", UNSET)
        audience: PromotionConditionsDtoAudience | Unset
        if isinstance(_audience,  Unset):
            audience = UNSET
        else:
            audience = check_promotion_conditions_dto_audience(_audience)




        def _parse_min_tier_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                min_tier_id_type_0 = UUID(data)



                return min_tier_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        min_tier_id = _parse_min_tier_id(d.pop("minTierId", UNSET))


        def _parse_customer_group_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                customer_group_ids_type_0 = []
                _customer_group_ids_type_0 = data
                for customer_group_ids_type_0_item_data in (_customer_group_ids_type_0):
                    customer_group_ids_type_0_item = UUID(customer_group_ids_type_0_item_data)



                    customer_group_ids_type_0.append(customer_group_ids_type_0_item)

                return customer_group_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        customer_group_ids = _parse_customer_group_ids(d.pop("customerGroupIds", UNSET))


        _order_channel = d.pop("orderChannel", UNSET)
        order_channel: PromotionConditionsDtoOrderChannel | Unset
        if isinstance(_order_channel,  Unset):
            order_channel = UNSET
        else:
            order_channel = check_promotion_conditions_dto_order_channel(_order_channel)




        promotion_conditions_dto = cls(
            branch_ids=branch_ids,
            sport_type_ids=sport_type_ids,
            zone_ids=zone_ids,
            from_time=from_time,
            to_time=to_time,
            day_of_week_mask=day_of_week_mask,
            audience=audience,
            min_tier_id=min_tier_id,
            customer_group_ids=customer_group_ids,
            order_channel=order_channel,
        )

        return promotion_conditions_dto

