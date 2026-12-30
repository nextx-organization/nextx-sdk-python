from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.project_order_dto_kind import check_project_order_dto_kind
from ..models.project_order_dto_kind import ProjectOrderDtoKind
from ..models.project_order_dto_material_state import check_project_order_dto_material_state
from ..models.project_order_dto_material_state import ProjectOrderDtoMaterialState
from ..models.project_order_dto_status import check_project_order_dto_status
from ..models.project_order_dto_status import ProjectOrderDtoStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="ProjectOrderDto")



@_attrs_define
class ProjectOrderDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    variant_id: None | Unset | UUID = UNSET
    """ Id biến thể sản phẩm """
    uom: None | str | Unset = UNSET
    """ Đơn vị tính """
    kind: ProjectOrderDtoKind | Unset = UNSET
    """ Loại lệnh sản xuất """
    status: ProjectOrderDtoStatus | Unset = UNSET
    """ Trạng thái """
    planned_qty: float | Unset = UNSET
    """ Số lượng kế hoạch """
    produced_qty: float | Unset = UNSET
    """ Số đã làm """
    progress_pct: float | Unset = UNSET
    """ Tiến độ, % """
    due_at: datetime.datetime | None | Unset = UNSET
    """ Hạn hoàn thành """
    parent_order_id: None | Unset | UUID = UNSET
    """ Id lệnh cha """
    subcontractor_id: None | Unset | UUID = UNSET
    """ Id bên nhận gia công """
    material_state: ProjectOrderDtoMaterialState | Unset = UNSET
    """ Tình trạng vật tư: `READY` đủ, `EXPECTED` sắp về, `LATE` về trễ, `SHORT` thiếu, `UNCHECKED` chưa kiểm """
    material_expected_date: datetime.date | None | Unset = UNSET
    """ Ngày dự kiến đủ vật tư """
    configuration_label: None | str | Unset = UNSET
    """ Tên cấu hình sản phẩm """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        product_id: str | Unset = UNSET
        if not isinstance(self.product_id, Unset):
            product_id = str(self.product_id)

        variant_id: None | str | Unset
        if isinstance(self.variant_id, Unset):
            variant_id = UNSET
        elif isinstance(self.variant_id, UUID):
            variant_id = str(self.variant_id)
        else:
            variant_id = self.variant_id

        uom: None | str | Unset
        if isinstance(self.uom, Unset):
            uom = UNSET
        else:
            uom = self.uom

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind


        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        planned_qty = self.planned_qty

        produced_qty = self.produced_qty

        progress_pct = self.progress_pct

        due_at: None | str | Unset
        if isinstance(self.due_at, Unset):
            due_at = UNSET
        elif isinstance(self.due_at, datetime.datetime):
            due_at = self.due_at.isoformat()
        else:
            due_at = self.due_at

        parent_order_id: None | str | Unset
        if isinstance(self.parent_order_id, Unset):
            parent_order_id = UNSET
        elif isinstance(self.parent_order_id, UUID):
            parent_order_id = str(self.parent_order_id)
        else:
            parent_order_id = self.parent_order_id

        subcontractor_id: None | str | Unset
        if isinstance(self.subcontractor_id, Unset):
            subcontractor_id = UNSET
        elif isinstance(self.subcontractor_id, UUID):
            subcontractor_id = str(self.subcontractor_id)
        else:
            subcontractor_id = self.subcontractor_id

        material_state: str | Unset = UNSET
        if not isinstance(self.material_state, Unset):
            material_state = self.material_state


        material_expected_date: None | str | Unset
        if isinstance(self.material_expected_date, Unset):
            material_expected_date = UNSET
        elif isinstance(self.material_expected_date, datetime.date):
            material_expected_date = self.material_expected_date.isoformat()
        else:
            material_expected_date = self.material_expected_date

        configuration_label: None | str | Unset
        if isinstance(self.configuration_label, Unset):
            configuration_label = UNSET
        else:
            configuration_label = self.configuration_label


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if uom is not UNSET:
            field_dict["uom"] = uom
        if kind is not UNSET:
            field_dict["kind"] = kind
        if status is not UNSET:
            field_dict["status"] = status
        if planned_qty is not UNSET:
            field_dict["plannedQty"] = planned_qty
        if produced_qty is not UNSET:
            field_dict["producedQty"] = produced_qty
        if progress_pct is not UNSET:
            field_dict["progressPct"] = progress_pct
        if due_at is not UNSET:
            field_dict["dueAt"] = due_at
        if parent_order_id is not UNSET:
            field_dict["parentOrderId"] = parent_order_id
        if subcontractor_id is not UNSET:
            field_dict["subcontractorId"] = subcontractor_id
        if material_state is not UNSET:
            field_dict["materialState"] = material_state
        if material_expected_date is not UNSET:
            field_dict["materialExpectedDate"] = material_expected_date
        if configuration_label is not UNSET:
            field_dict["configurationLabel"] = configuration_label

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




        def _parse_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        code = _parse_code(d.pop("code", UNSET))


        _product_id = d.pop("productId", UNSET)
        product_id: UUID | Unset
        if isinstance(_product_id,  Unset):
            product_id = UNSET
        else:
            product_id = UUID(_product_id)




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


        def _parse_uom(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        uom = _parse_uom(d.pop("uom", UNSET))


        _kind = d.pop("kind", UNSET)
        kind: ProjectOrderDtoKind | Unset
        if isinstance(_kind,  Unset):
            kind = UNSET
        else:
            kind = check_project_order_dto_kind(_kind)




        _status = d.pop("status", UNSET)
        status: ProjectOrderDtoStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_project_order_dto_status(_status)




        planned_qty = d.pop("plannedQty", UNSET)

        produced_qty = d.pop("producedQty", UNSET)

        progress_pct = d.pop("progressPct", UNSET)

        def _parse_due_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                due_at_type_0 = datetime.datetime.fromisoformat(data)



                return due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        due_at = _parse_due_at(d.pop("dueAt", UNSET))


        def _parse_parent_order_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                parent_order_id_type_0 = UUID(data)



                return parent_order_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        parent_order_id = _parse_parent_order_id(d.pop("parentOrderId", UNSET))


        def _parse_subcontractor_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                subcontractor_id_type_0 = UUID(data)



                return subcontractor_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        subcontractor_id = _parse_subcontractor_id(d.pop("subcontractorId", UNSET))


        _material_state = d.pop("materialState", UNSET)
        material_state: ProjectOrderDtoMaterialState | Unset
        if isinstance(_material_state,  Unset):
            material_state = UNSET
        else:
            material_state = check_project_order_dto_material_state(_material_state)




        def _parse_material_expected_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                material_expected_date_type_0 = datetime.date.fromisoformat(data)



                return material_expected_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        material_expected_date = _parse_material_expected_date(d.pop("materialExpectedDate", UNSET))


        def _parse_configuration_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        configuration_label = _parse_configuration_label(d.pop("configurationLabel", UNSET))


        project_order_dto = cls(
            id=id,
            code=code,
            product_id=product_id,
            variant_id=variant_id,
            uom=uom,
            kind=kind,
            status=status,
            planned_qty=planned_qty,
            produced_qty=produced_qty,
            progress_pct=progress_pct,
            due_at=due_at,
            parent_order_id=parent_order_id,
            subcontractor_id=subcontractor_id,
            material_state=material_state,
            material_expected_date=material_expected_date,
            configuration_label=configuration_label,
        )

        return project_order_dto

