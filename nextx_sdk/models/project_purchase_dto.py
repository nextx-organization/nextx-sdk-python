from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.project_purchase_dto_request_status import check_project_purchase_dto_request_status
from ..models.project_purchase_dto_request_status import ProjectPurchaseDtoRequestStatus
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="ProjectPurchaseDto")



@_attrs_define
class ProjectPurchaseDto:
    

    request_id: UUID | Unset = UNSET
    """ Id đề nghị mua """
    request_code: None | str | Unset = UNSET
    """ Mã đề nghị mua """
    request_status: ProjectPurchaseDtoRequestStatus | Unset = UNSET
    """ Trạng thái đề nghị mua: `NEW`, `SUBMITTED`, `APPROVED`, `REJECTED`, `ORDERED`, `RECEIVED`, `CANCELLED` """
    purchase_order_id: None | Unset | UUID = UNSET
    """ Id đơn mua hàng """
    purchase_order_code: None | str | Unset = UNSET
    """ Mã đơn mua hàng """
    purchase_order_status: None | str | Unset = UNSET
    """ Trạng thái đơn mua hàng """
    supplier_name: None | str | Unset = UNSET
    """ Tên nhà cung cấp """
    item_id: None | Unset | UUID = UNSET
    """ Id hạng mục dự án """
    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    variant_id: None | Unset | UUID = UNSET
    """ Id biến thể sản phẩm """
    uom: None | str | Unset = UNSET
    """ Đơn vị tính """
    qty: float | Unset = UNSET
    """ Số lượng """
    received_qty: float | Unset = UNSET
    """ Số lượng đã về """
    waiting_qty: float | Unset = UNSET
    """ Số lượng chưa về """
    expected_date: datetime.date | None | Unset = UNSET
    """ Ngày dự kiến """
    is_late: bool | Unset = UNSET
    """ `true` khi đã trễ hẹn """





    def to_dict(self) -> dict[str, Any]:
        request_id: str | Unset = UNSET
        if not isinstance(self.request_id, Unset):
            request_id = str(self.request_id)

        request_code: None | str | Unset
        if isinstance(self.request_code, Unset):
            request_code = UNSET
        else:
            request_code = self.request_code

        request_status: str | Unset = UNSET
        if not isinstance(self.request_status, Unset):
            request_status = self.request_status


        purchase_order_id: None | str | Unset
        if isinstance(self.purchase_order_id, Unset):
            purchase_order_id = UNSET
        elif isinstance(self.purchase_order_id, UUID):
            purchase_order_id = str(self.purchase_order_id)
        else:
            purchase_order_id = self.purchase_order_id

        purchase_order_code: None | str | Unset
        if isinstance(self.purchase_order_code, Unset):
            purchase_order_code = UNSET
        else:
            purchase_order_code = self.purchase_order_code

        purchase_order_status: None | str | Unset
        if isinstance(self.purchase_order_status, Unset):
            purchase_order_status = UNSET
        else:
            purchase_order_status = self.purchase_order_status

        supplier_name: None | str | Unset
        if isinstance(self.supplier_name, Unset):
            supplier_name = UNSET
        else:
            supplier_name = self.supplier_name

        item_id: None | str | Unset
        if isinstance(self.item_id, Unset):
            item_id = UNSET
        elif isinstance(self.item_id, UUID):
            item_id = str(self.item_id)
        else:
            item_id = self.item_id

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

        qty = self.qty

        received_qty = self.received_qty

        waiting_qty = self.waiting_qty

        expected_date: None | str | Unset
        if isinstance(self.expected_date, Unset):
            expected_date = UNSET
        elif isinstance(self.expected_date, datetime.date):
            expected_date = self.expected_date.isoformat()
        else:
            expected_date = self.expected_date

        is_late = self.is_late


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if request_id is not UNSET:
            field_dict["requestId"] = request_id
        if request_code is not UNSET:
            field_dict["requestCode"] = request_code
        if request_status is not UNSET:
            field_dict["requestStatus"] = request_status
        if purchase_order_id is not UNSET:
            field_dict["purchaseOrderId"] = purchase_order_id
        if purchase_order_code is not UNSET:
            field_dict["purchaseOrderCode"] = purchase_order_code
        if purchase_order_status is not UNSET:
            field_dict["purchaseOrderStatus"] = purchase_order_status
        if supplier_name is not UNSET:
            field_dict["supplierName"] = supplier_name
        if item_id is not UNSET:
            field_dict["itemId"] = item_id
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if uom is not UNSET:
            field_dict["uom"] = uom
        if qty is not UNSET:
            field_dict["qty"] = qty
        if received_qty is not UNSET:
            field_dict["receivedQty"] = received_qty
        if waiting_qty is not UNSET:
            field_dict["waitingQty"] = waiting_qty
        if expected_date is not UNSET:
            field_dict["expectedDate"] = expected_date
        if is_late is not UNSET:
            field_dict["isLate"] = is_late

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _request_id = d.pop("requestId", UNSET)
        request_id: UUID | Unset
        if isinstance(_request_id,  Unset):
            request_id = UNSET
        else:
            request_id = UUID(_request_id)




        def _parse_request_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        request_code = _parse_request_code(d.pop("requestCode", UNSET))


        _request_status = d.pop("requestStatus", UNSET)
        request_status: ProjectPurchaseDtoRequestStatus | Unset
        if isinstance(_request_status,  Unset):
            request_status = UNSET
        else:
            request_status = check_project_purchase_dto_request_status(_request_status)




        def _parse_purchase_order_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                purchase_order_id_type_0 = UUID(data)



                return purchase_order_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        purchase_order_id = _parse_purchase_order_id(d.pop("purchaseOrderId", UNSET))


        def _parse_purchase_order_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        purchase_order_code = _parse_purchase_order_code(d.pop("purchaseOrderCode", UNSET))


        def _parse_purchase_order_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        purchase_order_status = _parse_purchase_order_status(d.pop("purchaseOrderStatus", UNSET))


        def _parse_supplier_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        supplier_name = _parse_supplier_name(d.pop("supplierName", UNSET))


        def _parse_item_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                item_id_type_0 = UUID(data)



                return item_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        item_id = _parse_item_id(d.pop("itemId", UNSET))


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


        qty = d.pop("qty", UNSET)

        received_qty = d.pop("receivedQty", UNSET)

        waiting_qty = d.pop("waitingQty", UNSET)

        def _parse_expected_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                expected_date_type_0 = datetime.date.fromisoformat(data)



                return expected_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        expected_date = _parse_expected_date(d.pop("expectedDate", UNSET))


        is_late = d.pop("isLate", UNSET)

        project_purchase_dto = cls(
            request_id=request_id,
            request_code=request_code,
            request_status=request_status,
            purchase_order_id=purchase_order_id,
            purchase_order_code=purchase_order_code,
            purchase_order_status=purchase_order_status,
            supplier_name=supplier_name,
            item_id=item_id,
            product_id=product_id,
            variant_id=variant_id,
            uom=uom,
            qty=qty,
            received_qty=received_qty,
            waiting_qty=waiting_qty,
            expected_date=expected_date,
            is_late=is_late,
        )

        return project_purchase_dto

