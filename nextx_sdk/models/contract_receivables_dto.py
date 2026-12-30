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
  from ..models.contract_receivable_schedule_dto import ContractReceivableScheduleDto





T = TypeVar("T", bound="ContractReceivablesDto")



@_attrs_define
class ContractReceivablesDto:
    

    contract_id: UUID | Unset = UNSET
    """ Id hợp đồng """
    contract_code: None | str | Unset = UNSET
    """ Mã hợp đồng """
    contract_value: float | Unset = UNSET
    """ Giá trị hợp đồng, VND """
    total_issued: float | Unset = UNSET
    """ Tổng tiền các đợt đã phát hành, VND """
    total_pending: float | Unset = UNSET
    """ Tổng tiền các đợt đang chờ, VND """
    schedules: list[ContractReceivableScheduleDto] | None | Unset = UNSET
    """ Các đợt thanh toán """
    total_paid: float | Unset = UNSET
    """ Tổng đã trả, VND """





    def to_dict(self) -> dict[str, Any]:
        from ..models.contract_receivable_schedule_dto import ContractReceivableScheduleDto # noqa: PLC0415
        contract_id: str | Unset = UNSET
        if not isinstance(self.contract_id, Unset):
            contract_id = str(self.contract_id)

        contract_code: None | str | Unset
        if isinstance(self.contract_code, Unset):
            contract_code = UNSET
        else:
            contract_code = self.contract_code

        contract_value = self.contract_value

        total_issued = self.total_issued

        total_pending = self.total_pending

        schedules: list[dict[str, Any]] | None | Unset
        if isinstance(self.schedules, Unset):
            schedules = UNSET
        elif isinstance(self.schedules, list):
            schedules = []
            for schedules_type_0_item_data in self.schedules:
                schedules_type_0_item = schedules_type_0_item_data.to_dict()
                schedules.append(schedules_type_0_item)


        else:
            schedules = self.schedules

        total_paid = self.total_paid


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if contract_code is not UNSET:
            field_dict["contractCode"] = contract_code
        if contract_value is not UNSET:
            field_dict["contractValue"] = contract_value
        if total_issued is not UNSET:
            field_dict["totalIssued"] = total_issued
        if total_pending is not UNSET:
            field_dict["totalPending"] = total_pending
        if schedules is not UNSET:
            field_dict["schedules"] = schedules
        if total_paid is not UNSET:
            field_dict["totalPaid"] = total_paid

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contract_receivable_schedule_dto import ContractReceivableScheduleDto # noqa: PLC0415
        d = dict(src_dict)
        _contract_id = d.pop("contractId", UNSET)
        contract_id: UUID | Unset
        if isinstance(_contract_id,  Unset):
            contract_id = UNSET
        else:
            contract_id = UUID(_contract_id)




        def _parse_contract_code(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contract_code = _parse_contract_code(d.pop("contractCode", UNSET))


        contract_value = d.pop("contractValue", UNSET)

        total_issued = d.pop("totalIssued", UNSET)

        total_pending = d.pop("totalPending", UNSET)

        def _parse_schedules(data: object) -> list[ContractReceivableScheduleDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                schedules_type_0 = []
                _schedules_type_0 = data
                for schedules_type_0_item_data in (_schedules_type_0):
                    schedules_type_0_item = ContractReceivableScheduleDto.from_dict(schedules_type_0_item_data)



                    schedules_type_0.append(schedules_type_0_item)

                return schedules_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[ContractReceivableScheduleDto] | None | Unset, data)

        schedules = _parse_schedules(d.pop("schedules", UNSET))


        total_paid = d.pop("totalPaid", UNSET)

        contract_receivables_dto = cls(
            contract_id=contract_id,
            contract_code=contract_code,
            contract_value=contract_value,
            total_issued=total_issued,
            total_pending=total_pending,
            schedules=schedules,
            total_paid=total_paid,
        )

        return contract_receivables_dto

