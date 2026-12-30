from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.inspection_summary_dto_point import check_inspection_summary_dto_point
from ..models.inspection_summary_dto_point import InspectionSummaryDtoPoint
from ..models.inspection_summary_dto_result import check_inspection_summary_dto_result
from ..models.inspection_summary_dto_result import InspectionSummaryDtoResult
from ..models.inspection_summary_dto_status import check_inspection_summary_dto_status
from ..models.inspection_summary_dto_status import InspectionSummaryDtoStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="InspectionSummaryDto")



@_attrs_define
class InspectionSummaryDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    point: InspectionSummaryDtoPoint | Unset = UNSET
    """ Lúc kiểm: `INCOMING` hàng mua về, `OPERATION` tại công đoạn, `FINISHED_GOODS` thành phẩm, `CUSTOMER_RETURN`
    khách trả, `PERIODIC` định kỳ, `FIRST_PIECE` sản phẩm đầu """
    plan_name: None | str | Unset = UNSET
    """ Tên kế hoạch kiểm """
    is_required: bool | Unset = UNSET
    """ Bắt buộc """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    variant_id: None | Unset | UUID = UNSET
    """ Id biến thể sản phẩm """
    qty: float | Unset = UNSET
    """ Số lượng """
    order_id: None | Unset | UUID = UNSET
    """ Id lệnh sản xuất """
    order_code: None | str | Unset = UNSET
    """ Mã lệnh sản xuất """
    operation_id: None | Unset | UUID = UNSET
    """ Id công đoạn """
    operation_no: int | None | Unset = UNSET
    """ Số thứ tự công đoạn """
    operation_name: None | str | Unset = UNSET
    """ Tên công đoạn """
    supplier_id: None | Unset | UUID = UNSET
    """ Id nhà cung cấp """
    document_no: None | str | Unset = UNSET
    """ Số chứng từ """
    lot_id: None | Unset | UUID = UNSET
    """ Id lô hàng """
    lot_no: None | str | Unset = UNSET
    """ Số lô """
    status: InspectionSummaryDtoStatus | Unset = UNSET
    """ Trạng thái """
    result: InspectionSummaryDtoResult | Unset = UNSET
    """ Kết quả """
    passed_qty: float | Unset = UNSET
    """ Số lượng đạt """
    downgrade_qty: float | Unset = UNSET
    """ Số hạ loại """
    failed_qty: float | Unset = UNSET
    """ Số lượng lỗi """
    total_criteria: int | Unset = UNSET
    """ Số tiêu chí """
    done_criteria: int | Unset = UNSET
    """ Số tiêu chí đã đủ số liệu """
    failed_criteria: int | Unset = UNSET
    """ Số tiêu chí không đạt """
    required_samples: int | Unset = UNSET
    """ Số mẫu phải có, hệ thống tự tính """
    result_due_at: datetime.datetime | None | Unset = UNSET
    """ Hẹn có kết quả phòng thí nghiệm """
    inspector_id: None | Unset | UUID = UNSET
    """ Id người kiểm """
    decided_by: None | Unset | UUID = UNSET
    """ Id người quyết định """
    decided_at: datetime.datetime | None | Unset = UNSET
    """ Quyết định lúc """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """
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

        point: str | Unset = UNSET
        if not isinstance(self.point, Unset):
            point = self.point


        plan_name: None | str | Unset
        if isinstance(self.plan_name, Unset):
            plan_name = UNSET
        else:
            plan_name = self.plan_name

        is_required = self.is_required

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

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

        qty = self.qty

        order_id: None | str | Unset
        if isinstance(self.order_id, Unset):
            order_id = UNSET
        elif isinstance(self.order_id, UUID):
            order_id = str(self.order_id)
        else:
            order_id = self.order_id

        order_code: None | str | Unset
        if isinstance(self.order_code, Unset):
            order_code = UNSET
        else:
            order_code = self.order_code

        operation_id: None | str | Unset
        if isinstance(self.operation_id, Unset):
            operation_id = UNSET
        elif isinstance(self.operation_id, UUID):
            operation_id = str(self.operation_id)
        else:
            operation_id = self.operation_id

        operation_no: int | None | Unset
        if isinstance(self.operation_no, Unset):
            operation_no = UNSET
        else:
            operation_no = self.operation_no

        operation_name: None | str | Unset
        if isinstance(self.operation_name, Unset):
            operation_name = UNSET
        else:
            operation_name = self.operation_name

        supplier_id: None | str | Unset
        if isinstance(self.supplier_id, Unset):
            supplier_id = UNSET
        elif isinstance(self.supplier_id, UUID):
            supplier_id = str(self.supplier_id)
        else:
            supplier_id = self.supplier_id

        document_no: None | str | Unset
        if isinstance(self.document_no, Unset):
            document_no = UNSET
        else:
            document_no = self.document_no

        lot_id: None | str | Unset
        if isinstance(self.lot_id, Unset):
            lot_id = UNSET
        elif isinstance(self.lot_id, UUID):
            lot_id = str(self.lot_id)
        else:
            lot_id = self.lot_id

        lot_no: None | str | Unset
        if isinstance(self.lot_no, Unset):
            lot_no = UNSET
        else:
            lot_no = self.lot_no

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        result: str | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result


        passed_qty = self.passed_qty

        downgrade_qty = self.downgrade_qty

        failed_qty = self.failed_qty

        total_criteria = self.total_criteria

        done_criteria = self.done_criteria

        failed_criteria = self.failed_criteria

        required_samples = self.required_samples

        result_due_at: None | str | Unset
        if isinstance(self.result_due_at, Unset):
            result_due_at = UNSET
        elif isinstance(self.result_due_at, datetime.datetime):
            result_due_at = self.result_due_at.isoformat()
        else:
            result_due_at = self.result_due_at

        inspector_id: None | str | Unset
        if isinstance(self.inspector_id, Unset):
            inspector_id = UNSET
        elif isinstance(self.inspector_id, UUID):
            inspector_id = str(self.inspector_id)
        else:
            inspector_id = self.inspector_id

        decided_by: None | str | Unset
        if isinstance(self.decided_by, Unset):
            decided_by = UNSET
        elif isinstance(self.decided_by, UUID):
            decided_by = str(self.decided_by)
        else:
            decided_by = self.decided_by

        decided_at: None | str | Unset
        if isinstance(self.decided_at, Unset):
            decided_at = UNSET
        elif isinstance(self.decided_at, datetime.datetime):
            decided_at = self.decided_at.isoformat()
        else:
            decided_at = self.decided_at

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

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
        if point is not UNSET:
            field_dict["point"] = point
        if plan_name is not UNSET:
            field_dict["planName"] = plan_name
        if is_required is not UNSET:
            field_dict["isRequired"] = is_required
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if qty is not UNSET:
            field_dict["qty"] = qty
        if order_id is not UNSET:
            field_dict["orderId"] = order_id
        if order_code is not UNSET:
            field_dict["orderCode"] = order_code
        if operation_id is not UNSET:
            field_dict["operationId"] = operation_id
        if operation_no is not UNSET:
            field_dict["operationNo"] = operation_no
        if operation_name is not UNSET:
            field_dict["operationName"] = operation_name
        if supplier_id is not UNSET:
            field_dict["supplierId"] = supplier_id
        if document_no is not UNSET:
            field_dict["documentNo"] = document_no
        if lot_id is not UNSET:
            field_dict["lotId"] = lot_id
        if lot_no is not UNSET:
            field_dict["lotNo"] = lot_no
        if status is not UNSET:
            field_dict["status"] = status
        if result is not UNSET:
            field_dict["result"] = result
        if passed_qty is not UNSET:
            field_dict["passedQty"] = passed_qty
        if downgrade_qty is not UNSET:
            field_dict["downgradeQty"] = downgrade_qty
        if failed_qty is not UNSET:
            field_dict["failedQty"] = failed_qty
        if total_criteria is not UNSET:
            field_dict["totalCriteria"] = total_criteria
        if done_criteria is not UNSET:
            field_dict["doneCriteria"] = done_criteria
        if failed_criteria is not UNSET:
            field_dict["failedCriteria"] = failed_criteria
        if required_samples is not UNSET:
            field_dict["requiredSamples"] = required_samples
        if result_due_at is not UNSET:
            field_dict["resultDueAt"] = result_due_at
        if inspector_id is not UNSET:
            field_dict["inspectorId"] = inspector_id
        if decided_by is not UNSET:
            field_dict["decidedBy"] = decided_by
        if decided_at is not UNSET:
            field_dict["decidedAt"] = decided_at
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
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


        _point = d.pop("point", UNSET)
        point: InspectionSummaryDtoPoint | Unset
        if isinstance(_point,  Unset):
            point = UNSET
        else:
            point = check_inspection_summary_dto_point(_point)




        def _parse_plan_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        plan_name = _parse_plan_name(d.pop("planName", UNSET))


        is_required = d.pop("isRequired", UNSET)

        def _parse_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                branch_id_type_0 = UUID(data)



                return branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        branch_id = _parse_branch_id(d.pop("branchId", UNSET))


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


        qty = d.pop("qty", UNSET)

        def _parse_order_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                order_id_type_0 = UUID(data)



                return order_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        order_id = _parse_order_id(d.pop("orderId", UNSET))


        def _parse_order_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_code = _parse_order_code(d.pop("orderCode", UNSET))


        def _parse_operation_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                operation_id_type_0 = UUID(data)



                return operation_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        operation_id = _parse_operation_id(d.pop("operationId", UNSET))


        def _parse_operation_no(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        operation_no = _parse_operation_no(d.pop("operationNo", UNSET))


        def _parse_operation_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        operation_name = _parse_operation_name(d.pop("operationName", UNSET))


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


        def _parse_document_no(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        document_no = _parse_document_no(d.pop("documentNo", UNSET))


        def _parse_lot_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                lot_id_type_0 = UUID(data)



                return lot_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        lot_id = _parse_lot_id(d.pop("lotId", UNSET))


        def _parse_lot_no(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lot_no = _parse_lot_no(d.pop("lotNo", UNSET))


        _status = d.pop("status", UNSET)
        status: InspectionSummaryDtoStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_inspection_summary_dto_status(_status)




        _result = d.pop("result", UNSET)
        result: InspectionSummaryDtoResult | Unset
        if isinstance(_result,  Unset):
            result = UNSET
        else:
            result = check_inspection_summary_dto_result(_result)




        passed_qty = d.pop("passedQty", UNSET)

        downgrade_qty = d.pop("downgradeQty", UNSET)

        failed_qty = d.pop("failedQty", UNSET)

        total_criteria = d.pop("totalCriteria", UNSET)

        done_criteria = d.pop("doneCriteria", UNSET)

        failed_criteria = d.pop("failedCriteria", UNSET)

        required_samples = d.pop("requiredSamples", UNSET)

        def _parse_result_due_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                result_due_at_type_0 = datetime.datetime.fromisoformat(data)



                return result_due_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        result_due_at = _parse_result_due_at(d.pop("resultDueAt", UNSET))


        def _parse_inspector_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                inspector_id_type_0 = UUID(data)



                return inspector_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        inspector_id = _parse_inspector_id(d.pop("inspectorId", UNSET))


        def _parse_decided_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decided_by_type_0 = UUID(data)



                return decided_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        decided_by = _parse_decided_by(d.pop("decidedBy", UNSET))


        def _parse_decided_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                decided_at_type_0 = datetime.datetime.fromisoformat(data)



                return decided_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        decided_at = _parse_decided_at(d.pop("decidedAt", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        def _parse_configuration_label(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        configuration_label = _parse_configuration_label(d.pop("configurationLabel", UNSET))


        inspection_summary_dto = cls(
            id=id,
            code=code,
            point=point,
            plan_name=plan_name,
            is_required=is_required,
            branch_id=branch_id,
            product_id=product_id,
            variant_id=variant_id,
            qty=qty,
            order_id=order_id,
            order_code=order_code,
            operation_id=operation_id,
            operation_no=operation_no,
            operation_name=operation_name,
            supplier_id=supplier_id,
            document_no=document_no,
            lot_id=lot_id,
            lot_no=lot_no,
            status=status,
            result=result,
            passed_qty=passed_qty,
            downgrade_qty=downgrade_qty,
            failed_qty=failed_qty,
            total_criteria=total_criteria,
            done_criteria=done_criteria,
            failed_criteria=failed_criteria,
            required_samples=required_samples,
            result_due_at=result_due_at,
            inspector_id=inspector_id,
            decided_by=decided_by,
            decided_at=decided_at,
            created_at=created_at,
            configuration_label=configuration_label,
        )

        return inspection_summary_dto

