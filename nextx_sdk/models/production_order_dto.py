from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.production_order_dto_blocked_type_0_item import check_production_order_dto_blocked_type_0_item
from ..models.production_order_dto_blocked_type_0_item import ProductionOrderDtoBlockedType0Item
from ..models.production_order_dto_kind import check_production_order_dto_kind
from ..models.production_order_dto_kind import ProductionOrderDtoKind
from ..models.production_order_dto_material_state import check_production_order_dto_material_state
from ..models.production_order_dto_material_state import ProductionOrderDtoMaterialState
from ..models.production_order_dto_origin_link import check_production_order_dto_origin_link
from ..models.production_order_dto_origin_link import ProductionOrderDtoOriginLink
from ..models.production_order_dto_priority import check_production_order_dto_priority
from ..models.production_order_dto_priority import ProductionOrderDtoPriority
from ..models.production_order_dto_source import check_production_order_dto_source
from ..models.production_order_dto_source import ProductionOrderDtoSource
from ..models.production_order_dto_status import check_production_order_dto_status
from ..models.production_order_dto_status import ProductionOrderDtoStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.material_shortage import MaterialShortage
  from ..models.production_order_material_dto import ProductionOrderMaterialDto





T = TypeVar("T", bound="ProductionOrderDto")



@_attrs_define
class ProductionOrderDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    variant_id: None | Unset | UUID = UNSET
    """ Id biến thể sản phẩm """
    bom_id: UUID | Unset = UNSET
    """ Id định mức """
    bom_version: int | Unset = UNSET
    """ Phiên bản định mức """
    planned_qty: float | Unset = UNSET
    """ Số lượng kế hoạch """
    uom: None | str | Unset = UNSET
    """ Đơn vị tính """
    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    workcenter_id: None | Unset | UUID = UNSET
    """ Id tổ sản xuất """
    rm_wh: None | Unset | UUID = UNSET
    wip_wh: None | Unset | UUID = UNSET
    fg_wh: None | Unset | UUID = UNSET
    start_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm bắt đầu """
    due_at: datetime.datetime | None | Unset = UNSET
    """ Hạn hoàn thành """
    priority: ProductionOrderDtoPriority | Unset = UNSET
    """ Mức ưu tiên """
    source: ProductionOrderDtoSource | Unset = UNSET
    """ Nguồn """
    source_ref: None | str | Unset = UNSET
    """ Mã tham chiếu của nguồn """
    parent_order_id: None | Unset | UUID = UNSET
    """ Id lệnh cha """
    backorder_of_id: None | Unset | UUID = UNSET
    """ Id lệnh gốc của phần thiếu """
    status: ProductionOrderDtoStatus | Unset = UNSET
    """ Trạng thái """
    material_state: ProductionOrderDtoMaterialState | Unset = UNSET
    """ Tình trạng vật tư: `READY` đủ, `EXPECTED` sắp về, `LATE` về trễ, `SHORT` thiếu, `UNCHECKED` chưa kiểm """
    produced_qty: float | Unset = UNSET
    """ Số đã làm """
    scrap_qty: float | Unset = UNSET
    """ Số hỏng """
    wip_qty_at_period_end: float | None | Unset = UNSET
    """ Số dở dang cuối kỳ """
    wip_pct: float | None | Unset = UNSET
    """ Mức hoàn thành phần dở dang, % """
    released_at: datetime.datetime | None | Unset = UNSET
    """ Phát lệnh lúc """
    released_by: None | Unset | UUID = UNSET
    """ Id người phát lệnh """
    closed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm đóng """
    closed_by: None | Unset | UUID = UNSET
    """ Id người đóng """
    close_reason: None | str | Unset = UNSET
    """ Lý do đóng """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    materials: list[ProductionOrderMaterialDto] | None | Unset = UNSET
    """ Các vật tư """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    updated_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cập nhật gần nhất """
    reported_good_qty: float | Unset = UNSET
    """ Số đạt đã báo """
    downgrade_qty: float | Unset = UNSET
    """ Số hạ loại """
    material_expected_date: datetime.date | None | Unset = UNSET
    """ Ngày dự kiến đủ vật tư """
    material_checked_at: datetime.datetime | None | Unset = UNSET
    """ Kiểm vật tư lúc """
    reserve_materials: bool | Unset = UNSET
    """ Có giữ vật tư """
    reservation_pending: bool | Unset = UNSET
    """ Đang chờ giữ vật tư """
    reservation_error: None | str | Unset = UNSET
    """ Lỗi giữ vật tư """
    warnings: list[str] | None | Unset = UNSET
    """ Các cảnh báo """
    shortages: list[MaterialShortage] | None | Unset = UNSET
    """ Các vật tư thiếu """
    kind: ProductionOrderDtoKind | Unset = UNSET
    """ Loại """
    origin_link: ProductionOrderDtoOriginLink | Unset = UNSET
    """ Sinh ra từ: `SPLIT` tách lệnh, `REWORK` làm lại """
    origin_order_id: None | Unset | UUID = UNSET
    """ Id lệnh gốc """
    origin_operation_no: int | None | Unset = UNSET
    origin_reason: None | str | Unset = UNSET
    """ Lý do tách hoặc làm lại """
    merged_into_id: None | Unset | UUID = UNSET
    """ Id lệnh đã gộp vào """
    rework_out_qty: float | Unset = UNSET
    """ Số chuyển đi làm lại """
    plan_scrap_pct: float | Unset = UNSET
    """ Hao hụt theo kế hoạch, % """
    expected_good_qty: float | None | Unset = UNSET
    """ Số đạt dự kiến """
    subcontractor_id: None | Unset | UUID = UNSET
    """ Id bên nhận gia công """
    service_unit_price: float | None | Unset = UNSET
    """ Đơn giá gia công, VND """
    allowed_loss_pct: float | Unset = UNSET
    """ Hao hụt cho phép, % """
    bom_alternative: None | str | Unset = UNSET
    """ Phương án định mức """
    configuration_id: None | Unset | UUID = UNSET
    """ Id cấu hình sản phẩm """
    project_id: None | Unset | UUID = UNSET
    """ Id dự án """
    project_item_id: None | Unset | UUID = UNSET
    """ Id hạng mục dự án """
    status_tag_id: None | Unset | UUID = UNSET
    """ Id nhãn trạng thái """
    status_tag_name: None | str | Unset = UNSET
    """ Tên nhãn trạng thái """
    blocked: list[ProductionOrderDtoBlockedType0Item] | None | Unset = UNSET
    is_locked: bool | Unset = UNSET
    """ Đã khoá """
    lock_reason: None | str | Unset = UNSET
    """ Lý do khoá """
    locked_at: datetime.datetime | None | Unset = UNSET
    """ Khoá lúc """
    locked_by: None | Unset | UUID = UNSET
    """ Id người khoá """
    production_version_id: None | Unset | UUID = UNSET
    """ Id phiên bản sản xuất """
    production_version_code: None | str | Unset = UNSET
    """ Mã phiên bản sản xuất """
    backorder_left_qty: float | None | Unset = UNSET
    """ Số còn thiếu """
    configuration_label: None | str | Unset = UNSET
    """ Tên cấu hình sản phẩm """





    def to_dict(self) -> dict[str, Any]:
        from ..models.material_shortage import MaterialShortage # noqa: PLC0415
        from ..models.production_order_material_dto import ProductionOrderMaterialDto # noqa: PLC0415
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

        bom_id: str | Unset = UNSET
        if not isinstance(self.bom_id, Unset):
            bom_id = str(self.bom_id)

        bom_version = self.bom_version

        planned_qty = self.planned_qty

        uom: None | str | Unset
        if isinstance(self.uom, Unset):
            uom = UNSET
        else:
            uom = self.uom

        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        workcenter_id: None | str | Unset
        if isinstance(self.workcenter_id, Unset):
            workcenter_id = UNSET
        elif isinstance(self.workcenter_id, UUID):
            workcenter_id = str(self.workcenter_id)
        else:
            workcenter_id = self.workcenter_id

        rm_wh: None | str | Unset
        if isinstance(self.rm_wh, Unset):
            rm_wh = UNSET
        elif isinstance(self.rm_wh, UUID):
            rm_wh = str(self.rm_wh)
        else:
            rm_wh = self.rm_wh

        wip_wh: None | str | Unset
        if isinstance(self.wip_wh, Unset):
            wip_wh = UNSET
        elif isinstance(self.wip_wh, UUID):
            wip_wh = str(self.wip_wh)
        else:
            wip_wh = self.wip_wh

        fg_wh: None | str | Unset
        if isinstance(self.fg_wh, Unset):
            fg_wh = UNSET
        elif isinstance(self.fg_wh, UUID):
            fg_wh = str(self.fg_wh)
        else:
            fg_wh = self.fg_wh

        start_at: None | str | Unset
        if isinstance(self.start_at, Unset):
            start_at = UNSET
        elif isinstance(self.start_at, datetime.datetime):
            start_at = self.start_at.isoformat()
        else:
            start_at = self.start_at

        due_at: None | str | Unset
        if isinstance(self.due_at, Unset):
            due_at = UNSET
        elif isinstance(self.due_at, datetime.datetime):
            due_at = self.due_at.isoformat()
        else:
            due_at = self.due_at

        priority: str | Unset = UNSET
        if not isinstance(self.priority, Unset):
            priority = self.priority


        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source


        source_ref: None | str | Unset
        if isinstance(self.source_ref, Unset):
            source_ref = UNSET
        else:
            source_ref = self.source_ref

        parent_order_id: None | str | Unset
        if isinstance(self.parent_order_id, Unset):
            parent_order_id = UNSET
        elif isinstance(self.parent_order_id, UUID):
            parent_order_id = str(self.parent_order_id)
        else:
            parent_order_id = self.parent_order_id

        backorder_of_id: None | str | Unset
        if isinstance(self.backorder_of_id, Unset):
            backorder_of_id = UNSET
        elif isinstance(self.backorder_of_id, UUID):
            backorder_of_id = str(self.backorder_of_id)
        else:
            backorder_of_id = self.backorder_of_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        material_state: str | Unset = UNSET
        if not isinstance(self.material_state, Unset):
            material_state = self.material_state


        produced_qty = self.produced_qty

        scrap_qty = self.scrap_qty

        wip_qty_at_period_end: float | None | Unset
        if isinstance(self.wip_qty_at_period_end, Unset):
            wip_qty_at_period_end = UNSET
        else:
            wip_qty_at_period_end = self.wip_qty_at_period_end

        wip_pct: float | None | Unset
        if isinstance(self.wip_pct, Unset):
            wip_pct = UNSET
        else:
            wip_pct = self.wip_pct

        released_at: None | str | Unset
        if isinstance(self.released_at, Unset):
            released_at = UNSET
        elif isinstance(self.released_at, datetime.datetime):
            released_at = self.released_at.isoformat()
        else:
            released_at = self.released_at

        released_by: None | str | Unset
        if isinstance(self.released_by, Unset):
            released_by = UNSET
        elif isinstance(self.released_by, UUID):
            released_by = str(self.released_by)
        else:
            released_by = self.released_by

        closed_at: None | str | Unset
        if isinstance(self.closed_at, Unset):
            closed_at = UNSET
        elif isinstance(self.closed_at, datetime.datetime):
            closed_at = self.closed_at.isoformat()
        else:
            closed_at = self.closed_at

        closed_by: None | str | Unset
        if isinstance(self.closed_by, Unset):
            closed_by = UNSET
        elif isinstance(self.closed_by, UUID):
            closed_by = str(self.closed_by)
        else:
            closed_by = self.closed_by

        close_reason: None | str | Unset
        if isinstance(self.close_reason, Unset):
            close_reason = UNSET
        else:
            close_reason = self.close_reason

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        materials: list[dict[str, Any]] | None | Unset
        if isinstance(self.materials, Unset):
            materials = UNSET
        elif isinstance(self.materials, list):
            materials = []
            for materials_type_0_item_data in self.materials:
                materials_type_0_item = materials_type_0_item_data.to_dict()
                materials.append(materials_type_0_item)


        else:
            materials = self.materials

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        reported_good_qty = self.reported_good_qty

        downgrade_qty = self.downgrade_qty

        material_expected_date: None | str | Unset
        if isinstance(self.material_expected_date, Unset):
            material_expected_date = UNSET
        elif isinstance(self.material_expected_date, datetime.date):
            material_expected_date = self.material_expected_date.isoformat()
        else:
            material_expected_date = self.material_expected_date

        material_checked_at: None | str | Unset
        if isinstance(self.material_checked_at, Unset):
            material_checked_at = UNSET
        elif isinstance(self.material_checked_at, datetime.datetime):
            material_checked_at = self.material_checked_at.isoformat()
        else:
            material_checked_at = self.material_checked_at

        reserve_materials = self.reserve_materials

        reservation_pending = self.reservation_pending

        reservation_error: None | str | Unset
        if isinstance(self.reservation_error, Unset):
            reservation_error = UNSET
        else:
            reservation_error = self.reservation_error

        warnings: list[str] | None | Unset
        if isinstance(self.warnings, Unset):
            warnings = UNSET
        elif isinstance(self.warnings, list):
            warnings = self.warnings


        else:
            warnings = self.warnings

        shortages: list[dict[str, Any]] | None | Unset
        if isinstance(self.shortages, Unset):
            shortages = UNSET
        elif isinstance(self.shortages, list):
            shortages = []
            for shortages_type_0_item_data in self.shortages:
                shortages_type_0_item = shortages_type_0_item_data.to_dict()
                shortages.append(shortages_type_0_item)


        else:
            shortages = self.shortages

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind


        origin_link: str | Unset = UNSET
        if not isinstance(self.origin_link, Unset):
            origin_link = self.origin_link


        origin_order_id: None | str | Unset
        if isinstance(self.origin_order_id, Unset):
            origin_order_id = UNSET
        elif isinstance(self.origin_order_id, UUID):
            origin_order_id = str(self.origin_order_id)
        else:
            origin_order_id = self.origin_order_id

        origin_operation_no: int | None | Unset
        if isinstance(self.origin_operation_no, Unset):
            origin_operation_no = UNSET
        else:
            origin_operation_no = self.origin_operation_no

        origin_reason: None | str | Unset
        if isinstance(self.origin_reason, Unset):
            origin_reason = UNSET
        else:
            origin_reason = self.origin_reason

        merged_into_id: None | str | Unset
        if isinstance(self.merged_into_id, Unset):
            merged_into_id = UNSET
        elif isinstance(self.merged_into_id, UUID):
            merged_into_id = str(self.merged_into_id)
        else:
            merged_into_id = self.merged_into_id

        rework_out_qty = self.rework_out_qty

        plan_scrap_pct = self.plan_scrap_pct

        expected_good_qty: float | None | Unset
        if isinstance(self.expected_good_qty, Unset):
            expected_good_qty = UNSET
        else:
            expected_good_qty = self.expected_good_qty

        subcontractor_id: None | str | Unset
        if isinstance(self.subcontractor_id, Unset):
            subcontractor_id = UNSET
        elif isinstance(self.subcontractor_id, UUID):
            subcontractor_id = str(self.subcontractor_id)
        else:
            subcontractor_id = self.subcontractor_id

        service_unit_price: float | None | Unset
        if isinstance(self.service_unit_price, Unset):
            service_unit_price = UNSET
        else:
            service_unit_price = self.service_unit_price

        allowed_loss_pct = self.allowed_loss_pct

        bom_alternative: None | str | Unset
        if isinstance(self.bom_alternative, Unset):
            bom_alternative = UNSET
        else:
            bom_alternative = self.bom_alternative

        configuration_id: None | str | Unset
        if isinstance(self.configuration_id, Unset):
            configuration_id = UNSET
        elif isinstance(self.configuration_id, UUID):
            configuration_id = str(self.configuration_id)
        else:
            configuration_id = self.configuration_id

        project_id: None | str | Unset
        if isinstance(self.project_id, Unset):
            project_id = UNSET
        elif isinstance(self.project_id, UUID):
            project_id = str(self.project_id)
        else:
            project_id = self.project_id

        project_item_id: None | str | Unset
        if isinstance(self.project_item_id, Unset):
            project_item_id = UNSET
        elif isinstance(self.project_item_id, UUID):
            project_item_id = str(self.project_item_id)
        else:
            project_item_id = self.project_item_id

        status_tag_id: None | str | Unset
        if isinstance(self.status_tag_id, Unset):
            status_tag_id = UNSET
        elif isinstance(self.status_tag_id, UUID):
            status_tag_id = str(self.status_tag_id)
        else:
            status_tag_id = self.status_tag_id

        status_tag_name: None | str | Unset
        if isinstance(self.status_tag_name, Unset):
            status_tag_name = UNSET
        else:
            status_tag_name = self.status_tag_name

        blocked: list[str] | None | Unset
        if isinstance(self.blocked, Unset):
            blocked = UNSET
        elif isinstance(self.blocked, list):
            blocked = []
            for blocked_type_0_item_data in self.blocked:
                blocked_type_0_item: str = blocked_type_0_item_data
                blocked.append(blocked_type_0_item)


        else:
            blocked = self.blocked

        is_locked = self.is_locked

        lock_reason: None | str | Unset
        if isinstance(self.lock_reason, Unset):
            lock_reason = UNSET
        else:
            lock_reason = self.lock_reason

        locked_at: None | str | Unset
        if isinstance(self.locked_at, Unset):
            locked_at = UNSET
        elif isinstance(self.locked_at, datetime.datetime):
            locked_at = self.locked_at.isoformat()
        else:
            locked_at = self.locked_at

        locked_by: None | str | Unset
        if isinstance(self.locked_by, Unset):
            locked_by = UNSET
        elif isinstance(self.locked_by, UUID):
            locked_by = str(self.locked_by)
        else:
            locked_by = self.locked_by

        production_version_id: None | str | Unset
        if isinstance(self.production_version_id, Unset):
            production_version_id = UNSET
        elif isinstance(self.production_version_id, UUID):
            production_version_id = str(self.production_version_id)
        else:
            production_version_id = self.production_version_id

        production_version_code: None | str | Unset
        if isinstance(self.production_version_code, Unset):
            production_version_code = UNSET
        else:
            production_version_code = self.production_version_code

        backorder_left_qty: float | None | Unset
        if isinstance(self.backorder_left_qty, Unset):
            backorder_left_qty = UNSET
        else:
            backorder_left_qty = self.backorder_left_qty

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
        if bom_id is not UNSET:
            field_dict["bomId"] = bom_id
        if bom_version is not UNSET:
            field_dict["bomVersion"] = bom_version
        if planned_qty is not UNSET:
            field_dict["plannedQty"] = planned_qty
        if uom is not UNSET:
            field_dict["uom"] = uom
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if workcenter_id is not UNSET:
            field_dict["workcenterId"] = workcenter_id
        if rm_wh is not UNSET:
            field_dict["rmWh"] = rm_wh
        if wip_wh is not UNSET:
            field_dict["wipWh"] = wip_wh
        if fg_wh is not UNSET:
            field_dict["fgWh"] = fg_wh
        if start_at is not UNSET:
            field_dict["startAt"] = start_at
        if due_at is not UNSET:
            field_dict["dueAt"] = due_at
        if priority is not UNSET:
            field_dict["priority"] = priority
        if source is not UNSET:
            field_dict["source"] = source
        if source_ref is not UNSET:
            field_dict["sourceRef"] = source_ref
        if parent_order_id is not UNSET:
            field_dict["parentOrderId"] = parent_order_id
        if backorder_of_id is not UNSET:
            field_dict["backorderOfId"] = backorder_of_id
        if status is not UNSET:
            field_dict["status"] = status
        if material_state is not UNSET:
            field_dict["materialState"] = material_state
        if produced_qty is not UNSET:
            field_dict["producedQty"] = produced_qty
        if scrap_qty is not UNSET:
            field_dict["scrapQty"] = scrap_qty
        if wip_qty_at_period_end is not UNSET:
            field_dict["wipQtyAtPeriodEnd"] = wip_qty_at_period_end
        if wip_pct is not UNSET:
            field_dict["wipPct"] = wip_pct
        if released_at is not UNSET:
            field_dict["releasedAt"] = released_at
        if released_by is not UNSET:
            field_dict["releasedBy"] = released_by
        if closed_at is not UNSET:
            field_dict["closedAt"] = closed_at
        if closed_by is not UNSET:
            field_dict["closedBy"] = closed_by
        if close_reason is not UNSET:
            field_dict["closeReason"] = close_reason
        if note is not UNSET:
            field_dict["note"] = note
        if materials is not UNSET:
            field_dict["materials"] = materials
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if reported_good_qty is not UNSET:
            field_dict["reportedGoodQty"] = reported_good_qty
        if downgrade_qty is not UNSET:
            field_dict["downgradeQty"] = downgrade_qty
        if material_expected_date is not UNSET:
            field_dict["materialExpectedDate"] = material_expected_date
        if material_checked_at is not UNSET:
            field_dict["materialCheckedAt"] = material_checked_at
        if reserve_materials is not UNSET:
            field_dict["reserveMaterials"] = reserve_materials
        if reservation_pending is not UNSET:
            field_dict["reservationPending"] = reservation_pending
        if reservation_error is not UNSET:
            field_dict["reservationError"] = reservation_error
        if warnings is not UNSET:
            field_dict["warnings"] = warnings
        if shortages is not UNSET:
            field_dict["shortages"] = shortages
        if kind is not UNSET:
            field_dict["kind"] = kind
        if origin_link is not UNSET:
            field_dict["originLink"] = origin_link
        if origin_order_id is not UNSET:
            field_dict["originOrderId"] = origin_order_id
        if origin_operation_no is not UNSET:
            field_dict["originOperationNo"] = origin_operation_no
        if origin_reason is not UNSET:
            field_dict["originReason"] = origin_reason
        if merged_into_id is not UNSET:
            field_dict["mergedIntoId"] = merged_into_id
        if rework_out_qty is not UNSET:
            field_dict["reworkOutQty"] = rework_out_qty
        if plan_scrap_pct is not UNSET:
            field_dict["planScrapPct"] = plan_scrap_pct
        if expected_good_qty is not UNSET:
            field_dict["expectedGoodQty"] = expected_good_qty
        if subcontractor_id is not UNSET:
            field_dict["subcontractorId"] = subcontractor_id
        if service_unit_price is not UNSET:
            field_dict["serviceUnitPrice"] = service_unit_price
        if allowed_loss_pct is not UNSET:
            field_dict["allowedLossPct"] = allowed_loss_pct
        if bom_alternative is not UNSET:
            field_dict["bomAlternative"] = bom_alternative
        if configuration_id is not UNSET:
            field_dict["configurationId"] = configuration_id
        if project_id is not UNSET:
            field_dict["projectId"] = project_id
        if project_item_id is not UNSET:
            field_dict["projectItemId"] = project_item_id
        if status_tag_id is not UNSET:
            field_dict["statusTagId"] = status_tag_id
        if status_tag_name is not UNSET:
            field_dict["statusTagName"] = status_tag_name
        if blocked is not UNSET:
            field_dict["blocked"] = blocked
        if is_locked is not UNSET:
            field_dict["isLocked"] = is_locked
        if lock_reason is not UNSET:
            field_dict["lockReason"] = lock_reason
        if locked_at is not UNSET:
            field_dict["lockedAt"] = locked_at
        if locked_by is not UNSET:
            field_dict["lockedBy"] = locked_by
        if production_version_id is not UNSET:
            field_dict["productionVersionId"] = production_version_id
        if production_version_code is not UNSET:
            field_dict["productionVersionCode"] = production_version_code
        if backorder_left_qty is not UNSET:
            field_dict["backorderLeftQty"] = backorder_left_qty
        if configuration_label is not UNSET:
            field_dict["configurationLabel"] = configuration_label

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.material_shortage import MaterialShortage # noqa: PLC0415
        from ..models.production_order_material_dto import ProductionOrderMaterialDto # noqa: PLC0415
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


        _bom_id = d.pop("bomId", UNSET)
        bom_id: UUID | Unset
        if isinstance(_bom_id,  Unset):
            bom_id = UNSET
        else:
            bom_id = UUID(_bom_id)




        bom_version = d.pop("bomVersion", UNSET)

        planned_qty = d.pop("plannedQty", UNSET)

        def _parse_uom(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        uom = _parse_uom(d.pop("uom", UNSET))


        _branch_id = d.pop("branchId", UNSET)
        branch_id: UUID | Unset
        if isinstance(_branch_id,  Unset):
            branch_id = UNSET
        else:
            branch_id = UUID(_branch_id)




        def _parse_workcenter_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                workcenter_id_type_0 = UUID(data)



                return workcenter_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        workcenter_id = _parse_workcenter_id(d.pop("workcenterId", UNSET))


        def _parse_rm_wh(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                rm_wh_type_0 = UUID(data)



                return rm_wh_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        rm_wh = _parse_rm_wh(d.pop("rmWh", UNSET))


        def _parse_wip_wh(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                wip_wh_type_0 = UUID(data)



                return wip_wh_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        wip_wh = _parse_wip_wh(d.pop("wipWh", UNSET))


        def _parse_fg_wh(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                fg_wh_type_0 = UUID(data)



                return fg_wh_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        fg_wh = _parse_fg_wh(d.pop("fgWh", UNSET))


        def _parse_start_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                start_at_type_0 = datetime.datetime.fromisoformat(data)



                return start_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        start_at = _parse_start_at(d.pop("startAt", UNSET))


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


        _priority = d.pop("priority", UNSET)
        priority: ProductionOrderDtoPriority | Unset
        if isinstance(_priority,  Unset):
            priority = UNSET
        else:
            priority = check_production_order_dto_priority(_priority)




        _source = d.pop("source", UNSET)
        source: ProductionOrderDtoSource | Unset
        if isinstance(_source,  Unset):
            source = UNSET
        else:
            source = check_production_order_dto_source(_source)




        def _parse_source_ref(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        source_ref = _parse_source_ref(d.pop("sourceRef", UNSET))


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


        def _parse_backorder_of_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                backorder_of_id_type_0 = UUID(data)



                return backorder_of_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        backorder_of_id = _parse_backorder_of_id(d.pop("backorderOfId", UNSET))


        _status = d.pop("status", UNSET)
        status: ProductionOrderDtoStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_production_order_dto_status(_status)




        _material_state = d.pop("materialState", UNSET)
        material_state: ProductionOrderDtoMaterialState | Unset
        if isinstance(_material_state,  Unset):
            material_state = UNSET
        else:
            material_state = check_production_order_dto_material_state(_material_state)




        produced_qty = d.pop("producedQty", UNSET)

        scrap_qty = d.pop("scrapQty", UNSET)

        def _parse_wip_qty_at_period_end(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        wip_qty_at_period_end = _parse_wip_qty_at_period_end(d.pop("wipQtyAtPeriodEnd", UNSET))


        def _parse_wip_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        wip_pct = _parse_wip_pct(d.pop("wipPct", UNSET))


        def _parse_released_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                released_at_type_0 = datetime.datetime.fromisoformat(data)



                return released_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        released_at = _parse_released_at(d.pop("releasedAt", UNSET))


        def _parse_released_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                released_by_type_0 = UUID(data)



                return released_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        released_by = _parse_released_by(d.pop("releasedBy", UNSET))


        def _parse_closed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closed_at_type_0 = datetime.datetime.fromisoformat(data)



                return closed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        closed_at = _parse_closed_at(d.pop("closedAt", UNSET))


        def _parse_closed_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                closed_by_type_0 = UUID(data)



                return closed_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        closed_by = _parse_closed_by(d.pop("closedBy", UNSET))


        def _parse_close_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        close_reason = _parse_close_reason(d.pop("closeReason", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        def _parse_materials(data: object) -> list[ProductionOrderMaterialDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                materials_type_0 = []
                _materials_type_0 = data
                for materials_type_0_item_data in (_materials_type_0):
                    materials_type_0_item = ProductionOrderMaterialDto.from_dict(materials_type_0_item_data)



                    materials_type_0.append(materials_type_0_item)

                return materials_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ProductionOrderMaterialDto] | None | Unset, data)

        materials = _parse_materials(d.pop("materials", UNSET))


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




        reported_good_qty = d.pop("reportedGoodQty", UNSET)

        downgrade_qty = d.pop("downgradeQty", UNSET)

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


        def _parse_material_checked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                material_checked_at_type_0 = datetime.datetime.fromisoformat(data)



                return material_checked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        material_checked_at = _parse_material_checked_at(d.pop("materialCheckedAt", UNSET))


        reserve_materials = d.pop("reserveMaterials", UNSET)

        reservation_pending = d.pop("reservationPending", UNSET)

        def _parse_reservation_error(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        reservation_error = _parse_reservation_error(d.pop("reservationError", UNSET))


        def _parse_warnings(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                warnings_type_0 = cast(list[str], data)

                return warnings_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        warnings = _parse_warnings(d.pop("warnings", UNSET))


        def _parse_shortages(data: object) -> list[MaterialShortage] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                shortages_type_0 = []
                _shortages_type_0 = data
                for shortages_type_0_item_data in (_shortages_type_0):
                    shortages_type_0_item = MaterialShortage.from_dict(shortages_type_0_item_data)



                    shortages_type_0.append(shortages_type_0_item)

                return shortages_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[MaterialShortage] | None | Unset, data)

        shortages = _parse_shortages(d.pop("shortages", UNSET))


        _kind = d.pop("kind", UNSET)
        kind: ProductionOrderDtoKind | Unset
        if isinstance(_kind,  Unset):
            kind = UNSET
        else:
            kind = check_production_order_dto_kind(_kind)




        _origin_link = d.pop("originLink", UNSET)
        origin_link: ProductionOrderDtoOriginLink | Unset
        if isinstance(_origin_link,  Unset):
            origin_link = UNSET
        else:
            origin_link = check_production_order_dto_origin_link(_origin_link)




        def _parse_origin_order_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                origin_order_id_type_0 = UUID(data)



                return origin_order_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        origin_order_id = _parse_origin_order_id(d.pop("originOrderId", UNSET))


        def _parse_origin_operation_no(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        origin_operation_no = _parse_origin_operation_no(d.pop("originOperationNo", UNSET))


        def _parse_origin_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        origin_reason = _parse_origin_reason(d.pop("originReason", UNSET))


        def _parse_merged_into_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                merged_into_id_type_0 = UUID(data)



                return merged_into_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        merged_into_id = _parse_merged_into_id(d.pop("mergedIntoId", UNSET))


        rework_out_qty = d.pop("reworkOutQty", UNSET)

        plan_scrap_pct = d.pop("planScrapPct", UNSET)

        def _parse_expected_good_qty(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        expected_good_qty = _parse_expected_good_qty(d.pop("expectedGoodQty", UNSET))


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


        def _parse_service_unit_price(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        service_unit_price = _parse_service_unit_price(d.pop("serviceUnitPrice", UNSET))


        allowed_loss_pct = d.pop("allowedLossPct", UNSET)

        def _parse_bom_alternative(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        bom_alternative = _parse_bom_alternative(d.pop("bomAlternative", UNSET))


        def _parse_configuration_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                configuration_id_type_0 = UUID(data)



                return configuration_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        configuration_id = _parse_configuration_id(d.pop("configurationId", UNSET))


        def _parse_project_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                project_id_type_0 = UUID(data)



                return project_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        project_id = _parse_project_id(d.pop("projectId", UNSET))


        def _parse_project_item_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                project_item_id_type_0 = UUID(data)



                return project_item_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        project_item_id = _parse_project_item_id(d.pop("projectItemId", UNSET))


        def _parse_status_tag_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                status_tag_id_type_0 = UUID(data)



                return status_tag_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        status_tag_id = _parse_status_tag_id(d.pop("statusTagId", UNSET))


        def _parse_status_tag_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        status_tag_name = _parse_status_tag_name(d.pop("statusTagName", UNSET))


        def _parse_blocked(data: object) -> list[ProductionOrderDtoBlockedType0Item] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                blocked_type_0 = []
                _blocked_type_0 = data
                for blocked_type_0_item_data in (_blocked_type_0):
                    blocked_type_0_item = check_production_order_dto_blocked_type_0_item(blocked_type_0_item_data)



                    blocked_type_0.append(blocked_type_0_item)

                return blocked_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ProductionOrderDtoBlockedType0Item] | None | Unset, data)

        blocked = _parse_blocked(d.pop("blocked", UNSET))


        is_locked = d.pop("isLocked", UNSET)

        def _parse_lock_reason(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lock_reason = _parse_lock_reason(d.pop("lockReason", UNSET))


        def _parse_locked_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                locked_at_type_0 = datetime.datetime.fromisoformat(data)



                return locked_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        locked_at = _parse_locked_at(d.pop("lockedAt", UNSET))


        def _parse_locked_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                locked_by_type_0 = UUID(data)



                return locked_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        locked_by = _parse_locked_by(d.pop("lockedBy", UNSET))


        def _parse_production_version_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                production_version_id_type_0 = UUID(data)



                return production_version_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        production_version_id = _parse_production_version_id(d.pop("productionVersionId", UNSET))


        def _parse_production_version_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        production_version_code = _parse_production_version_code(d.pop("productionVersionCode", UNSET))


        def _parse_backorder_left_qty(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        backorder_left_qty = _parse_backorder_left_qty(d.pop("backorderLeftQty", UNSET))


        def _parse_configuration_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        configuration_label = _parse_configuration_label(d.pop("configurationLabel", UNSET))


        production_order_dto = cls(
            id=id,
            code=code,
            product_id=product_id,
            variant_id=variant_id,
            bom_id=bom_id,
            bom_version=bom_version,
            planned_qty=planned_qty,
            uom=uom,
            branch_id=branch_id,
            workcenter_id=workcenter_id,
            rm_wh=rm_wh,
            wip_wh=wip_wh,
            fg_wh=fg_wh,
            start_at=start_at,
            due_at=due_at,
            priority=priority,
            source=source,
            source_ref=source_ref,
            parent_order_id=parent_order_id,
            backorder_of_id=backorder_of_id,
            status=status,
            material_state=material_state,
            produced_qty=produced_qty,
            scrap_qty=scrap_qty,
            wip_qty_at_period_end=wip_qty_at_period_end,
            wip_pct=wip_pct,
            released_at=released_at,
            released_by=released_by,
            closed_at=closed_at,
            closed_by=closed_by,
            close_reason=close_reason,
            note=note,
            materials=materials,
            created_at=created_at,
            updated_at=updated_at,
            reported_good_qty=reported_good_qty,
            downgrade_qty=downgrade_qty,
            material_expected_date=material_expected_date,
            material_checked_at=material_checked_at,
            reserve_materials=reserve_materials,
            reservation_pending=reservation_pending,
            reservation_error=reservation_error,
            warnings=warnings,
            shortages=shortages,
            kind=kind,
            origin_link=origin_link,
            origin_order_id=origin_order_id,
            origin_operation_no=origin_operation_no,
            origin_reason=origin_reason,
            merged_into_id=merged_into_id,
            rework_out_qty=rework_out_qty,
            plan_scrap_pct=plan_scrap_pct,
            expected_good_qty=expected_good_qty,
            subcontractor_id=subcontractor_id,
            service_unit_price=service_unit_price,
            allowed_loss_pct=allowed_loss_pct,
            bom_alternative=bom_alternative,
            configuration_id=configuration_id,
            project_id=project_id,
            project_item_id=project_item_id,
            status_tag_id=status_tag_id,
            status_tag_name=status_tag_name,
            blocked=blocked,
            is_locked=is_locked,
            lock_reason=lock_reason,
            locked_at=locked_at,
            locked_by=locked_by,
            production_version_id=production_version_id,
            production_version_code=production_version_code,
            backorder_left_qty=backorder_left_qty,
            configuration_label=configuration_label,
        )

        return production_order_dto

