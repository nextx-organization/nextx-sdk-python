from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.certificate_summary_dto_status import CertificateSummaryDtoStatus
from ..models.certificate_summary_dto_status import check_certificate_summary_dto_status
from ..types import UNSET, Unset
from typing import cast
from uuid import UUID
import datetime






T = TypeVar("T", bound="CertificateSummaryDto")



@_attrs_define
class CertificateSummaryDto:
    

    id: UUID | Unset = UNSET
    """ Id bản ghi """
    code: None | str | Unset = UNSET
    """ Mã """
    status: CertificateSummaryDtoStatus | Unset = UNSET
    """ Trạng thái """
    product_id: UUID | Unset = UNSET
    """ Id sản phẩm """
    variant_id: None | Unset | UUID = UNSET
    """ Id biến thể sản phẩm """
    product_code: None | str | Unset = UNSET
    """ Mã sản phẩm """
    product_name: None | str | Unset = UNSET
    """ Tên sản phẩm """
    unit_name: None | str | Unset = UNSET
    """ Tên đơn vị tính """
    lot_no: None | str | Unset = UNSET
    """ Số lô """
    mfg_date: datetime.date | None | Unset = UNSET
    """ Ngày sản xuất """
    exp_date: datetime.date | None | Unset = UNSET
    """ Hạn dùng """
    sales_order_id: None | Unset | UUID = UNSET
    """ Id đơn bán hàng """
    sales_order_code: None | str | Unset = UNSET
    """ Mã đơn bán hàng """
    customer_id: None | Unset | UUID = UNSET
    """ Id khách hàng """
    customer_name: None | str | Unset = UNSET
    """ Tên khách hàng """
    qty: float | None | Unset = UNSET
    """ Số lượng """
    issued_at: datetime.datetime | Unset = UNSET
    """ Thời điểm cấp """
    issued_by: None | Unset | UUID = UNSET
    """ Id người cấp """
    emailed_to: None | str | Unset = UNSET
    """ Email đã gửi chứng nhận tới """
    emailed_at: datetime.datetime | None | Unset = UNSET
    """ Thời điểm gửi email """





    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        code: None | str | Unset
        if isinstance(self.code, Unset):
            code = UNSET
        else:
            code = self.code

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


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

        product_code: None | str | Unset
        if isinstance(self.product_code, Unset):
            product_code = UNSET
        else:
            product_code = self.product_code

        product_name: None | str | Unset
        if isinstance(self.product_name, Unset):
            product_name = UNSET
        else:
            product_name = self.product_name

        unit_name: None | str | Unset
        if isinstance(self.unit_name, Unset):
            unit_name = UNSET
        else:
            unit_name = self.unit_name

        lot_no: None | str | Unset
        if isinstance(self.lot_no, Unset):
            lot_no = UNSET
        else:
            lot_no = self.lot_no

        mfg_date: None | str | Unset
        if isinstance(self.mfg_date, Unset):
            mfg_date = UNSET
        elif isinstance(self.mfg_date, datetime.date):
            mfg_date = self.mfg_date.isoformat()
        else:
            mfg_date = self.mfg_date

        exp_date: None | str | Unset
        if isinstance(self.exp_date, Unset):
            exp_date = UNSET
        elif isinstance(self.exp_date, datetime.date):
            exp_date = self.exp_date.isoformat()
        else:
            exp_date = self.exp_date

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

        customer_id: None | str | Unset
        if isinstance(self.customer_id, Unset):
            customer_id = UNSET
        elif isinstance(self.customer_id, UUID):
            customer_id = str(self.customer_id)
        else:
            customer_id = self.customer_id

        customer_name: None | str | Unset
        if isinstance(self.customer_name, Unset):
            customer_name = UNSET
        else:
            customer_name = self.customer_name

        qty: float | None | Unset
        if isinstance(self.qty, Unset):
            qty = UNSET
        else:
            qty = self.qty

        issued_at: str | Unset = UNSET
        if not isinstance(self.issued_at, Unset):
            issued_at = self.issued_at.isoformat()

        issued_by: None | str | Unset
        if isinstance(self.issued_by, Unset):
            issued_by = UNSET
        elif isinstance(self.issued_by, UUID):
            issued_by = str(self.issued_by)
        else:
            issued_by = self.issued_by

        emailed_to: None | str | Unset
        if isinstance(self.emailed_to, Unset):
            emailed_to = UNSET
        else:
            emailed_to = self.emailed_to

        emailed_at: None | str | Unset
        if isinstance(self.emailed_at, Unset):
            emailed_at = UNSET
        elif isinstance(self.emailed_at, datetime.datetime):
            emailed_at = self.emailed_at.isoformat()
        else:
            emailed_at = self.emailed_at


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if id is not UNSET:
            field_dict["id"] = id
        if code is not UNSET:
            field_dict["code"] = code
        if status is not UNSET:
            field_dict["status"] = status
        if product_id is not UNSET:
            field_dict["productId"] = product_id
        if variant_id is not UNSET:
            field_dict["variantId"] = variant_id
        if product_code is not UNSET:
            field_dict["productCode"] = product_code
        if product_name is not UNSET:
            field_dict["productName"] = product_name
        if unit_name is not UNSET:
            field_dict["unitName"] = unit_name
        if lot_no is not UNSET:
            field_dict["lotNo"] = lot_no
        if mfg_date is not UNSET:
            field_dict["mfgDate"] = mfg_date
        if exp_date is not UNSET:
            field_dict["expDate"] = exp_date
        if sales_order_id is not UNSET:
            field_dict["salesOrderId"] = sales_order_id
        if sales_order_code is not UNSET:
            field_dict["salesOrderCode"] = sales_order_code
        if customer_id is not UNSET:
            field_dict["customerId"] = customer_id
        if customer_name is not UNSET:
            field_dict["customerName"] = customer_name
        if qty is not UNSET:
            field_dict["qty"] = qty
        if issued_at is not UNSET:
            field_dict["issuedAt"] = issued_at
        if issued_by is not UNSET:
            field_dict["issuedBy"] = issued_by
        if emailed_to is not UNSET:
            field_dict["emailedTo"] = emailed_to
        if emailed_at is not UNSET:
            field_dict["emailedAt"] = emailed_at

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


        _status = d.pop("status", UNSET)
        status: CertificateSummaryDtoStatus | Unset
        if isinstance(_status,  Unset):
            status = UNSET
        else:
            status = check_certificate_summary_dto_status(_status)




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


        def _parse_product_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_code = _parse_product_code(d.pop("productCode", UNSET))


        def _parse_product_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        product_name = _parse_product_name(d.pop("productName", UNSET))


        def _parse_unit_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        unit_name = _parse_unit_name(d.pop("unitName", UNSET))


        def _parse_lot_no(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        lot_no = _parse_lot_no(d.pop("lotNo", UNSET))


        def _parse_mfg_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                mfg_date_type_0 = datetime.date.fromisoformat(data)



                return mfg_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        mfg_date = _parse_mfg_date(d.pop("mfgDate", UNSET))


        def _parse_exp_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                exp_date_type_0 = datetime.date.fromisoformat(data)



                return exp_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        exp_date = _parse_exp_date(d.pop("expDate", UNSET))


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


        def _parse_customer_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                customer_id_type_0 = UUID(data)



                return customer_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        customer_id = _parse_customer_id(d.pop("customerId", UNSET))


        def _parse_customer_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        customer_name = _parse_customer_name(d.pop("customerName", UNSET))


        def _parse_qty(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        qty = _parse_qty(d.pop("qty", UNSET))


        _issued_at = d.pop("issuedAt", UNSET)
        issued_at: datetime.datetime | Unset
        if isinstance(_issued_at,  Unset):
            issued_at = UNSET
        else:
            issued_at = datetime.datetime.fromisoformat(_issued_at)




        def _parse_issued_by(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                issued_by_type_0 = UUID(data)



                return issued_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        issued_by = _parse_issued_by(d.pop("issuedBy", UNSET))


        def _parse_emailed_to(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        emailed_to = _parse_emailed_to(d.pop("emailedTo", UNSET))


        def _parse_emailed_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                emailed_at_type_0 = datetime.datetime.fromisoformat(data)



                return emailed_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        emailed_at = _parse_emailed_at(d.pop("emailedAt", UNSET))


        certificate_summary_dto = cls(
            id=id,
            code=code,
            status=status,
            product_id=product_id,
            variant_id=variant_id,
            product_code=product_code,
            product_name=product_name,
            unit_name=unit_name,
            lot_no=lot_no,
            mfg_date=mfg_date,
            exp_date=exp_date,
            sales_order_id=sales_order_id,
            sales_order_code=sales_order_code,
            customer_id=customer_id,
            customer_name=customer_name,
            qty=qty,
            issued_at=issued_at,
            issued_by=issued_by,
            emailed_to=emailed_to,
            emailed_at=emailed_at,
        )

        return certificate_summary_dto

