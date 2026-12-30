from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.bom_line_input_basis import BomLineInputBasis
from ..models.bom_line_input_basis import check_bom_line_input_basis
from ..models.bom_line_input_explode_mode import BomLineInputExplodeMode
from ..models.bom_line_input_explode_mode import check_bom_line_input_explode_mode
from ..models.bom_line_input_kind import BomLineInputKind
from ..models.bom_line_input_kind import check_bom_line_input_kind
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="BomLineInput")



@_attrs_define
class BomLineInput:
    

    component_product_id: UUID
    """ Id sản phẩm thành phần """
    qty: float
    """ Số lượng """
    uom_code: None | str
    """ Mã đơn vị tính """
    component_variant_id: None | Unset | UUID = UNSET
    """ Id biến thể thành phần """
    conversion_to_base: float | None | Unset = UNSET
    """ Một đơn vị này bằng bao nhiêu đơn vị cơ bản """
    scrap_pct: float | None | Unset = UNSET
    """ Tỷ lệ hao hụt, % """
    is_semi_finished: bool | Unset = UNSET
    """ Là bán thành phẩm """
    child_bom_id: None | Unset | UUID = UNSET
    """ Id định mức con """
    explode_mode: BomLineInputExplodeMode | Unset = UNSET
    """ Cách bung định mức con: `PHANTOM` gộp vào lệnh, `CHILD_ORDER` tạo lệnh con """
    issue_warehouse_id: None | Unset | UUID = UNSET
    """ Id kho xuất """
    operation_no: int | None | Unset = UNSET
    """ Số thứ tự công đoạn """
    substitute_group: None | str | Unset = UNSET
    """ Nhóm thay thế """
    phase: int | None | Unset = UNSET
    """ Giai đoạn """
    basis: BomLineInputBasis | Unset = UNSET
    """ Cách tính định mức: `FIXED` cố định, `PERCENT` theo tỷ lệ, `FILL` bù cho đủ """
    percent: float | None | Unset = UNSET
    """ Tỷ lệ, % """
    adjust_by: None | str | Unset = UNSET
    """ Tên đặc tính lô dùng để tăng giảm lượng nguyên liệu """
    standard_value: float | None | Unset = UNSET
    """ Giá trị chuẩn của đặc tính lô ở `adjustBy` """
    volume_factor: float | None | Unset = UNSET
    """ Một đơn vị tồn kho chiếm bao nhiêu đơn vị của mẻ """
    kind: BomLineInputKind | Unset = UNSET
    """ Loại """





    def to_dict(self) -> dict[str, Any]:
        component_product_id = str(self.component_product_id)

        qty = self.qty

        uom_code: None | str
        uom_code = self.uom_code

        component_variant_id: None | str | Unset
        if isinstance(self.component_variant_id, Unset):
            component_variant_id = UNSET
        elif isinstance(self.component_variant_id, UUID):
            component_variant_id = str(self.component_variant_id)
        else:
            component_variant_id = self.component_variant_id

        conversion_to_base: float | None | Unset
        if isinstance(self.conversion_to_base, Unset):
            conversion_to_base = UNSET
        else:
            conversion_to_base = self.conversion_to_base

        scrap_pct: float | None | Unset
        if isinstance(self.scrap_pct, Unset):
            scrap_pct = UNSET
        else:
            scrap_pct = self.scrap_pct

        is_semi_finished = self.is_semi_finished

        child_bom_id: None | str | Unset
        if isinstance(self.child_bom_id, Unset):
            child_bom_id = UNSET
        elif isinstance(self.child_bom_id, UUID):
            child_bom_id = str(self.child_bom_id)
        else:
            child_bom_id = self.child_bom_id

        explode_mode: str | Unset = UNSET
        if not isinstance(self.explode_mode, Unset):
            explode_mode = self.explode_mode


        issue_warehouse_id: None | str | Unset
        if isinstance(self.issue_warehouse_id, Unset):
            issue_warehouse_id = UNSET
        elif isinstance(self.issue_warehouse_id, UUID):
            issue_warehouse_id = str(self.issue_warehouse_id)
        else:
            issue_warehouse_id = self.issue_warehouse_id

        operation_no: int | None | Unset
        if isinstance(self.operation_no, Unset):
            operation_no = UNSET
        else:
            operation_no = self.operation_no

        substitute_group: None | str | Unset
        if isinstance(self.substitute_group, Unset):
            substitute_group = UNSET
        else:
            substitute_group = self.substitute_group

        phase: int | None | Unset
        if isinstance(self.phase, Unset):
            phase = UNSET
        else:
            phase = self.phase

        basis: str | Unset = UNSET
        if not isinstance(self.basis, Unset):
            basis = self.basis


        percent: float | None | Unset
        if isinstance(self.percent, Unset):
            percent = UNSET
        else:
            percent = self.percent

        adjust_by: None | str | Unset
        if isinstance(self.adjust_by, Unset):
            adjust_by = UNSET
        else:
            adjust_by = self.adjust_by

        standard_value: float | None | Unset
        if isinstance(self.standard_value, Unset):
            standard_value = UNSET
        else:
            standard_value = self.standard_value

        volume_factor: float | None | Unset
        if isinstance(self.volume_factor, Unset):
            volume_factor = UNSET
        else:
            volume_factor = self.volume_factor

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind



        field_dict: dict[str, Any] = {}

        field_dict.update({
            "componentProductId": component_product_id,
            "qty": qty,
            "uomCode": uom_code,
        })
        if component_variant_id is not UNSET:
            field_dict["componentVariantId"] = component_variant_id
        if conversion_to_base is not UNSET:
            field_dict["conversionToBase"] = conversion_to_base
        if scrap_pct is not UNSET:
            field_dict["scrapPct"] = scrap_pct
        if is_semi_finished is not UNSET:
            field_dict["isSemiFinished"] = is_semi_finished
        if child_bom_id is not UNSET:
            field_dict["childBomId"] = child_bom_id
        if explode_mode is not UNSET:
            field_dict["explodeMode"] = explode_mode
        if issue_warehouse_id is not UNSET:
            field_dict["issueWarehouseId"] = issue_warehouse_id
        if operation_no is not UNSET:
            field_dict["operationNo"] = operation_no
        if substitute_group is not UNSET:
            field_dict["substituteGroup"] = substitute_group
        if phase is not UNSET:
            field_dict["phase"] = phase
        if basis is not UNSET:
            field_dict["basis"] = basis
        if percent is not UNSET:
            field_dict["percent"] = percent
        if adjust_by is not UNSET:
            field_dict["adjustBy"] = adjust_by
        if standard_value is not UNSET:
            field_dict["standardValue"] = standard_value
        if volume_factor is not UNSET:
            field_dict["volumeFactor"] = volume_factor
        if kind is not UNSET:
            field_dict["kind"] = kind

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        component_product_id = UUID(d.pop("componentProductId"))




        qty = d.pop("qty")

        def _parse_uom_code(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        uom_code = _parse_uom_code(d.pop("uomCode"))


        def _parse_component_variant_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                component_variant_id_type_0 = UUID(data)



                return component_variant_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        component_variant_id = _parse_component_variant_id(d.pop("componentVariantId", UNSET))


        def _parse_conversion_to_base(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        conversion_to_base = _parse_conversion_to_base(d.pop("conversionToBase", UNSET))


        def _parse_scrap_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        scrap_pct = _parse_scrap_pct(d.pop("scrapPct", UNSET))


        is_semi_finished = d.pop("isSemiFinished", UNSET)

        def _parse_child_bom_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                child_bom_id_type_0 = UUID(data)



                return child_bom_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        child_bom_id = _parse_child_bom_id(d.pop("childBomId", UNSET))


        _explode_mode = d.pop("explodeMode", UNSET)
        explode_mode: BomLineInputExplodeMode | Unset
        if isinstance(_explode_mode,  Unset):
            explode_mode = UNSET
        else:
            explode_mode = check_bom_line_input_explode_mode(_explode_mode)




        def _parse_issue_warehouse_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                issue_warehouse_id_type_0 = UUID(data)



                return issue_warehouse_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        issue_warehouse_id = _parse_issue_warehouse_id(d.pop("issueWarehouseId", UNSET))


        def _parse_operation_no(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        operation_no = _parse_operation_no(d.pop("operationNo", UNSET))


        def _parse_substitute_group(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        substitute_group = _parse_substitute_group(d.pop("substituteGroup", UNSET))


        def _parse_phase(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        phase = _parse_phase(d.pop("phase", UNSET))


        _basis = d.pop("basis", UNSET)
        basis: BomLineInputBasis | Unset
        if isinstance(_basis,  Unset):
            basis = UNSET
        else:
            basis = check_bom_line_input_basis(_basis)




        def _parse_percent(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        percent = _parse_percent(d.pop("percent", UNSET))


        def _parse_adjust_by(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        adjust_by = _parse_adjust_by(d.pop("adjustBy", UNSET))


        def _parse_standard_value(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        standard_value = _parse_standard_value(d.pop("standardValue", UNSET))


        def _parse_volume_factor(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        volume_factor = _parse_volume_factor(d.pop("volumeFactor", UNSET))


        _kind = d.pop("kind", UNSET)
        kind: BomLineInputKind | Unset
        if isinstance(_kind,  Unset):
            kind = UNSET
        else:
            kind = check_bom_line_input_kind(_kind)




        bom_line_input = cls(
            component_product_id=component_product_id,
            qty=qty,
            uom_code=uom_code,
            component_variant_id=component_variant_id,
            conversion_to_base=conversion_to_base,
            scrap_pct=scrap_pct,
            is_semi_finished=is_semi_finished,
            child_bom_id=child_bom_id,
            explode_mode=explode_mode,
            issue_warehouse_id=issue_warehouse_id,
            operation_no=operation_no,
            substitute_group=substitute_group,
            phase=phase,
            basis=basis,
            percent=percent,
            adjust_by=adjust_by,
            standard_value=standard_value,
            volume_factor=volume_factor,
            kind=kind,
        )

        return bom_line_input

