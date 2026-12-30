from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="PromotionConditionDto")



@_attrs_define
class PromotionConditionDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    condition_type: None | str | Unset = UNSET
    """ Loại điều kiện, ví dụ `BUY_QTY`, `SPEND_AMOUNT`, `MIN_ORDER_AMOUNT` """
    condition_value: float | Unset = UNSET
    """ Giá trị cần đạt """
    reward_type: None | str | Unset = UNSET
    """ Loại quà tặng, ví dụ `POINTS` điểm, `VOUCHER` phiếu quà, `GET_FREE_ITEMS` tặng hàng """
    reward_value: float | None | Unset = UNSET
    """ Giá trị quà tặng, theo loại quà """
    reward_product_id: None | Unset | UUID = UNSET
    """ Id sản phẩm được tặng """
    reward_quantity: float | None | Unset = UNSET
    """ Số lượng tặng """
    reward_variant_id: None | Unset | UUID = UNSET
    """ Id biến thể được tặng """
    buy_product_id: None | Unset | UUID = UNSET
    """ Id sản phẩm cần mua """
    rule_group_id: None | Unset | UUID = UNSET
    """ Id nhóm điều kiện """
    is_required: bool | Unset = UNSET
    """ Điều kiện này có bắt buộc không """
    buy_target_type: None | str | Unset = UNSET
    """ Đối tượng cần mua: sản phẩm, nhóm hàng hoặc thương hiệu """
    buy_category_id: None | Unset | UUID = UNSET
    """ Id nhóm hàng cần mua """
    buy_brand_id: None | Unset | UUID = UNSET
    """ Id thương hiệu cần mua """
    operator_type: None | str | Unset = UNSET
    """ Phép so sánh, ví dụ `GTE` là từ mức này trở lên """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        condition_type: None | str | Unset
        if isinstance(self.condition_type, Unset):
            condition_type = UNSET
        else:
            condition_type = self.condition_type

        condition_value = self.condition_value

        reward_type: None | str | Unset
        if isinstance(self.reward_type, Unset):
            reward_type = UNSET
        else:
            reward_type = self.reward_type

        reward_value: float | None | Unset
        if isinstance(self.reward_value, Unset):
            reward_value = UNSET
        else:
            reward_value = self.reward_value

        reward_product_id: None | str | Unset
        if isinstance(self.reward_product_id, Unset):
            reward_product_id = UNSET
        elif isinstance(self.reward_product_id, UUID):
            reward_product_id = str(self.reward_product_id)
        else:
            reward_product_id = self.reward_product_id

        reward_quantity: float | None | Unset
        if isinstance(self.reward_quantity, Unset):
            reward_quantity = UNSET
        else:
            reward_quantity = self.reward_quantity

        reward_variant_id: None | str | Unset
        if isinstance(self.reward_variant_id, Unset):
            reward_variant_id = UNSET
        elif isinstance(self.reward_variant_id, UUID):
            reward_variant_id = str(self.reward_variant_id)
        else:
            reward_variant_id = self.reward_variant_id

        buy_product_id: None | str | Unset
        if isinstance(self.buy_product_id, Unset):
            buy_product_id = UNSET
        elif isinstance(self.buy_product_id, UUID):
            buy_product_id = str(self.buy_product_id)
        else:
            buy_product_id = self.buy_product_id

        rule_group_id: None | str | Unset
        if isinstance(self.rule_group_id, Unset):
            rule_group_id = UNSET
        elif isinstance(self.rule_group_id, UUID):
            rule_group_id = str(self.rule_group_id)
        else:
            rule_group_id = self.rule_group_id

        is_required = self.is_required

        buy_target_type: None | str | Unset
        if isinstance(self.buy_target_type, Unset):
            buy_target_type = UNSET
        else:
            buy_target_type = self.buy_target_type

        buy_category_id: None | str | Unset
        if isinstance(self.buy_category_id, Unset):
            buy_category_id = UNSET
        elif isinstance(self.buy_category_id, UUID):
            buy_category_id = str(self.buy_category_id)
        else:
            buy_category_id = self.buy_category_id

        buy_brand_id: None | str | Unset
        if isinstance(self.buy_brand_id, Unset):
            buy_brand_id = UNSET
        elif isinstance(self.buy_brand_id, UUID):
            buy_brand_id = str(self.buy_brand_id)
        else:
            buy_brand_id = self.buy_brand_id

        operator_type: None | str | Unset
        if isinstance(self.operator_type, Unset):
            operator_type = UNSET
        else:
            operator_type = self.operator_type


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if condition_type is not UNSET:
            field_dict["conditionType"] = condition_type
        if condition_value is not UNSET:
            field_dict["conditionValue"] = condition_value
        if reward_type is not UNSET:
            field_dict["rewardType"] = reward_type
        if reward_value is not UNSET:
            field_dict["rewardValue"] = reward_value
        if reward_product_id is not UNSET:
            field_dict["rewardProductId"] = reward_product_id
        if reward_quantity is not UNSET:
            field_dict["rewardQuantity"] = reward_quantity
        if reward_variant_id is not UNSET:
            field_dict["rewardVariantId"] = reward_variant_id
        if buy_product_id is not UNSET:
            field_dict["buyProductId"] = buy_product_id
        if rule_group_id is not UNSET:
            field_dict["ruleGroupId"] = rule_group_id
        if is_required is not UNSET:
            field_dict["isRequired"] = is_required
        if buy_target_type is not UNSET:
            field_dict["buyTargetType"] = buy_target_type
        if buy_category_id is not UNSET:
            field_dict["buyCategoryId"] = buy_category_id
        if buy_brand_id is not UNSET:
            field_dict["buyBrandId"] = buy_brand_id
        if operator_type is not UNSET:
            field_dict["operatorType"] = operator_type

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




        def _parse_condition_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        condition_type = _parse_condition_type(d.pop("conditionType", UNSET))


        condition_value = d.pop("conditionValue", UNSET)

        def _parse_reward_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reward_type = _parse_reward_type(d.pop("rewardType", UNSET))


        def _parse_reward_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        reward_value = _parse_reward_value(d.pop("rewardValue", UNSET))


        def _parse_reward_product_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reward_product_id_type_0 = UUID(data)



                return reward_product_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        reward_product_id = _parse_reward_product_id(d.pop("rewardProductId", UNSET))


        def _parse_reward_quantity(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        reward_quantity = _parse_reward_quantity(d.pop("rewardQuantity", UNSET))


        def _parse_reward_variant_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reward_variant_id_type_0 = UUID(data)



                return reward_variant_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        reward_variant_id = _parse_reward_variant_id(d.pop("rewardVariantId", UNSET))


        def _parse_buy_product_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                buy_product_id_type_0 = UUID(data)



                return buy_product_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        buy_product_id = _parse_buy_product_id(d.pop("buyProductId", UNSET))


        def _parse_rule_group_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                rule_group_id_type_0 = UUID(data)



                return rule_group_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        rule_group_id = _parse_rule_group_id(d.pop("ruleGroupId", UNSET))


        is_required = d.pop("isRequired", UNSET)

        def _parse_buy_target_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        buy_target_type = _parse_buy_target_type(d.pop("buyTargetType", UNSET))


        def _parse_buy_category_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                buy_category_id_type_0 = UUID(data)



                return buy_category_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        buy_category_id = _parse_buy_category_id(d.pop("buyCategoryId", UNSET))


        def _parse_buy_brand_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                buy_brand_id_type_0 = UUID(data)



                return buy_brand_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        buy_brand_id = _parse_buy_brand_id(d.pop("buyBrandId", UNSET))


        def _parse_operator_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        operator_type = _parse_operator_type(d.pop("operatorType", UNSET))


        promotion_condition_dto = cls(
            id=id,
            condition_type=condition_type,
            condition_value=condition_value,
            reward_type=reward_type,
            reward_value=reward_value,
            reward_product_id=reward_product_id,
            reward_quantity=reward_quantity,
            reward_variant_id=reward_variant_id,
            buy_product_id=buy_product_id,
            rule_group_id=rule_group_id,
            is_required=is_required,
            buy_target_type=buy_target_type,
            buy_category_id=buy_category_id,
            buy_brand_id=buy_brand_id,
            operator_type=operator_type,
        )

        return promotion_condition_dto

