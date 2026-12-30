from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast
from uuid import UUID

if TYPE_CHECKING:
  from ..models.dining_extras import DiningExtras
  from ..models.dining_printing import DiningPrinting





T = TypeVar("T", bound="DiningSettingDto")



@_attrs_define
class DiningSettingDto:
    

    branch_id: UUID | Unset = UNSET
    """ Id chi nhánh """
    service_mode: None | str | Unset = UNSET
    service_charge_pct: float | Unset = UNSET
    qr_mode: None | str | Unset = UNSET
    qr_needs_approval: bool | Unset = UNSET
    void_needs_approval: bool | Unset = UNSET
    reservation_lock_minutes: int | Unset = UNSET
    receipt_footer: None | str | Unset = UNSET
    service_product_id: None | Unset | UUID = UNSET
    price_source: None | str | Unset = UNSET
    shift_source: None | str | Unset = UNSET
    sell_when_out: bool | Unset = UNSET
    extras: DiningExtras | Unset = UNSET
    printing: DiningPrinting | Unset = UNSET





    def to_dict(self) -> dict[str, Any]:
        from ..models.dining_extras import DiningExtras # noqa: PLC0415
        from ..models.dining_printing import DiningPrinting # noqa: PLC0415
        branch_id: str | Unset = UNSET
        if not isinstance(self.branch_id, Unset):
            branch_id = str(self.branch_id)

        service_mode: None | str | Unset
        if isinstance(self.service_mode, Unset):
            service_mode = UNSET
        else:
            service_mode = self.service_mode

        service_charge_pct = self.service_charge_pct

        qr_mode: None | str | Unset
        if isinstance(self.qr_mode, Unset):
            qr_mode = UNSET
        else:
            qr_mode = self.qr_mode

        qr_needs_approval = self.qr_needs_approval

        void_needs_approval = self.void_needs_approval

        reservation_lock_minutes = self.reservation_lock_minutes

        receipt_footer: None | str | Unset
        if isinstance(self.receipt_footer, Unset):
            receipt_footer = UNSET
        else:
            receipt_footer = self.receipt_footer

        service_product_id: None | str | Unset
        if isinstance(self.service_product_id, Unset):
            service_product_id = UNSET
        elif isinstance(self.service_product_id, UUID):
            service_product_id = str(self.service_product_id)
        else:
            service_product_id = self.service_product_id

        price_source: None | str | Unset
        if isinstance(self.price_source, Unset):
            price_source = UNSET
        else:
            price_source = self.price_source

        shift_source: None | str | Unset
        if isinstance(self.shift_source, Unset):
            shift_source = UNSET
        else:
            shift_source = self.shift_source

        sell_when_out = self.sell_when_out

        extras: dict[str, Any] | Unset = UNSET
        if not isinstance(self.extras, Unset):
            extras = self.extras.to_dict()

        printing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.printing, Unset):
            printing = self.printing.to_dict()


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if branch_id is not UNSET:
            field_dict["branchId"] = branch_id
        if service_mode is not UNSET:
            field_dict["serviceMode"] = service_mode
        if service_charge_pct is not UNSET:
            field_dict["serviceChargePct"] = service_charge_pct
        if qr_mode is not UNSET:
            field_dict["qrMode"] = qr_mode
        if qr_needs_approval is not UNSET:
            field_dict["qrNeedsApproval"] = qr_needs_approval
        if void_needs_approval is not UNSET:
            field_dict["voidNeedsApproval"] = void_needs_approval
        if reservation_lock_minutes is not UNSET:
            field_dict["reservationLockMinutes"] = reservation_lock_minutes
        if receipt_footer is not UNSET:
            field_dict["receiptFooter"] = receipt_footer
        if service_product_id is not UNSET:
            field_dict["serviceProductId"] = service_product_id
        if price_source is not UNSET:
            field_dict["priceSource"] = price_source
        if shift_source is not UNSET:
            field_dict["shiftSource"] = shift_source
        if sell_when_out is not UNSET:
            field_dict["sellWhenOut"] = sell_when_out
        if extras is not UNSET:
            field_dict["extras"] = extras
        if printing is not UNSET:
            field_dict["printing"] = printing

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.dining_extras import DiningExtras # noqa: PLC0415
        from ..models.dining_printing import DiningPrinting # noqa: PLC0415
        d = dict(src_dict)
        _branch_id = d.pop("branchId", UNSET)
        branch_id: UUID | Unset
        if isinstance(_branch_id,  Unset):
            branch_id = UNSET
        else:
            branch_id = UUID(_branch_id)




        def _parse_service_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        service_mode = _parse_service_mode(d.pop("serviceMode", UNSET))


        service_charge_pct = d.pop("serviceChargePct", UNSET)

        def _parse_qr_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        qr_mode = _parse_qr_mode(d.pop("qrMode", UNSET))


        qr_needs_approval = d.pop("qrNeedsApproval", UNSET)

        void_needs_approval = d.pop("voidNeedsApproval", UNSET)

        reservation_lock_minutes = d.pop("reservationLockMinutes", UNSET)

        def _parse_receipt_footer(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        receipt_footer = _parse_receipt_footer(d.pop("receiptFooter", UNSET))


        def _parse_service_product_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                service_product_id_type_0 = UUID(data)



                return service_product_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        service_product_id = _parse_service_product_id(d.pop("serviceProductId", UNSET))


        def _parse_price_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        price_source = _parse_price_source(d.pop("priceSource", UNSET))


        def _parse_shift_source(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shift_source = _parse_shift_source(d.pop("shiftSource", UNSET))


        sell_when_out = d.pop("sellWhenOut", UNSET)

        _extras = d.pop("extras", UNSET)
        extras: DiningExtras | Unset
        if isinstance(_extras,  Unset):
            extras = UNSET
        else:
            extras = DiningExtras.from_dict(_extras)




        _printing = d.pop("printing", UNSET)
        printing: DiningPrinting | Unset
        if isinstance(_printing,  Unset):
            printing = UNSET
        else:
            printing = DiningPrinting.from_dict(_printing)




        dining_setting_dto = cls(
            branch_id=branch_id,
            service_mode=service_mode,
            service_charge_pct=service_charge_pct,
            qr_mode=qr_mode,
            qr_needs_approval=qr_needs_approval,
            void_needs_approval=void_needs_approval,
            reservation_lock_minutes=reservation_lock_minutes,
            receipt_footer=receipt_footer,
            service_product_id=service_product_id,
            price_source=price_source,
            shift_source=shift_source,
            sell_when_out=sell_when_out,
            extras=extras,
            printing=printing,
        )

        return dining_setting_dto

