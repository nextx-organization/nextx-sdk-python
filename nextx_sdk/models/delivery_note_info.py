from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.delivery_note_info_kind import check_delivery_note_info_kind
from ..models.delivery_note_info_kind import DeliveryNoteInfoKind
from ..types import UNSET, Unset
from typing import cast
import datetime






T = TypeVar("T", bound="DeliveryNoteInfo")



@_attrs_define
class DeliveryNoteInfo:
    

    kind: DeliveryNoteInfoKind
    """ Loại """
    order_no: None | str | Unset = UNSET
    """ Số lệnh điều động """
    order_date: datetime.date | None | Unset = UNSET
    """ Ngày đặt hàng """
    order_issuer: None | str | Unset = UNSET
    """ Người ra lệnh điều động """
    purpose: None | str | Unset = UNSET
    """ Mục đích """
    transporter: None | str | Unset = UNSET
    """ Người vận chuyển """
    vehicle: None | str | Unset = UNSET
    """ Phương tiện """
    transport_contract_no: None | str | Unset = UNSET
    """ Số hợp đồng vận chuyển """
    exporter_name: None | str | Unset = UNSET
    """ Người xuất hàng """
    export_warehouse: None | str | Unset = UNSET
    """ Kho xuất """
    import_warehouse: None | str | Unset = UNSET
    """ Kho nhập """





    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        order_no: None | str | Unset
        if isinstance(self.order_no, Unset):
            order_no = UNSET
        else:
            order_no = self.order_no

        order_date: None | str | Unset
        if isinstance(self.order_date, Unset):
            order_date = UNSET
        elif isinstance(self.order_date, datetime.date):
            order_date = self.order_date.isoformat()
        else:
            order_date = self.order_date

        order_issuer: None | str | Unset
        if isinstance(self.order_issuer, Unset):
            order_issuer = UNSET
        else:
            order_issuer = self.order_issuer

        purpose: None | str | Unset
        if isinstance(self.purpose, Unset):
            purpose = UNSET
        else:
            purpose = self.purpose

        transporter: None | str | Unset
        if isinstance(self.transporter, Unset):
            transporter = UNSET
        else:
            transporter = self.transporter

        vehicle: None | str | Unset
        if isinstance(self.vehicle, Unset):
            vehicle = UNSET
        else:
            vehicle = self.vehicle

        transport_contract_no: None | str | Unset
        if isinstance(self.transport_contract_no, Unset):
            transport_contract_no = UNSET
        else:
            transport_contract_no = self.transport_contract_no

        exporter_name: None | str | Unset
        if isinstance(self.exporter_name, Unset):
            exporter_name = UNSET
        else:
            exporter_name = self.exporter_name

        export_warehouse: None | str | Unset
        if isinstance(self.export_warehouse, Unset):
            export_warehouse = UNSET
        else:
            export_warehouse = self.export_warehouse

        import_warehouse: None | str | Unset
        if isinstance(self.import_warehouse, Unset):
            import_warehouse = UNSET
        else:
            import_warehouse = self.import_warehouse


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "kind": kind,
        })
        if order_no is not UNSET:
            field_dict["orderNo"] = order_no
        if order_date is not UNSET:
            field_dict["orderDate"] = order_date
        if order_issuer is not UNSET:
            field_dict["orderIssuer"] = order_issuer
        if purpose is not UNSET:
            field_dict["purpose"] = purpose
        if transporter is not UNSET:
            field_dict["transporter"] = transporter
        if vehicle is not UNSET:
            field_dict["vehicle"] = vehicle
        if transport_contract_no is not UNSET:
            field_dict["transportContractNo"] = transport_contract_no
        if exporter_name is not UNSET:
            field_dict["exporterName"] = exporter_name
        if export_warehouse is not UNSET:
            field_dict["exportWarehouse"] = export_warehouse
        if import_warehouse is not UNSET:
            field_dict["importWarehouse"] = import_warehouse

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        kind = check_delivery_note_info_kind(d.pop("kind"))




        def _parse_order_no(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_no = _parse_order_no(d.pop("orderNo", UNSET))


        def _parse_order_date(data: object) -> datetime.date | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                order_date_type_0 = datetime.date.fromisoformat(data)



                return order_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.date | None | Unset, data)

        order_date = _parse_order_date(d.pop("orderDate", UNSET))


        def _parse_order_issuer(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        order_issuer = _parse_order_issuer(d.pop("orderIssuer", UNSET))


        def _parse_purpose(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        purpose = _parse_purpose(d.pop("purpose", UNSET))


        def _parse_transporter(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        transporter = _parse_transporter(d.pop("transporter", UNSET))


        def _parse_vehicle(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        vehicle = _parse_vehicle(d.pop("vehicle", UNSET))


        def _parse_transport_contract_no(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        transport_contract_no = _parse_transport_contract_no(d.pop("transportContractNo", UNSET))


        def _parse_exporter_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        exporter_name = _parse_exporter_name(d.pop("exporterName", UNSET))


        def _parse_export_warehouse(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        export_warehouse = _parse_export_warehouse(d.pop("exportWarehouse", UNSET))


        def _parse_import_warehouse(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        import_warehouse = _parse_import_warehouse(d.pop("importWarehouse", UNSET))


        delivery_note_info = cls(
            kind=kind,
            order_no=order_no,
            order_date=order_date,
            order_issuer=order_issuer,
            purpose=purpose,
            transporter=transporter,
            vehicle=vehicle,
            transport_contract_no=transport_contract_no,
            exporter_name=exporter_name,
            export_warehouse=export_warehouse,
            import_warehouse=import_warehouse,
        )

        return delivery_note_info

