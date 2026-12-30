from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.production_order_summary_dto_kind import check_production_order_summary_dto_kind
from ..models.production_order_summary_dto_kind import ProductionOrderSummaryDtoKind
from ..models.production_order_summary_dto_material_state import check_production_order_summary_dto_material_state
from ..models.production_order_summary_dto_material_state import ProductionOrderSummaryDtoMaterialState
from ..models.production_order_summary_dto_origin_link import check_production_order_summary_dto_origin_link
from ..models.production_order_summary_dto_origin_link import ProductionOrderSummaryDtoOriginLink
from ..models.production_order_summary_dto_priority import check_production_order_summary_dto_priority
from ..models.production_order_summary_dto_priority import ProductionOrderSummaryDtoPriority
from ..models.production_order_summary_dto_source import check_production_order_summary_dto_source
from ..models.production_order_summary_dto_source import ProductionOrderSummaryDtoSource
from ..models.production_order_summary_dto_status import check_production_order_summary_dto_status
from ..models.production_order_summary_dto_status import ProductionOrderSummaryDtoStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime

if TYPE_CHECKING:
  from ..models.material_shortage import MaterialShortage





T = TypeVar("T", bound="ProductionOrderSummaryDto")



@_attrs_define
class ProductionOrderSummaryDto:
    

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
    start_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm bắt đầu """
    due_at: datetime.datetime | None | Unset = UNSET
    """ Hạn hoàn thành """
    priority: ProductionOrderSummaryDtoPriority | Unset = UNSET
    """ Mức ưu tiên """
    source: ProductionOrderSummaryDtoSource | Unset = UNSET
    """ Nguồn """
    status: ProductionOrderSummaryDtoStatus | Unset = UNSET
    """ Trạng thái """
    material_state: ProductionOrderSummaryDtoMaterialState | Unset = UNSET
    """ Tình trạng vật tư: `READY` đủ, `EXPECTED` sắp về, `LATE` về trễ, `SHORT` thiếu, `UNCHECKED` chưa kiểm """
    produced_qty: float | Unset = UNSET
    """ Số đã làm """
    scrap_qty: float | Unset = UNSET
    """ Số hỏng """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
    material_expected_date: datetime.date | None | Unset = UNSET
    """ Ngày dự kiến đủ vật tư """
    backorder_of_id: None | Unset | UUID = UNSET
    """ Id lệnh gốc của phần thiếu """
    parent_order_id: None | Unset | UUID = UNSET
    """ Id lệnh cha """
    sort_rank: float | None | Unset = UNSET
    """ Thứ tự ưu tiên """
    shortages: list[MaterialShortage] | None | Unset = UNSET
    """ Các vật tư thiếu """
    kind: ProductionOrderSummaryDtoKind | Unset = UNSET
    """ Loại """
    origin_link: ProductionOrderSummaryDtoOriginLink | Unset = UNSET
    """ Sinh ra từ: `SPLIT` tách lệnh, `REWORK` làm lại """
    origin_order_id: None | Unset | UUID = UNSET
    """ Id lệnh gốc """
    merged_into_id: None | Unset | UUID = UNSET
    """ Id lệnh đã gộp vào """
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
    is_locked: bool | Unset = UNSET
    """ Đã khoá """
    production_version_code: None | str | Unset = UNSET
    """ Mã phiên bản sản xuất """
    configuration_label: None | str | Unset = UNSET
    """ Tên cấu hình sản phẩm """





    def to_dict(self) -> dict[str, Any]:
        from ..models.material_shortage import MaterialShortage # noqa: PLC0415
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


        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        material_state: str | Unset = UNSET
        if not isinstance(self.material_state, Unset):
            material_state = self.material_state


        produced_qty = self.produced_qty

        scrap_qty = self.scrap_qty

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        material_expected_date: None | str | Unset
        if isinstance(self.material_expected_date, Unset):
            material_expected_date = UNSET
        elif isinstance(self.material_expected_date, datetime.date):
            material_expected_date = self.material_expected_date.isoformat()
        else:
            material_expected_date = self.material_expected_date

        backorder_of_id: None | str | Unset
        if isinstance(self.backorder_of_id, Unset):
            backorder_of_id = UNSET
        elif isinstance(self.backorder_of_id, UUID):
            backorder_of_id = str(self.backorder_of_id)
        else:
            backorder_of_id = self.backorder_of_id

        parent_order_id: None | str | Unset
        if isinstance(self.parent_order_id, Unset):
            parent_order_id = UNSET
        elif isinstance(self.parent_order_id, UUID):
            parent_order_id = str(self.parent_order_id)
        else:
            parent_order_id = self.parent_order_id

        sort_rank: float | None | Unset
        if isinstance(self.sort_rank, Unset):
            sort_rank = UNSET
        else:
            sort_rank = self.sort_rank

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

        merged_into_id: None | str | Unset
        if isinstance(self.merged_into_id, Unset):
            merged_into_id = UNSET
        elif isinstance(self.merged_into_id, UUID):
            merged_into_id = str(self.merged_into_id)
        else:
            merged_into_id = self.merged_into_id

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

        is_locked = self.is_locked

        production_version_code: None | str | Unset
        if isinstance(self.production_version_code, Unset):
            production_version_code = UNSET
        else:
            production_version_code = self.production_version_code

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
        if start_at is not UNSET:
            field_dict["startAt"] = start_at
        if due_at is not UNSET:
            field_dict["dueAt"] = due_at
        if priority is not UNSET:
            field_dict["priority"] = priority
        if source is not UNSET:
            field_dict["source"] = source
        if status is not UNSET:
            field_dict["status"] = status
        if material_state is not UNSET:
            field_dict["materialState"] = material_state
        if produced_qty is not UNSET:
            field_dict["producedQty"] = produced_qty
        if scrap_qty is not UNSET:
            field_dict["scrapQty"] = scrap_qty
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if material_expected_date is not UNSET:
            field_dict["materialExpectedDate"] = material_expected_date
        if backorder_of_id is not UNSET:
            field_dict["backorderOfId"] = backorder_of_id
        if parent_order_id is not UNSET:
            field_dict["parentOrderId"] = parent_order_id
        if sort_rank is not UNSET:
            field_dict["sortRank"] = sort_rank
        if shortages is not UNSET:
            field_dict["shortages"] = shortages
        if kind is not UNSET:
            field_dict["kind"] = kind
        if origin_link is not UNSET:
            field_dict["originLink"] = origin_link
        if origin_order_id is not UNSET:
            field_dict["originOrderId"] = origin_order_id
        if merged_into_id is not UNSET:
            field_dict["mergedIntoId"] = merged_into_id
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
        if is_locked is not UNSET:
            field_dict["isLocked"] = is_locked
        if production_version_code is not UNSET:
            field_dict["productionVersionCode"] = production_version_code
        if configuration_label is not UNSET:
            field_dict["configurationLabel"] = configuration_label

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.material_shortage import MaterialShortage # noqa: PLC0415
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
        priority: ProductionOrderSummaryDtoPriority | Unset
        if isinstance(_priority,  Unset):
            priority = UNSET
        else:
            priority = check_production_order_summary_dto_priority(_priority)




        _source = d.pop("source", UNSET)
        source: ProductionOrderSummaryDtoSource | Unset
        if isinstance(_source,  Unset):
            source = UNSET
        else:
            source = check_production_order_summary_dto_source(_source)




        _status = d.pop("status", UNSET)
        status: ProductionOrderSummaryDtoStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_production_order_summary_dto_status(_status)




        _material_state = d.pop("materialState", UNSET)
        material_state: ProductionOrderSummaryDtoMaterialState | Unset
        if isinstance(_material_state,  Unset):
            material_state = UNSET
        else:
            material_state = check_production_order_summary_dto_material_state(_material_state)




        produced_qty = d.pop("producedQty", UNSET)

        scrap_qty = d.pop("scrapQty", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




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


        def _parse_sort_rank(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        sort_rank = _parse_sort_rank(d.pop("sortRank", UNSET))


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
        kind: ProductionOrderSummaryDtoKind | Unset
        if isinstance(_kind,  Unset):
            kind = UNSET
        else:
            kind = check_production_order_summary_dto_kind(_kind)




        _origin_link = d.pop("originLink", UNSET)
        origin_link: ProductionOrderSummaryDtoOriginLink | Unset
        if isinstance(_origin_link,  Unset):
            origin_link = UNSET
        else:
            origin_link = check_production_order_summary_dto_origin_link(_origin_link)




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


        is_locked = d.pop("isLocked", UNSET)

        def _parse_production_version_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        production_version_code = _parse_production_version_code(d.pop("productionVersionCode", UNSET))


        def _parse_configuration_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        configuration_label = _parse_configuration_label(d.pop("configurationLabel", UNSET))


        production_order_summary_dto = cls(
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
            start_at=start_at,
            due_at=due_at,
            priority=priority,
            source=source,
            status=status,
            material_state=material_state,
            produced_qty=produced_qty,
            scrap_qty=scrap_qty,
            created_at=created_at,
            material_expected_date=material_expected_date,
            backorder_of_id=backorder_of_id,
            parent_order_id=parent_order_id,
            sort_rank=sort_rank,
            shortages=shortages,
            kind=kind,
            origin_link=origin_link,
            origin_order_id=origin_order_id,
            merged_into_id=merged_into_id,
            bom_alternative=bom_alternative,
            configuration_id=configuration_id,
            project_id=project_id,
            project_item_id=project_item_id,
            status_tag_id=status_tag_id,
            status_tag_name=status_tag_name,
            is_locked=is_locked,
            production_version_code=production_version_code,
            configuration_label=configuration_label,
        )

        return production_order_summary_dto

