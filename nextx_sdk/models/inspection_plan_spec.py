from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.inspection_plan_spec_point import check_inspection_plan_spec_point
from ..models.inspection_plan_spec_point import InspectionPlanSpecPoint
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.inspection_criterion import InspectionCriterion





T = TypeVar("T", bound="InspectionPlanSpec")



@_attrs_define
class InspectionPlanSpec:
    

    name: None | str
    """ Tên """
    criteria: list[InspectionCriterion] | None
    """ Các tiêu chí kiểm """
    point: InspectionPlanSpecPoint | Unset = UNSET
    """ Lúc kiểm: `INCOMING` hàng mua về, `OPERATION` tại công đoạn, `FINISHED_GOODS` thành phẩm, `CUSTOMER_RETURN`
    khách trả, `PERIODIC` định kỳ, `FIRST_PIECE` sản phẩm đầu """
    product_id: None | Unset | UUID = UNSET
    """ Id sản phẩm """
    variant_id: None | Unset | UUID = UNSET
    """ Id biến thể sản phẩm """
    category_name: None | str | Unset = UNSET
    """ Tên danh mục """
    operation_no: int | None | Unset = UNSET
    """ Số thứ tự công đoạn """
    supplier_id: None | Unset | UUID = UNSET
    """ Id nhà cung cấp """
    supplier_name: None | str | Unset = UNSET
    """ Tên nhà cung cấp """
    is_required: bool | Unset = UNSET
    """ Bắt buộc """
    allow_reduced: bool | Unset = UNSET
    """ Cho phép giảm số lần kiểm với nhà cung cấp tốt """
    interval_days: int | None | Unset = UNSET
    """ Số ngày giữa hai lần kiểm định kỳ """
    is_active: bool | Unset = UNSET
    """ Đang dùng """
    note: None | str | Unset = UNSET
    """ Ghi chú """





    def to_dict(self) -> dict[str, Any]:
        from ..models.inspection_criterion import InspectionCriterion # noqa: PLC0415
        name: None | str
        name = self.name

        criteria: list[dict[str, Any]] | None
        if isinstance(self.criteria, list):
            criteria = []
            for criteria_type_0_item_data in self.criteria:
                criteria_type_0_item = criteria_type_0_item_data.to_dict()
                criteria.append(criteria_type_0_item)


        else:
            criteria = self.criteria

        point: str | Unset = UNSET
        if not isinstance(self.point, Unset):
            point = self.point


        product_id: None | str | Unset
        if isinstance(self.product_id, Unset):
            product_id = UNSET
        elif isinstance(self.product_id, UUID):
            product_id = str(self.product_id)
        else:
            product_id = self.product_id

        variant_id: None | str | Unset
        if isinstance(self.variant_id, Unset):
            variant_id = UNSET
        elif isinstance(self.variant_id, UUID):
            variant_id = str(self.variant_id)
        else:
            variant_id = self.variant_id

        category_name: None | str | Unset
        if isinstance(self.category_name, Unset):
            category_name = UNSET
        else:
            category_name = self.category_name

        operation_no: int | None | Unset
        if isinstance(self.operation_no, Unset):
            operation_no = UNSET
        else:
            operation_no = self.operation_no

        supplier_id: None | str | Unset
        if isinstance(self.supplier_id, Unset):
            supplier_id = UNSET
        elif isinstance(self.supplier_id, UUID):
            supplier_id = str(self.supplier_id)
        else:
            supplier_id = self.supplier_id

        supplier_name: None | str | Unset
        if isinstance(self.supplier_name, Unset):
            supplier_name = UNSET
        else:
            supplier_name = self.supplier_name

        is_required = self.is_required

        allow_reduced = self.allow_reduced

        interval_days: int | None | Unset
        if isinstance(self.interval_days, Unset):
            interval_days = UNSET
        else:
            interval_days = self.interval_days

        is_active = self.is_active

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "name": name,
            "criteria": criteria,
        })
        if point is not UNSET:
            field_dict["point"] = point
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if category_name is not UNSET:
            field_dict["categoryName"] = category_name
        if operation_no is not UNSET:
            field_dict["operationNo"] = operation_no
        if supplier_id is not UNSET:
            field_dict["supplierId"] = supplier_id
        if supplier_name is not UNSET:
            field_dict["supplierName"] = supplier_name
        if is_required is not UNSET:
            field_dict["isRequired"] = is_required
        if allow_reduced is not UNSET:
            field_dict["allowReduced"] = allow_reduced
        if interval_days is not UNSET:
            field_dict["intervalDays"] = interval_days
        if is_active is not UNSET:
            field_dict["isActive"] = is_active
        if note is not UNSET:
            field_dict["note"] = note

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.inspection_criterion import InspectionCriterion # noqa: PLC0415
        d = dict(src_dict)
        def _parse_name(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        name = _parse_name(d.pop("name"))


        def _parse_criteria(data: object) -> list[InspectionCriterion] | None:
            if data is None:
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                criteria_type_0 = []
                _criteria_type_0 = data
                for criteria_type_0_item_data in (_criteria_type_0):
                    criteria_type_0_item = InspectionCriterion.from_dict(criteria_type_0_item_data)



                    criteria_type_0.append(criteria_type_0_item)

                return criteria_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[InspectionCriterion] | None, data)

        criteria = _parse_criteria(d.pop("criteria"))


        _point = d.pop("point", UNSET)
        point: InspectionPlanSpecPoint | Unset
        if isinstance(_point,  Unset):
            point = UNSET
        else:
            point = check_inspection_plan_spec_point(_point)




        def _parse_product_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                product_id_type_0 = UUID(data)



                return product_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        product_id = _parse_product_id(d.pop("productId", UNSET))


        def _parse_variant_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                variant_id_type_0 = UUID(data)



                return variant_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        variant_id = _parse_variant_id(d.pop("variantId", UNSET))


        def _parse_category_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        category_name = _parse_category_name(d.pop("categoryName", UNSET))


        def _parse_operation_no(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        operation_no = _parse_operation_no(d.pop("operationNo", UNSET))


        def _parse_supplier_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                supplier_id_type_0 = UUID(data)



                return supplier_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        supplier_id = _parse_supplier_id(d.pop("supplierId", UNSET))


        def _parse_supplier_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        supplier_name = _parse_supplier_name(d.pop("supplierName", UNSET))


        is_required = d.pop("isRequired", UNSET)

        allow_reduced = d.pop("allowReduced", UNSET)

        def _parse_interval_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        interval_days = _parse_interval_days(d.pop("intervalDays", UNSET))


        is_active = d.pop("isActive", UNSET)

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        inspection_plan_spec = cls(
            name=name,
            criteria=criteria,
            point=point,
            product_id=product_id,
            variant_id=variant_id,
            category_name=category_name,
            operation_no=operation_no,
            supplier_id=supplier_id,
            supplier_name=supplier_name,
            is_required=is_required,
            allow_reduced=allow_reduced,
            interval_days=interval_days,
            is_active=is_active,
            note=note,
        )

        return inspection_plan_spec

