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
  from ..models.promotion_list_benefit_dto import PromotionListBenefitDto
  from ..models.promotion_product_ref_dto import PromotionProductRefDto





T = TypeVar("T", bound="PromotionListDto")



@_attrs_define
class PromotionListDto:
    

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
    valid_from: datetime.datetime | Unset = UNSET
    """ Hiệu lực từ """
    valid_to: datetime.datetime | None | Unset = UNSET
    """ Hiệu lực đến """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    used_count: int | Unset = UNSET
    """ Số lượt đã dùng """
    max_uses: int | None | Unset = UNSET
    """ Số lượt dùng tối đa, `null` là không giới hạn """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    is_auto_apply: bool | Unset = UNSET
    """ `true` khi tự áp dụng, không cần nhập mã """
    kind: None | str | Unset = UNSET
    """ Loại ưu đãi theo điều kiện: `BUY_X_GET_Y`, `GIFT`, `null` là giảm giá thường """
    promotion_type: None | str | Unset = UNSET
    """ Loại khuyến mãi, ví dụ `ORDER` theo đơn, `SHIPPING` phí giao """
    reward_type: None | str | Unset = UNSET
    """ Loại quà tặng, ví dụ `POINTS` điểm, `VOUCHER` phiếu quà, `GET_FREE_ITEMS` tặng hàng """
    reward_value: int | None | Unset = UNSET
    """ Giá trị quà tặng, theo loại quà """
    benefit: PromotionListBenefitDto | Unset = UNSET
    status: None | str | Unset = UNSET
    """ Trạng thái """
    max_discount_amount: float | None | Unset = UNSET
    """ Giảm tối đa, VND """
    min_order_amount: float | None | Unset = UNSET
    """ Giá trị đơn tối thiểu, VND """
    schedule_config: None | str | Unset = UNSET
    """ Khung giờ áp dụng, dạng chuỗi JSON """
    products: list[PromotionProductRefDto] | None | Unset = UNSET
    """ Các sản phẩm """
    scope_branch_ids: list[UUID] | None | Unset = UNSET
    """ Id các chi nhánh áp dụng """
    min_item_qty: int | None | Unset = UNSET
    """ Số lượng hàng tối thiểu """





    def to_dict(self) -> dict[str, Any]:
        from ..models.promotion_list_benefit_dto import PromotionListBenefitDto # noqa: PLC0415
        from ..models.promotion_product_ref_dto import PromotionProductRefDto # noqa: PLC0415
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

        is_active = self.is_active

        used_count = self.used_count

        max_uses: int | None | Unset
        if isinstance(self.max_uses, Unset):
            max_uses = UNSET
        else:
            max_uses = self.max_uses

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        is_auto_apply = self.is_auto_apply

        kind: None | str | Unset
        if isinstance(self.kind, Unset):
            kind = UNSET
        else:
            kind = self.kind

        promotion_type: None | str | Unset
        if isinstance(self.promotion_type, Unset):
            promotion_type = UNSET
        else:
            promotion_type = self.promotion_type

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

        benefit: dict[str, Any] | Unset = UNSET
        if not isinstance(self.benefit, Unset):
            benefit = self.benefit.to_dict()

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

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

        schedule_config: None | str | Unset
        if isinstance(self.schedule_config, Unset):
            schedule_config = UNSET
        else:
            schedule_config = self.schedule_config

        products: list[dict[str, Any]] | None | Unset
        if isinstance(self.products, Unset):
            products = UNSET
        elif isinstance(self.products, list):
            products = []
            for products_type_0_item_data in self.products:
                products_type_0_item = products_type_0_item_data.to_dict()
                products.append(products_type_0_item)


        else:
            products = self.products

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

        min_item_qty: int | None | Unset
        if isinstance(self.min_item_qty, Unset):
            min_item_qty = UNSET
        else:
            min_item_qty = self.min_item_qty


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
        if valid_from is not UNSET:
            field_dict["validFrom"] = valid_from
        if valid_to is not UNSET:
            field_dict["validTo"] = valid_to
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if used_count is not UNSET:
            field_dict["usedCount"] = used_count
        if max_uses is not UNSET:
            field_dict["maxUses"] = max_uses
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if is_auto_apply is not UNSET:
            field_dict["isAutoApply"] = is_auto_apply
        if kind is not UNSET:
            field_dict["kind"] = kind
        if promotion_type is not UNSET:
            field_dict["promotionType"] = promotion_type
        if reward_type is not UNSET:
            field_dict["rewardType"] = reward_type
        if reward_value is not UNSET:
            field_dict["rewardValue"] = reward_value
        if benefit is not UNSET:
            field_dict["benefit"] = benefit
        if status is not UNSET:
            field_dict["status"] = status
        if max_discount_amount is not UNSET:
            field_dict["maxDiscountAmount"] = max_discount_amount
        if min_order_amount is not UNSET:
            field_dict["minOrderAmount"] = min_order_amount
        if schedule_config is not UNSET:
            field_dict["scheduleConfig"] = schedule_config
        if products is not UNSET:
            field_dict["products"] = products
        if scope_branch_ids is not UNSET:
            field_dict["scopeBranchIds"] = scope_branch_ids
        if min_item_qty is not UNSET:
            field_dict["minItemQty"] = min_item_qty

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.promotion_list_benefit_dto import PromotionListBenefitDto # noqa: PLC0415
        from ..models.promotion_product_ref_dto import PromotionProductRefDto # noqa: PLC0415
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


        is_active = d.pop("isActive", UNSET)

        used_count = d.pop("usedCount", UNSET)

        def _parse_max_uses(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_uses = _parse_max_uses(d.pop("maxUses", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        is_auto_apply = d.pop("isAutoApply", UNSET)

        def _parse_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        kind = _parse_kind(d.pop("kind", UNSET))


        def _parse_promotion_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        promotion_type = _parse_promotion_type(d.pop("promotionType", UNSET))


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


        _benefit = d.pop("benefit", UNSET)
        benefit: PromotionListBenefitDto | Unset
        if isinstance(_benefit,  Unset):
            benefit = UNSET
        else:
            benefit = PromotionListBenefitDto.from_dict(_benefit)




        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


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


        def _parse_schedule_config(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        schedule_config = _parse_schedule_config(d.pop("scheduleConfig", UNSET))


        def _parse_products(data: object) -> list[PromotionProductRefDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                products_type_0 = []
                _products_type_0 = data
                for products_type_0_item_data in (_products_type_0):
                    products_type_0_item = PromotionProductRefDto.from_dict(products_type_0_item_data)



                    products_type_0.append(products_type_0_item)

                return products_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[PromotionProductRefDto] | None | Unset, data)

        products = _parse_products(d.pop("products", UNSET))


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


        def _parse_min_item_qty(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        min_item_qty = _parse_min_item_qty(d.pop("minItemQty", UNSET))


        promotion_list_dto = cls(
            id=id,
            code=code,
            name=name,
            discount_type=discount_type,
            discount_value=discount_value,
            valid_from=valid_from,
            valid_to=valid_to,
            is_active=is_active,
            used_count=used_count,
            max_uses=max_uses,
            created_at=created_at,
            is_auto_apply=is_auto_apply,
            kind=kind,
            promotion_type=promotion_type,
            reward_type=reward_type,
            reward_value=reward_value,
            benefit=benefit,
            status=status,
            max_discount_amount=max_discount_amount,
            min_order_amount=min_order_amount,
            schedule_config=schedule_config,
            products=products,
            scope_branch_ids=scope_branch_ids,
            min_item_qty=min_item_qty,
        )

        return promotion_list_dto

