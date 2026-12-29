from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID






T = TypeVar("T", bound="ReturnPolicyDto")



@_attrs_define
class ReturnPolicyDto:
    

    quantity_days: int | Unset = UNSET
    variant_days: int | Unset = UNSET
    serial_days: int | Unset = UNSET
    lot_days: int | Unset = UNSET
    service_days: int | Unset = UNSET
    kit_days: int | Unset = UNSET
    qc_serial: bool | Unset = UNSET
    qc_lot: bool | Unset = UNSET
    qc_variant: bool | Unset = UNSET
    qc_quantity: bool | Unset = UNSET
    qc_kit: bool | Unset = UNSET
    receiving_mode: None | str | Unset = UNSET
    receiving_branch_id: None | Unset | UUID = UNSET
    """ Id chi nhánh nhận hàng trả """
    defect_branch_id: None | Unset | UUID = UNSET





    def to_dict(self) -> dict[str, Any]:
        quantity_days = self.quantity_days

        variant_days = self.variant_days

        serial_days = self.serial_days

        lot_days = self.lot_days

        service_days = self.service_days

        kit_days = self.kit_days

        qc_serial = self.qc_serial

        qc_lot = self.qc_lot

        qc_variant = self.qc_variant

        qc_quantity = self.qc_quantity

        qc_kit = self.qc_kit

        receiving_mode: None | str | Unset
        if isinstance(self.receiving_mode, Unset):
            receiving_mode = UNSET
        else:
            receiving_mode = self.receiving_mode

        receiving_branch_id: None | str | Unset
        if isinstance(self.receiving_branch_id, Unset):
            receiving_branch_id = UNSET
        elif isinstance(self.receiving_branch_id, UUID):
            receiving_branch_id = str(self.receiving_branch_id)
        else:
            receiving_branch_id = self.receiving_branch_id

        defect_branch_id: None | str | Unset
        if isinstance(self.defect_branch_id, Unset):
            defect_branch_id = UNSET
        elif isinstance(self.defect_branch_id, UUID):
            defect_branch_id = str(self.defect_branch_id)
        else:
            defect_branch_id = self.defect_branch_id


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if quantity_days is not UNSET:
            field_dict["quantityDays"] = quantity_days
        if variant_days is not UNSET:
            field_dict["variantDays"] = variant_days
        if serial_days is not UNSET:
            field_dict["serialDays"] = serial_days
        if lot_days is not UNSET:
            field_dict["lotDays"] = lot_days
        if service_days is not UNSET:
            field_dict["serviceDays"] = service_days
        if kit_days is not UNSET:
            field_dict["kitDays"] = kit_days
        if qc_serial is not UNSET:
            field_dict["qcSerial"] = qc_serial
        if qc_lot is not UNSET:
            field_dict["qcLot"] = qc_lot
        if qc_variant is not UNSET:
            field_dict["qcVariant"] = qc_variant
        if qc_quantity is not UNSET:
            field_dict["qcQuantity"] = qc_quantity
        if qc_kit is not UNSET:
            field_dict["qcKit"] = qc_kit
        if receiving_mode is not UNSET:
            field_dict["receivingMode"] = receiving_mode
        if receiving_branch_id is not UNSET:
            field_dict["receivingBranchId"] = receiving_branch_id
        if defect_branch_id is not UNSET:
            field_dict["defectBranchId"] = defect_branch_id

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        quantity_days = d.pop("quantityDays", UNSET)

        variant_days = d.pop("variantDays", UNSET)

        serial_days = d.pop("serialDays", UNSET)

        lot_days = d.pop("lotDays", UNSET)

        service_days = d.pop("serviceDays", UNSET)

        kit_days = d.pop("kitDays", UNSET)

        qc_serial = d.pop("qcSerial", UNSET)

        qc_lot = d.pop("qcLot", UNSET)

        qc_variant = d.pop("qcVariant", UNSET)

        qc_quantity = d.pop("qcQuantity", UNSET)

        qc_kit = d.pop("qcKit", UNSET)

        def _parse_receiving_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receiving_mode = _parse_receiving_mode(d.pop("receivingMode", UNSET))


        def _parse_receiving_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                receiving_branch_id_type_0 = UUID(data)



                return receiving_branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        receiving_branch_id = _parse_receiving_branch_id(d.pop("receivingBranchId", UNSET))


        def _parse_defect_branch_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                defect_branch_id_type_0 = UUID(data)



                return defect_branch_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        defect_branch_id = _parse_defect_branch_id(d.pop("defectBranchId", UNSET))


        return_policy_dto = cls(
            quantity_days=quantity_days,
            variant_days=variant_days,
            serial_days=serial_days,
            lot_days=lot_days,
            service_days=service_days,
            kit_days=kit_days,
            qc_serial=qc_serial,
            qc_lot=qc_lot,
            qc_variant=qc_variant,
            qc_quantity=qc_quantity,
            qc_kit=qc_kit,
            receiving_mode=receiving_mode,
            receiving_branch_id=receiving_branch_id,
            defect_branch_id=defect_branch_id,
        )

        return return_policy_dto

