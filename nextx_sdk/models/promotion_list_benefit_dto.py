from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="PromotionListBenefitDto")



@_attrs_define
class PromotionListBenefitDto:
    

    buy_qty: float | None | Unset = UNSET
    """ Số lượng cần mua """
    buy_product_name: None | str | Unset = UNSET
    """ Tên sản phẩm cần mua """
    reward_quantity: float | None | Unset = UNSET
    """ Số lượng tặng """
    reward_product_name: None | str | Unset = UNSET
    """ Tên sản phẩm được tặng """
    reward_discount_percent: float | None | Unset = UNSET
    """ Mức giảm cho hàng tặng, % """





    def to_dict(self) -> dict[str, Any]:
        buy_qty: float | None | Unset
        if isinstance(self.buy_qty, Unset):
            buy_qty = UNSET
        else:
            buy_qty = self.buy_qty

        buy_product_name: None | str | Unset
        if isinstance(self.buy_product_name, Unset):
            buy_product_name = UNSET
        else:
            buy_product_name = self.buy_product_name

        reward_quantity: float | None | Unset
        if isinstance(self.reward_quantity, Unset):
            reward_quantity = UNSET
        else:
            reward_quantity = self.reward_quantity

        reward_product_name: None | str | Unset
        if isinstance(self.reward_product_name, Unset):
            reward_product_name = UNSET
        else:
            reward_product_name = self.reward_product_name

        reward_discount_percent: float | None | Unset
        if isinstance(self.reward_discount_percent, Unset):
            reward_discount_percent = UNSET
        else:
            reward_discount_percent = self.reward_discount_percent


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if buy_qty is not UNSET:
            field_dict["buyQty"] = buy_qty
        if buy_product_name is not UNSET:
            field_dict["buyProductName"] = buy_product_name
        if reward_quantity is not UNSET:
            field_dict["rewardQuantity"] = reward_quantity
        if reward_product_name is not UNSET:
            field_dict["rewardProductName"] = reward_product_name
        if reward_discount_percent is not UNSET:
            field_dict["rewardDiscountPercent"] = reward_discount_percent

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        def _parse_buy_qty(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        buy_qty = _parse_buy_qty(d.pop("buyQty", UNSET))


        def _parse_buy_product_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        buy_product_name = _parse_buy_product_name(d.pop("buyProductName", UNSET))


        def _parse_reward_quantity(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        reward_quantity = _parse_reward_quantity(d.pop("rewardQuantity", UNSET))


        def _parse_reward_product_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reward_product_name = _parse_reward_product_name(d.pop("rewardProductName", UNSET))


        def _parse_reward_discount_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        reward_discount_percent = _parse_reward_discount_percent(d.pop("rewardDiscountPercent", UNSET))


        promotion_list_benefit_dto = cls(
            buy_qty=buy_qty,
            buy_product_name=buy_product_name,
            reward_quantity=reward_quantity,
            reward_product_name=reward_product_name,
            reward_discount_percent=reward_discount_percent,
        )

        return promotion_list_benefit_dto

