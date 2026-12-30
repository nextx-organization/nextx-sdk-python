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






T = TypeVar("T", bound="SalesReconciliationRowDto")



@_attrs_define
class SalesReconciliationRowDto:
    

    ticket_id: UUID | Unset = UNSET
    """ Id vé sân """
    ticket_code: None | str | Unset = UNSET
    """ Mã vé """
    session_date: datetime.date | Unset = UNSET
    """ Ngày chơi """
    branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh """
    product_count: int | Unset = UNSET
    """ Số sản phẩm """
    sales_product_amount: int | Unset = UNSET
    """ Tiền sản phẩm bán kèm, VND """
    sales_sync_status: None | str | Unset = UNSET
    """ Tình trạng chuyển sang Bán hàng: `NONE`, `PENDING`, `SYNCED`, `FAILED` """
    sales_order_id: None | Unset | UUID = UNSET
    """ Id đơn hàng trong Bán hàng """
    sales_order_code: None | str | Unset = UNSET
    """ Mã đơn hàng trong Bán hàng """
    created_at: datetime.datetime | Unset = UNSET
    """ Thời điểm tạo """





    def to_dict(self) -> dict[str, Any]:
        ticket_id: str | Unset = UNSET
        if not isinstance(self.ticket_id, Unset):
            ticket_id = str(self.ticket_id)

        ticket_code: None | str | Unset
        if isinstance(self.ticket_code, Unset):
            ticket_code = UNSET
        else:
            ticket_code = self.ticket_code

        session_date: str | Unset = UNSET
        if not isinstance(self.session_date, Unset):
            session_date = self.session_date.isoformat()

        branch_id: None | str | Unset
        if isinstance(self.branch_id, Unset):
            branch_id = UNSET
        elif isinstance(self.branch_id, UUID):
            branch_id = str(self.branch_id)
        else:
            branch_id = self.branch_id

        product_count = self.product_count

        sales_product_amount = self.sales_product_amount

        sales_sync_status: None | str | Unset
        if isinstance(self.sales_sync_status, Unset):
            sales_sync_status = UNSET
        else:
            sales_sync_status = self.sales_sync_status

        sales_order_id: None | str | Unset
        if isinstance(self.sales_order_id, Unset):
            sales_order_id = UNSET
        elif isinstance(self.sales_order_id, UUID):
            sales_order_id = str(self.sales_order_id)
        else:
            sales_order_id = self.sales_order_id

        sales_order_code: None | str | Unset
        if isinstance(self.sales_order_code, Unset):
            sales_order_code = UNSET
        else:
            sales_order_code = self.sales_order_code

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if ticket_id is not UNSET:
            field_dict["ticketId"] = ticket_id
        if ticket_code is not UNSET:
            field_dict["ticketCode"] = ticket_code
        if session_date is not UNSET:
            field_dict["sessionDate"] = session_date
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if product_count is not UNSET:
            field_dict["productCount"] = product_count
        if sales_product_amount is not UNSET:
            field_dict["salesProductAmount"] = sales_product_amount
        if sales_sync_status is not UNSET:
            field_dict["salesSyncStatus"] = sales_sync_status
        if sales_order_id is not UNSET:
            field_dict["salesOrderId"] = sales_order_id
        if sales_order_code is not UNSET:
            field_dict["salesOrderCode"] = sales_order_code
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _ticket_id = d.pop("ticketId", UNSET)
        ticket_id: UUID | Unset
        if isinstance(_ticket_id,  Unset):
            ticket_id = UNSET
        else:
            ticket_id = UUID(_ticket_id)




        def _parse_ticket_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ticket_code = _parse_ticket_code(d.pop("ticketCode", UNSET))


        _session_date = d.pop("sessionDate", UNSET)
        session_date: datetime.date | Unset
        if isinstance(_session_date,  Unset):
            session_date = UNSET
        else:
            session_date = datetime.date.fromisoformat(_session_date)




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


        product_count = d.pop("productCount", UNSET)

        sales_product_amount = d.pop("salesProductAmount", UNSET)

        def _parse_sales_sync_status(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sales_sync_status = _parse_sales_sync_status(d.pop("salesSyncStatus", UNSET))


        def _parse_sales_order_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                sales_order_id_type_0 = UUID(data)



                return sales_order_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        sales_order_id = _parse_sales_order_id(d.pop("salesOrderId", UNSET))


        def _parse_sales_order_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sales_order_code = _parse_sales_order_code(d.pop("salesOrderCode", UNSET))


        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at,  Unset):
            created_at = UNSET
        else:
            created_at = datetime.datetime.fromisoformat(_created_at)




        sales_reconciliation_row_dto = cls(
            ticket_id=ticket_id,
            ticket_code=ticket_code,
            session_date=session_date,
            branch_id=branch_id,
            product_count=product_count,
            sales_product_amount=sales_product_amount,
            sales_sync_status=sales_sync_status,
            sales_order_id=sales_order_id,
            sales_order_code=sales_order_code,
            created_at=created_at,
        )

        return sales_reconciliation_row_dto

