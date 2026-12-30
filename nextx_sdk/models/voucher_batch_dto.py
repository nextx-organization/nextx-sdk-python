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






T = TypeVar("T", bound="VoucherBatchDto")



@_attrs_define
class VoucherBatchDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    name: None | str | Unset = UNSET
    """ Tên """
    denomination: float | Unset = UNSET
    """ Mệnh giá, VND """
    validity_type: None | str | Unset = UNSET
    """ Cách tính hạn dùng: `DATE_RANGE` theo khoảng ngày, `DAYS_FROM_ISSUE` theo số ngày từ lúc phát """
    valid_from: datetime.datetime | None | Unset = UNSET
    """ Hiệu lực từ """
    valid_to: datetime.datetime | None | Unset = UNSET
    """ Hiệu lực đến """
    validity_days: int | None | Unset = UNSET
    """ Số ngày dùng được từ lúc phát """
    status: None | str | Unset = UNSET
    """ Trạng thái """
    min_purchase_amount: float | None | Unset = UNSET
    """ Đơn tối thiểu, VND """
    allow_multiple_per_invoice: bool | Unset = UNSET
    """ Cho dùng nhiều phiếu trên một hoá đơn """
    allow_with_promotions: bool | Unset = UNSET
    """ Dùng chung được với khuyến mãi """
    allow_with_points: bool | Unset = UNSET
    """ Dùng chung được với điểm """
    allow_returns: bool | Unset = UNSET
    """ Cho trả hàng khi đã dùng phiếu """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    total_codes: int | Unset = UNSET
    """ Tổng số mã """
    issued_codes: int | Unset = UNSET
    """ Số mã đã phát """
    redeemed_codes: int | Unset = UNSET
    """ Số mã đã dùng """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    available_codes: int | Unset = UNSET
    """ Số mã còn phát được """
    effect: None | str | Unset = UNSET
    """ Tác dụng của phiếu """
    discount_kind: None | str | Unset = UNSET
    """ Kiểu giảm """
    discount_value: float | None | Unset = UNSET
    """ Mức giảm, hiểu theo `discountKind` """
    max_discount_amount: float | None | Unset = UNSET
    """ Giảm tối đa, VND """
    code_mode: None | str | Unset = UNSET
    """ Kiểu mã: `SINGLE_USE` mỗi phiếu một mã, `SHARED` mã dùng chung """
    usage_limit: int | None | Unset = UNSET
    """ Số lần dùng tối đa """
    max_uses_per_customer: int | None | Unset = UNSET
    """ Số lượt dùng tối đa mỗi khách """
    applicable_product_ids: list[UUID] | None | Unset = UNSET
    """ Id sản phẩm áp dụng """
    applicable_category_ids: list[UUID] | None | Unset = UNSET
    """ Id nhóm hàng áp dụng, `null` là mọi nhóm """
    excluded_product_ids: list[UUID] | None | Unset = UNSET
    """ Id sản phẩm không áp dụng """
    customer_group_ids: list[UUID] | None | Unset = UNSET
    """ Id nhóm khách áp dụng """
    branch_ids: list[UUID] | None | Unset = UNSET
    """ Id các chi nhánh """
    total_uses: int | Unset = UNSET
    """ Tổng số lượt dùng """
    shared_code: None | str | Unset = UNSET
    """ Mã dùng chung của đợt, `null` khi mỗi phiếu một mã """
    discount_given: float | Unset = UNSET
    """ Tổng tiền đã giảm, VND """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        denomination = self.denomination

        validity_type: None | str | Unset
        if isinstance(self.validity_type, Unset):
            validity_type = UNSET
        else:
            validity_type = self.validity_type

        valid_from: None | str | Unset
        if isinstance(self.valid_from, Unset):
            valid_from = UNSET
        elif isinstance(self.valid_from, datetime.datetime):
            valid_from = self.valid_from.isoformat()
        else:
            valid_from = self.valid_from

        valid_to: None | str | Unset
        if isinstance(self.valid_to, Unset):
            valid_to = UNSET
        elif isinstance(self.valid_to, datetime.datetime):
            valid_to = self.valid_to.isoformat()
        else:
            valid_to = self.valid_to

        validity_days: int | None | Unset
        if isinstance(self.validity_days, Unset):
            validity_days = UNSET
        else:
            validity_days = self.validity_days

        status: None | str | Unset
        if isinstance(self.status, Unset):
            status = UNSET
        else:
            status = self.status

        min_purchase_amount: float | None | Unset
        if isinstance(self.min_purchase_amount, Unset):
            min_purchase_amount = UNSET
        else:
            min_purchase_amount = self.min_purchase_amount

        allow_multiple_per_invoice = self.allow_multiple_per_invoice

        allow_with_promotions = self.allow_with_promotions

        allow_with_points = self.allow_with_points

        allow_returns = self.allow_returns

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        total_codes = self.total_codes

        issued_codes = self.issued_codes

        redeemed_codes = self.redeemed_codes

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        available_codes = self.available_codes

        effect: None | str | Unset
        if isinstance(self.effect, Unset):
            effect = UNSET
        else:
            effect = self.effect

        discount_kind: None | str | Unset
        if isinstance(self.discount_kind, Unset):
            discount_kind = UNSET
        else:
            discount_kind = self.discount_kind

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

        code_mode: None | str | Unset
        if isinstance(self.code_mode, Unset):
            code_mode = UNSET
        else:
            code_mode = self.code_mode

        usage_limit: int | None | Unset
        if isinstance(self.usage_limit, Unset):
            usage_limit = UNSET
        else:
            usage_limit = self.usage_limit

        max_uses_per_customer: int | None | Unset
        if isinstance(self.max_uses_per_customer, Unset):
            max_uses_per_customer = UNSET
        else:
            max_uses_per_customer = self.max_uses_per_customer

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

        excluded_product_ids: list[str] | None | Unset
        if isinstance(self.excluded_product_ids, Unset):
            excluded_product_ids = UNSET
        elif isinstance(self.excluded_product_ids, list):
            excluded_product_ids = []
            for excluded_product_ids_type_0_item_data in self.excluded_product_ids:
                excluded_product_ids_type_0_item = str(excluded_product_ids_type_0_item_data)
                excluded_product_ids.append(excluded_product_ids_type_0_item)


        else:
            excluded_product_ids = self.excluded_product_ids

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

        total_uses = self.total_uses

        shared_code: None | str | Unset
        if isinstance(self.shared_code, Unset):
            shared_code = UNSET
        else:
            shared_code = self.shared_code

        discount_given = self.discount_given


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if denomination is not UNSET:
            field_dict["denomination"] = denomination
        if validity_type is not UNSET:
            field_dict["validityType"] = validity_type
        if valid_from is not UNSET:
            field_dict["validFrom"] = valid_from
        if valid_to is not UNSET:
            field_dict["validTo"] = valid_to
        if validity_days is not UNSET:
            field_dict["validityDays"] = validity_days
        if status is not UNSET:
            field_dict["status"] = status
        if min_purchase_amount is not UNSET:
            field_dict["minPurchaseAmount"] = min_purchase_amount
        if allow_multiple_per_invoice is not UNSET:
            field_dict["allowMultiplePerInvoice"] = allow_multiple_per_invoice
        if allow_with_promotions is not UNSET:
            field_dict["allowWithPromotions"] = allow_with_promotions
        if allow_with_points is not UNSET:
            field_dict["allowWithPoints"] = allow_with_points
        if allow_returns is not UNSET:
            field_dict["allowReturns"] = allow_returns
        if notes is not UNSET:
            field_dict["notes"] = notes
        if total_codes is not UNSET:
            field_dict["totalCodes"] = total_codes
        if issued_codes is not UNSET:
            field_dict["issuedCodes"] = issued_codes
        if redeemed_codes is not UNSET:
            field_dict["redeemedCodes"] = redeemed_codes
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if available_codes is not UNSET:
            field_dict["availableCodes"] = available_codes
        if effect is not UNSET:
            field_dict["effect"] = effect
        if discount_kind is not UNSET:
            field_dict["discountKind"] = discount_kind
        if discount_value is not UNSET:
            field_dict["discountValue"] = discount_value
        if max_discount_amount is not UNSET:
            field_dict["maxDiscountAmount"] = max_discount_amount
        if code_mode is not UNSET:
            field_dict["codeMode"] = code_mode
        if usage_limit is not UNSET:
            field_dict["usageLimit"] = usage_limit
        if max_uses_per_customer is not UNSET:
            field_dict["maxUsesPerCustomer"] = max_uses_per_customer
        if applicable_product_ids is not UNSET:
            field_dict["applicableProductIds"] = applicable_product_ids
        if applicable_category_ids is not UNSET:
            field_dict["applicableCategoryIds"] = applicable_category_ids
        if excluded_product_ids is not UNSET:
            field_dict["excludedProductIds"] = excluded_product_ids
        if customer_group_ids is not UNSET:
            field_dict["customerGroupIds"] = customer_group_ids
        if branch_ids is not UNSET:
            field_dict["branchIds"] = branch_ids
        if total_uses is not UNSET:
            field_dict["totalUses"] = total_uses
        if shared_code is not UNSET:
            field_dict["sharedCode"] = shared_code
        if discount_given is not UNSET:
            field_dict["discountGiven"] = discount_given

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




        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))


        denomination = d.pop("denomination", UNSET)

        def _parse_validity_type(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        validity_type = _parse_validity_type(d.pop("validityType", UNSET))


        def _parse_valid_from(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                valid_from_type_0 = datetime.datetime.fromisoformat(data)



                return valid_from_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        valid_from = _parse_valid_from(d.pop("validFrom", UNSET))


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


        def _parse_validity_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        validity_days = _parse_validity_days(d.pop("validityDays", UNSET))


        def _parse_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status = _parse_status(d.pop("status", UNSET))


        def _parse_min_purchase_amount(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        min_purchase_amount = _parse_min_purchase_amount(d.pop("minPurchaseAmount", UNSET))


        allow_multiple_per_invoice = d.pop("allowMultiplePerInvoice", UNSET)

        allow_with_promotions = d.pop("allowWithPromotions", UNSET)

        allow_with_points = d.pop("allowWithPoints", UNSET)

        allow_returns = d.pop("allowReturns", UNSET)

        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        total_codes = d.pop("totalCodes", UNSET)

        issued_codes = d.pop("issuedCodes", UNSET)

        redeemed_codes = d.pop("redeemedCodes", UNSET)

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




        available_codes = d.pop("availableCodes", UNSET)

        def _parse_effect(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        effect = _parse_effect(d.pop("effect", UNSET))


        def _parse_discount_kind(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        discount_kind = _parse_discount_kind(d.pop("discountKind", UNSET))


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


        def _parse_code_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code_mode = _parse_code_mode(d.pop("codeMode", UNSET))


        def _parse_usage_limit(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        usage_limit = _parse_usage_limit(d.pop("usageLimit", UNSET))


        def _parse_max_uses_per_customer(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        max_uses_per_customer = _parse_max_uses_per_customer(d.pop("maxUsesPerCustomer", UNSET))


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


        def _parse_excluded_product_ids(data: object) -> list[UUID] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                excluded_product_ids_type_0 = []
                _excluded_product_ids_type_0 = data
                for excluded_product_ids_type_0_item_data in (_excluded_product_ids_type_0):
                    excluded_product_ids_type_0_item = UUID(excluded_product_ids_type_0_item_data)



                    excluded_product_ids_type_0.append(excluded_product_ids_type_0_item)

                return excluded_product_ids_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[UUID] | None | Unset, data)

        excluded_product_ids = _parse_excluded_product_ids(d.pop("excludedProductIds", UNSET))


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


        total_uses = d.pop("totalUses", UNSET)

        def _parse_shared_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shared_code = _parse_shared_code(d.pop("sharedCode", UNSET))


        discount_given = d.pop("discountGiven", UNSET)

        voucher_batch_dto = cls(
            id=id,
            name=name,
            denomination=denomination,
            validity_type=validity_type,
            valid_from=valid_from,
            valid_to=valid_to,
            validity_days=validity_days,
            status=status,
            min_purchase_amount=min_purchase_amount,
            allow_multiple_per_invoice=allow_multiple_per_invoice,
            allow_with_promotions=allow_with_promotions,
            allow_with_points=allow_with_points,
            allow_returns=allow_returns,
            notes=notes,
            total_codes=total_codes,
            issued_codes=issued_codes,
            redeemed_codes=redeemed_codes,
            created_at=created_at,
            updated_at=updated_at,
            available_codes=available_codes,
            effect=effect,
            discount_kind=discount_kind,
            discount_value=discount_value,
            max_discount_amount=max_discount_amount,
            code_mode=code_mode,
            usage_limit=usage_limit,
            max_uses_per_customer=max_uses_per_customer,
            applicable_product_ids=applicable_product_ids,
            applicable_category_ids=applicable_category_ids,
            excluded_product_ids=excluded_product_ids,
            customer_group_ids=customer_group_ids,
            branch_ids=branch_ids,
            total_uses=total_uses,
            shared_code=shared_code,
            discount_given=discount_given,
        )

        return voucher_batch_dto

