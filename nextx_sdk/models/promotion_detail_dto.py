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
  from ..models.promotion_condition_dto import PromotionConditionDto





T = TypeVar("T", bound="PromotionDetailDto")



@_attrs_define
class PromotionDetailDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    name: None | str | Unset = UNSET
    """ Tên """
    discount_type: None | str | Unset = UNSET
    """ Kiểu giảm: `PERCENT` theo %, `FIXED` theo số tiền, `FLAT_PRICE` đồng giá, `FREE` miễn phí giao hàng """
    discount_value: float | None | Unset = UNSET
    """ Mức giảm, hiểu theo `discountType` """
    max_discount_amount: float | None | Unset = UNSET
    """ Giảm tối đa, VND """
    min_order_amount: float | None | Unset = UNSET
    """ Giá trị đơn tối thiểu, VND """
    promotion_type: None | str | Unset = UNSET
    """ Loại khuyến mãi, ví dụ `ORDER` theo đơn, `SHIPPING` phí giao """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    valid_from: datetime.datetime | Unset = UNSET
    """ Hiệu lực từ """
    valid_to: datetime.datetime | None | Unset = UNSET
    """ Hiệu lực đến """
    max_uses: int | None | Unset = UNSET
    """ Số lượt dùng tối đa, `null` là không giới hạn """
    used_count: int | Unset = UNSET
    """ Số lượt đã dùng """
    max_uses_per_customer: int | None | Unset = UNSET
    """ Số lượt dùng tối đa mỗi khách """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    description: None | str | Unset = UNSET
    """ Mô tả """
    schedule_config: None | str | Unset = UNSET
    """ Khung giờ áp dụng, dạng chuỗi JSON """
    conditions: list[PromotionConditionDto] | None | Unset = UNSET
    """ Các điều kiện của khuyến mãi """
    applicable_sku_ids: list[UUID] | None | Unset = UNSET
    """ Id các biến thể áp dụng """
    is_auto_apply: bool | Unset = UNSET
    """ `true` khi tự áp dụng, không cần nhập mã """
    priority: int | Unset = UNSET
    """ Mức ưu tiên """
    customer_type: None | str | Unset = UNSET
    """ Loại khách """
    min_customer_spent: float | None | Unset = UNSET
    """ Khách đã chi tiêu tối thiểu, VND """
    min_customer_orders: int | None | Unset = UNSET
    """ Khách đã có tối thiểu số đơn """
    applicable_customer_group_ids: list[UUID] | None | Unset = UNSET
    """ Id nhóm khách áp dụng, `null` là mọi nhóm """
    applicable_category_ids: list[UUID] | None | Unset = UNSET
    """ Id nhóm hàng áp dụng, `null` là mọi nhóm """
    applicable_brand_ids: list[UUID] | None | Unset = UNSET
    """ Id thương hiệu áp dụng, `null` là mọi thương hiệu """
    min_unit_price: float | None | Unset = UNSET
    """ Đơn giá sản phẩm từ, VND """
    max_unit_price: float | None | Unset = UNSET
    """ Đơn giá sản phẩm đến, VND """
    exclude_product_ids: list[UUID] | None | Unset = UNSET
    """ Id sản phẩm không áp dụng """
    exclude_category_ids: list[UUID] | None | Unset = UNSET
    """ Id nhóm hàng không áp dụng """
    exclude_brand_ids: list[UUID] | None | Unset = UNSET
    """ Id thương hiệu không áp dụng """
    min_item_qty: int | None | Unset = UNSET
    """ Số lượng hàng tối thiểu """
    ship_region_mode: None | str | Unset = UNSET
    """ Cách áp dụng theo khu vực giao hàng """
    ship_province_codes: list[str] | None | Unset = UNSET
    """ Mã tỉnh của khu vực giao hàng """
    reward_type: None | str | Unset = UNSET
    """ Loại quà tặng, ví dụ `POINTS` điểm, `VOUCHER` phiếu quà, `GET_FREE_ITEMS` tặng hàng """
    reward_value: int | None | Unset = UNSET
    """ Giá trị quà tặng, theo loại quà """
    reward_voucher_batch_id: None | Unset | UUID = UNSET
    """ Id đợt phiếu quà được tặng """
    applicable_product_ids: list[UUID] | None | Unset = UNSET
    """ Id sản phẩm áp dụng """
    scope_branch_ids: list[UUID] | None | Unset = UNSET
    """ Id các chi nhánh áp dụng """
    scope_seller_ids: list[UUID] | None | Unset = UNSET
    """ Id nhân viên bán được áp dụng """





    def to_dict(self) -> dict[str, Any]:
        from ..models.promotion_condition_dto import PromotionConditionDto # noqa: PLC0415
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        discount_type: None | str | Unset
        if isinstance(self.discount_type, Unset):
            discount_type = UNSET
        else:
            discount_type = self.discount_type

        discount_value: float | None | Unset
        if isinstance(self.discount_value, Unset):
            discount_value = UNSET
        else:
            discount_value = self.discount_value

        max_discount_amount: float | None | Unset
        if isinstance(self.max_discount_amount, Unset):
            max_discount_amount = UNSET
        else:
            max_discount_amount = self.max_discount_amount

        min_order_amount: float | None | Unset
        if isinstance(self.min_order_amount, Unset):
            min_order_amount = UNSET
        else:
            min_order_amount = self.min_order_amount

        promotion_type: None | str | Unset
        if isinstance(self.promotion_type, Unset):
            promotion_type = UNSET
        else:
            promotion_type = self.promotion_type

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        is_active = self.is_active

        valid_from: str | Unset = UNSET
        if not isinstance(self.valid_from, Unset):
            valid_from = self.valid_from.isoformat()

        valid_to: None | str | Unset
        if isinstance(self.valid_to, Unset):
            valid_to = UNSET
        elif isinstance(self.valid_to, datetime.datetime):
            valid_to = self.valid_to.isoformat()
        else:
            valid_to = self.valid_to

        max_uses: int | None | Unset
        if isinstance(self.max_uses, Unset):
            max_uses = UNSET
        else:
            max_uses = self.max_uses

        used_count = self.used_count

        max_uses_per_customer: int | None | Unset
        if isinstance(self.max_uses_per_customer, Unset):
            max_uses_per_customer = UNSET
        else:
            max_uses_per_customer = self.max_uses_per_customer

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        schedule_config: None | str | Unset
        if isinstance(self.schedule_config, Unset):
            schedule_config = UNSET
        else:
            schedule_config = self.schedule_config

        conditions: list[dict[str, Any]] | None | Unset
        if isinstance(self.conditions, Unset):
            conditions = UNSET
        elif isinstance(self.conditions, list):
            conditions = []
            for conditions_type_0_item_data in self.conditions:
                conditions_type_0_item = conditions_type_0_item_data.to_dict()
                conditions.append(conditions_type_0_item)


        else:
            conditions = self.conditions

        applicable_sku_ids: list[str] | None | Unset
        if isinstance(self.applicable_sku_ids, Unset):
            applicable_sku_ids = UNSET
        elif isinstance(self.applicable_sku_ids, list):
            applicable_sku_ids = []
            for applicable_sku_ids_type_0_item_data in self.applicable_sku_ids:
                applicable_sku_ids_type_0_item = str(applicable_sku_ids_type_0_item_data)
                applicable_sku_ids.append(applicable_sku_ids_type_0_item)


        else:
            applicable_sku_ids = self.applicable_sku_ids

        is_auto_apply = self.is_auto_apply

        priority = self.priority

        customer_type: None | str | Unset
        if isinstance(self.customer_type, Unset):
            customer_type = UNSET
        else:
            customer_type = self.customer_type

        min_customer_spent: float | None | Unset
        if isinstance(self.min_customer_spent, Unset):
            min_customer_spent = UNSET
        else:
            min_customer_spent = self.min_customer_spent

        min_customer_orders: int | None | Unset
        if isinstance(self.min_customer_orders, Unset):
            min_customer_orders = UNSET
        else:
            min_customer_orders = self.min_customer_orders

        applicable_customer_group_ids: list[str] | None | Unset
        if isinstance(self.applicable_customer_group_ids, Unset):
            applicable_customer_group_ids = UNSET
        elif isinstance(self.applicable_customer_group_ids, list):
            applicable_customer_group_ids = []
            for applicable_customer_group_ids_type_0_item_data in self.applicable_customer_group_ids:
                applicable_customer_group_ids_type_0_item = str(applicable_customer_group_ids_type_0_item_data)
                applicable_customer_group_ids.append(applicable_customer_group_ids_type_0_item)


        else:
            applicable_customer_group_ids = self.applicable_customer_group_ids

        applicable_category_ids: list[str] | None | Unset
        if isinstance(self.applicable_category_ids, Unset):
            applicable_category_ids = UNSET
        elif isinstance(self.applicable_category_ids, list):
            applicable_category_ids = []
            for applicable_category_ids_type_0_item_data in self.applicable_category_ids:
                applicable_category_ids_type_0_item = str(applicable_category_ids_type_0_item_data)
                applicable_category_ids.append(applicable_category_ids_type_0_item)


        else:
            applicable_category_ids = self.applicable_category_ids

        applicable_brand_ids: list[str] | None | Unset
        if isinstance(self.applicable_brand_ids, Unset):
            applicable_brand_ids = UNSET
        elif isinstance(self.applicable_brand_ids, list):
            applicable_brand_ids = []
            for applicable_brand_ids_type_0_item_data in self.applicable_brand_ids:
                applicable_brand_ids_type_0_item = str(applicable_brand_ids_type_0_item_data)
                applicable_brand_ids.append(applicable_brand_ids_type_0_item)


        else:
            applicable_brand_ids = self.applicable_brand_ids

        min_unit_price: float | None | Unset
        if isinstance(self.min_unit_price, Unset):
            min_unit_price = UNSET
        else:
            min_unit_price = self.min_unit_price

        max_unit_price: float | None | Unset
        if isinstance(self.max_unit_price, Unset):
            max_unit_price = UNSET
        else:
            max_unit_price = self.max_unit_price

        exclude_product_ids: list[str] | None | Unset
        if isinstance(self.exclude_product_ids, Unset):
            exclude_product_ids = UNSET
        elif isinstance(self.exclude_product_ids, list):
            exclude_product_ids = []
            for exclude_product_ids_type_0_item_data in self.exclude_product_ids:
                exclude_product_ids_type_0_item = str(exclude_product_ids_type_0_item_data)
                exclude_product_ids.append(exclude_product_ids_type_0_item)


        else:
            exclude_product_ids = self.exclude_product_ids

        exclude_category_ids: list[str] | None | Unset
        if isinstance(self.exclude_category_ids, Unset):
            exclude_category_ids = UNSET
        elif isinstance(self.exclude_category_ids, list):
            exclude_category_ids = []
            for exclude_category_ids_type_0_item_data in self.exclude_category_ids:
                exclude_category_ids_type_0_item = str(exclude_category_ids_type_0_item_data)
                exclude_category_ids.append(exclude_category_ids_type_0_item)


        else:
            exclude_category_ids = self.exclude_category_ids

        exclude_brand_ids: list[str] | None | Unset
        if isinstance(self.exclude_brand_ids, Unset):
            exclude_brand_ids = UNSET
        elif isinstance(self.exclude_brand_ids, list):
            exclude_brand_ids = []
            for exclude_brand_ids_type_0_item_data in self.exclude_brand_ids:
                exclude_brand_ids_type_0_item = str(exclude_brand_ids_type_0_item_data)
                exclude_brand_ids.append(exclude_brand_ids_type_0_item)


        else:
            exclude_brand_ids = self.exclude_brand_ids

        min_item_qty: int | None | Unset
        if isinstance(self.min_item_qty, Unset):
            min_item_qty = UNSET
        else:
            min_item_qty = self.min_item_qty

        ship_region_mode: None | str | Unset
        if isinstance(self.ship_region_mode, Unset):
            ship_region_mode = UNSET
        else:
            ship_region_mode = self.ship_region_mode

        ship_province_codes: list[str] | None | Unset
        if isinstance(self.ship_province_codes, Unset):
            ship_province_codes = UNSET
        elif isinstance(self.ship_province_codes, list):
            ship_province_codes = self.ship_province_codes


        else:
            ship_province_codes = self.ship_province_codes

        reward_type: None | str | Unset
        if isinstance(self.reward_type, Unset):
            reward_type = UNSET
        else:
            reward_type = self.reward_type

        reward_value: int | None | Unset
        if isinstance(self.reward_value, Unset):
            reward_value = UNSET
        else:
            reward_value = self.reward_value

        reward_voucher_batch_id: None | str | Unset
        if isinstance(self.reward_voucher_batch_id, Unset):
            reward_voucher_batch_id = UNSET
        elif isinstance(self.reward_voucher_batch_id, UUID):
            reward_voucher_batch_id = str(self.reward_voucher_batch_id)
        else:
            reward_voucher_batch_id = self.reward_voucher_batch_id

        applicable_product_ids: list[str] | None | Unset
        if isinstance(self.applicable_product_ids, Unset):
            applicable_product_ids = UNSET
        elif isinstance(self.applicable_product_ids, list):
            applicable_product_ids = []
            for applicable_product_ids_type_0_item_data in self.applicable_product_ids:
                applicable_product_ids_type_0_item = str(applicable_product_ids_type_0_item_data)
                applicable_product_ids.append(applicable_product_ids_type_0_item)


        else:
            applicable_product_ids = self.applicable_product_ids

        scope_branch_ids: list[str] | None | Unset
        if isinstance(self.scope_branch_ids, Unset):
            scope_branch_ids = UNSET
        elif isinstance(self.scope_branch_ids, list):
            scope_branch_ids = []
            for scope_branch_ids_type_0_item_data in self.scope_branch_ids:
                scope_branch_ids_type_0_item = str(scope_branch_ids_type_0_item_data)
                scope_branch_ids.append(scope_branch_ids_type_0_item)


        else:
            scope_branch_ids = self.scope_branch_ids

        scope_seller_ids: list[str] | None | Unset
        if isinstance(self.scope_seller_ids, Unset):
            scope_seller_ids = UNSET
        elif isinstance(self.scope_seller_ids, list):
            scope_seller_ids = []
            for scope_seller_ids_type_0_item_data in self.scope_seller_ids:
                scope_seller_ids_type_0_item = str(scope_seller_ids_type_0_item_data)
                scope_seller_ids.append(scope_seller_ids_type_0_item)


        else:
            scope_seller_ids = self.scope_seller_ids


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if name is not UNSET:
            field_dict["name"] = name
        if discount_type is not UNSET:
            field_dict["discountType"] = discount_type
        if discount_value is not UNSET:
            field_dict["discountValue"] = discount_value
        if max_discount_amount is not UNSET:
            field_dict["maxDiscountAmount"] = max_discount_amount
        if min_order_amount is not UNSET:
            field_dict["minOrderAmount"] = min_order_amount
        if promotion_type is not UNSET:
            field_dict["promotionType"] = promotion_type
        if status is not UNSET:
            field_dict["status"] = status
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if valid_from is not UNSET:
            field_dict["validFrom"] = valid_from
        if valid_to is not UNSET:
            field_dict["validTo"] = valid_to
        if max_uses is not UNSET:
            field_dict["maxUses"] = max_uses
        if used_count is not UNSET:
            field_dict["usedCount"] = used_count
        if max_uses_per_customer is not UNSET:
            field_dict["maxUsesPerCustomer"] = max_uses_per_customer
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if description is not UNSET:
            field_dict["description"] = description
        if schedule_config is not UNSET:
            field_dict["scheduleConfig"] = schedule_config
        if conditions is not UNSET:
            field_dict["conditions"] = conditions
        if applicable_sku_ids is not UNSET:
            field_dict["applicableSkuIds"] = applicable_sku_ids
        if is_auto_apply is not UNSET:
            field_dict["isAutoApply"] = is_auto_apply
        if priority is not UNSET:
            field_dict["priority"] = priority
        if customer_type is not UNSET:
            field_dict["customerType"] = customer_type
        if min_customer_spent is not UNSET:
            field_dict["minCustomerSpent"] = min_customer_spent
        if min_customer_orders is not UNSET:
            field_dict["minCustomerOrders"] = min_customer_orders
        if applicable_customer_group_ids is not UNSET:
            field_dict["applicableCustomerGroupIds"] = applicable_customer_group_ids
        if applicable_category_ids is not UNSET:
            field_dict["applicableCategoryIds"] = applicable_category_ids
        if applicable_brand_ids is not UNSET:
            field_dict["applicableBrandIds"] = applicable_brand_ids
        if min_unit_price is not UNSET:
            field_dict["minUnitPrice"] = min_unit_price
        if max_unit_price is not UNSET:
            field_dict["maxUnitPrice"] = max_unit_price
        if exclude_product_ids is not UNSET:
            field_dict["excludeProductIds"] = exclude_product_ids
        if exclude_category_ids is not UNSET:
            field_dict["excludeCategoryIds"] = exclude_category_ids
        if exclude_brand_ids is not UNSET:
            field_dict["excludeBrandIds"] = exclude_brand_ids
        if min_item_qty is not UNSET:
            field_dict["minItemQty"] = min_item_qty
        if ship_region_mode is not UNSET:
            field_dict["shipRegionMode"] = ship_region_mode
        if ship_province_codes is not UNSET:
            field_dict["shipProvinceCodes"] = ship_province_codes
        if reward_type is not UNSET:
            field_dict["rewardType"] = reward_type
        if reward_value is not UNSET:
            field_dict["rewardValue"] = reward_value
        if reward_voucher_batch_id is not UNSET:
            field_dict["rewardVoucherBatchId"] = reward_voucher_batch_id
        if applicable_product_ids is not UNSET:
            field_dict["applicableProductIds"] = applicable_product_ids
        if scope_branch_ids is not UNSET:
            field_dict["scopeBranchIds"] = scope_branch_ids
        if scope_seller_ids is not UNSET:
            field_dict["scopeSellerIds"] = scope_seller_ids

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.promotion_condition_dto import PromotionConditionDto # noqa: PLC0415
        d = dict(src_dict)
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id,  Unset):
            id = UNSET
        else:
            id = UUID(_id)




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        def _parse_discount_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        discount_type = _parse_discount_type(d.pop("discountType", UNSET))


        def _parse_discount_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        discount_value = _parse_discount_value(d.pop("discountValue", UNSET))


        def _parse_max_discount_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        max_discount_amount = _parse_max_discount_amount(d.pop("maxDiscountAmount", UNSET))


        def _parse_min_order_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        min_order_amount = _parse_min_order_amount(d.pop("minOrderAmount", UNSET))


        def _parse_promotion_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        promotion_type = _parse_promotion_type(d.pop("promotionType", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        is_active = d.pop("isActive", UNSET)

        _valid_from = d.pop("validFrom", UNSET)
        valid_from: datetime.datetime | Unset
        if isinstance(_valid_from,  Unset):
            valid_from = UNSET
        else:
            valid_from = datetime.datetime.fromisoformat(_valid_from)




        def _parse_valid_to(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                valid_to_type_0 = datetime.datetime.fromisoformat(data)



                return valid_to_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        valid_to = _parse_valid_to(d.pop("validTo", UNSET))


        def _parse_max_uses(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_uses = _parse_max_uses(d.pop("maxUses", UNSET))


        used_count = d.pop("usedCount", UNSET)

        def _parse_max_uses_per_customer(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_uses_per_customer = _parse_max_uses_per_customer(d.pop("maxUsesPerCustomer", UNSET))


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




        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))


        def _parse_schedule_config(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        schedule_config = _parse_schedule_config(d.pop("scheduleConfig", UNSET))


        def _parse_conditions(data: object) -> list[PromotionConditionDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                conditions_type_0 = []
                _conditions_type_0 = data
                for conditions_type_0_item_data in (_conditions_type_0):
                    conditions_type_0_item = PromotionConditionDto.from_dict(conditions_type_0_item_data)



                    conditions_type_0.append(conditions_type_0_item)

                return conditions_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PromotionConditionDto] | None | Unset, data)

        conditions = _parse_conditions(d.pop("conditions", UNSET))


        def _parse_applicable_sku_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                applicable_sku_ids_type_0 = []
                _applicable_sku_ids_type_0 = data
                for applicable_sku_ids_type_0_item_data in (_applicable_sku_ids_type_0):
                    applicable_sku_ids_type_0_item = UUID(applicable_sku_ids_type_0_item_data)



                    applicable_sku_ids_type_0.append(applicable_sku_ids_type_0_item)

                return applicable_sku_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        applicable_sku_ids = _parse_applicable_sku_ids(d.pop("applicableSkuIds", UNSET))


        is_auto_apply = d.pop("isAutoApply", UNSET)

        priority = d.pop("priority", UNSET)

        def _parse_customer_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_type = _parse_customer_type(d.pop("customerType", UNSET))


        def _parse_min_customer_spent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        min_customer_spent = _parse_min_customer_spent(d.pop("minCustomerSpent", UNSET))


        def _parse_min_customer_orders(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        min_customer_orders = _parse_min_customer_orders(d.pop("minCustomerOrders", UNSET))


        def _parse_applicable_customer_group_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                applicable_customer_group_ids_type_0 = []
                _applicable_customer_group_ids_type_0 = data
                for applicable_customer_group_ids_type_0_item_data in (_applicable_customer_group_ids_type_0):
                    applicable_customer_group_ids_type_0_item = UUID(applicable_customer_group_ids_type_0_item_data)



                    applicable_customer_group_ids_type_0.append(applicable_customer_group_ids_type_0_item)

                return applicable_customer_group_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        applicable_customer_group_ids = _parse_applicable_customer_group_ids(d.pop("applicableCustomerGroupIds", UNSET))


        def _parse_applicable_category_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                applicable_category_ids_type_0 = []
                _applicable_category_ids_type_0 = data
                for applicable_category_ids_type_0_item_data in (_applicable_category_ids_type_0):
                    applicable_category_ids_type_0_item = UUID(applicable_category_ids_type_0_item_data)



                    applicable_category_ids_type_0.append(applicable_category_ids_type_0_item)

                return applicable_category_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        applicable_category_ids = _parse_applicable_category_ids(d.pop("applicableCategoryIds", UNSET))


        def _parse_applicable_brand_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                applicable_brand_ids_type_0 = []
                _applicable_brand_ids_type_0 = data
                for applicable_brand_ids_type_0_item_data in (_applicable_brand_ids_type_0):
                    applicable_brand_ids_type_0_item = UUID(applicable_brand_ids_type_0_item_data)



                    applicable_brand_ids_type_0.append(applicable_brand_ids_type_0_item)

                return applicable_brand_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        applicable_brand_ids = _parse_applicable_brand_ids(d.pop("applicableBrandIds", UNSET))


        def _parse_min_unit_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        min_unit_price = _parse_min_unit_price(d.pop("minUnitPrice", UNSET))


        def _parse_max_unit_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        max_unit_price = _parse_max_unit_price(d.pop("maxUnitPrice", UNSET))


        def _parse_exclude_product_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                exclude_product_ids_type_0 = []
                _exclude_product_ids_type_0 = data
                for exclude_product_ids_type_0_item_data in (_exclude_product_ids_type_0):
                    exclude_product_ids_type_0_item = UUID(exclude_product_ids_type_0_item_data)



                    exclude_product_ids_type_0.append(exclude_product_ids_type_0_item)

                return exclude_product_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        exclude_product_ids = _parse_exclude_product_ids(d.pop("excludeProductIds", UNSET))


        def _parse_exclude_category_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                exclude_category_ids_type_0 = []
                _exclude_category_ids_type_0 = data
                for exclude_category_ids_type_0_item_data in (_exclude_category_ids_type_0):
                    exclude_category_ids_type_0_item = UUID(exclude_category_ids_type_0_item_data)



                    exclude_category_ids_type_0.append(exclude_category_ids_type_0_item)

                return exclude_category_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        exclude_category_ids = _parse_exclude_category_ids(d.pop("excludeCategoryIds", UNSET))


        def _parse_exclude_brand_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                exclude_brand_ids_type_0 = []
                _exclude_brand_ids_type_0 = data
                for exclude_brand_ids_type_0_item_data in (_exclude_brand_ids_type_0):
                    exclude_brand_ids_type_0_item = UUID(exclude_brand_ids_type_0_item_data)



                    exclude_brand_ids_type_0.append(exclude_brand_ids_type_0_item)

                return exclude_brand_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        exclude_brand_ids = _parse_exclude_brand_ids(d.pop("excludeBrandIds", UNSET))


        def _parse_min_item_qty(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        min_item_qty = _parse_min_item_qty(d.pop("minItemQty", UNSET))


        def _parse_ship_region_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ship_region_mode = _parse_ship_region_mode(d.pop("shipRegionMode", UNSET))


        def _parse_ship_province_codes(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                ship_province_codes_type_0 = cast(list[str], data)

                return ship_province_codes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        ship_province_codes = _parse_ship_province_codes(d.pop("shipProvinceCodes", UNSET))


        def _parse_reward_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reward_type = _parse_reward_type(d.pop("rewardType", UNSET))


        def _parse_reward_value(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        reward_value = _parse_reward_value(d.pop("rewardValue", UNSET))


        def _parse_reward_voucher_batch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                reward_voucher_batch_id_type_0 = UUID(data)



                return reward_voucher_batch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        reward_voucher_batch_id = _parse_reward_voucher_batch_id(d.pop("rewardVoucherBatchId", UNSET))


        def _parse_applicable_product_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                applicable_product_ids_type_0 = []
                _applicable_product_ids_type_0 = data
                for applicable_product_ids_type_0_item_data in (_applicable_product_ids_type_0):
                    applicable_product_ids_type_0_item = UUID(applicable_product_ids_type_0_item_data)



                    applicable_product_ids_type_0.append(applicable_product_ids_type_0_item)

                return applicable_product_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        applicable_product_ids = _parse_applicable_product_ids(d.pop("applicableProductIds", UNSET))


        def _parse_scope_branch_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                scope_branch_ids_type_0 = []
                _scope_branch_ids_type_0 = data
                for scope_branch_ids_type_0_item_data in (_scope_branch_ids_type_0):
                    scope_branch_ids_type_0_item = UUID(scope_branch_ids_type_0_item_data)



                    scope_branch_ids_type_0.append(scope_branch_ids_type_0_item)

                return scope_branch_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        scope_branch_ids = _parse_scope_branch_ids(d.pop("scopeBranchIds", UNSET))


        def _parse_scope_seller_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                scope_seller_ids_type_0 = []
                _scope_seller_ids_type_0 = data
                for scope_seller_ids_type_0_item_data in (_scope_seller_ids_type_0):
                    scope_seller_ids_type_0_item = UUID(scope_seller_ids_type_0_item_data)



                    scope_seller_ids_type_0.append(scope_seller_ids_type_0_item)

                return scope_seller_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        scope_seller_ids = _parse_scope_seller_ids(d.pop("scopeSellerIds", UNSET))


        promotion_detail_dto = cls(
            id=id,
            code=code,
            name=name,
            discount_type=discount_type,
            discount_value=discount_value,
            max_discount_amount=max_discount_amount,
            min_order_amount=min_order_amount,
            promotion_type=promotion_type,
            status=status,
            is_active=is_active,
            valid_from=valid_from,
            valid_to=valid_to,
            max_uses=max_uses,
            used_count=used_count,
            max_uses_per_customer=max_uses_per_customer,
            created_at=created_at,
            updated_at=updated_at,
            description=description,
            schedule_config=schedule_config,
            conditions=conditions,
            applicable_sku_ids=applicable_sku_ids,
            is_auto_apply=is_auto_apply,
            priority=priority,
            customer_type=customer_type,
            min_customer_spent=min_customer_spent,
            min_customer_orders=min_customer_orders,
            applicable_customer_group_ids=applicable_customer_group_ids,
            applicable_category_ids=applicable_category_ids,
            applicable_brand_ids=applicable_brand_ids,
            min_unit_price=min_unit_price,
            max_unit_price=max_unit_price,
            exclude_product_ids=exclude_product_ids,
            exclude_category_ids=exclude_category_ids,
            exclude_brand_ids=exclude_brand_ids,
            min_item_qty=min_item_qty,
            ship_region_mode=ship_region_mode,
            ship_province_codes=ship_province_codes,
            reward_type=reward_type,
            reward_value=reward_value,
            reward_voucher_batch_id=reward_voucher_batch_id,
            applicable_product_ids=applicable_product_ids,
            scope_branch_ids=scope_branch_ids,
            scope_seller_ids=scope_seller_ids,
        )

        return promotion_detail_dto

