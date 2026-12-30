from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.inspection_line_dto import InspectionLineDto
  from ..models.inspection_summary_dto import InspectionSummaryDto
  from ..models.supplier_declaration import SupplierDeclaration





T = TypeVar("T", bound="InspectionDto")



@_attrs_define
class InspectionDto:
    

    summary: InspectionSummaryDto | Unset = UNSET
    lines: list[InspectionLineDto] | None | Unset = UNSET
    """ Kết quả từng tiêu chí """
    note: None | str | Unset = UNSET
    """ Ghi chú """
    supplier_certificate_no: None | str | Unset = UNSET
    """ Số chứng nhận của nhà cung cấp """
    supplier_declarations: list[SupplierDeclaration] | None | Unset = UNSET
    """ Kết quả nhà cung cấp tự khai """





    def to_dict(self) -> dict[str, Any]:
        from ..models.inspection_line_dto import InspectionLineDto # noqa: PLC0415
        from ..models.inspection_summary_dto import InspectionSummaryDto # noqa: PLC0415
        from ..models.supplier_declaration import SupplierDeclaration # noqa: PLC0415
        summary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.summary, Unset):
            summary = self.summary.to_dict()

        lines: list[dict[str, Any]] | None | Unset
        if isinstance(self.lines, Unset):
            lines = UNSET
        elif isinstance(self.lines, list):
            lines = []
            for lines_type_0_item_data in self.lines:
                lines_type_0_item = lines_type_0_item_data.to_dict()
                lines.append(lines_type_0_item)


        else:
            lines = self.lines

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        supplier_certificate_no: None | str | Unset
        if isinstance(self.supplier_certificate_no, Unset):
            supplier_certificate_no = UNSET
        else:
            supplier_certificate_no = self.supplier_certificate_no

        supplier_declarations: list[dict[str, Any]] | None | Unset
        if isinstance(self.supplier_declarations, Unset):
            supplier_declarations = UNSET
        elif isinstance(self.supplier_declarations, list):
            supplier_declarations = []
            for supplier_declarations_type_0_item_data in self.supplier_declarations:
                supplier_declarations_type_0_item = supplier_declarations_type_0_item_data.to_dict()
                supplier_declarations.append(supplier_declarations_type_0_item)


        else:
            supplier_declarations = self.supplier_declarations


        field_dict: dict[str, Any] = {}

        field_dict.update({
        })
        if summary is not UNSET:
            field_dict["summary"] = summary
        if lines is not UNSET:
            field_dict["lines"] = lines
        if note is not UNSET:
            field_dict["note"] = note
        if supplier_certificate_no is not UNSET:
            field_dict["supplierCertificateNo"] = supplier_certificate_no
        if supplier_declarations is not UNSET:
            field_dict["supplierDeclarations"] = supplier_declarations

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.inspection_line_dto import InspectionLineDto # noqa: PLC0415
        from ..models.inspection_summary_dto import InspectionSummaryDto # noqa: PLC0415
        from ..models.supplier_declaration import SupplierDeclaration # noqa: PLC0415
        d = dict(src_dict)
        _summary = d.pop("summary", UNSET)
        summary: InspectionSummaryDto | Unset
        if isinstance(_summary,  Unset):
            summary = UNSET
        else:
            summary = InspectionSummaryDto.from_dict(_summary)




        def _parse_lines(data: object) -> list[InspectionLineDto] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                lines_type_0 = []
                _lines_type_0 = data
                for lines_type_0_item_data in (_lines_type_0):
                    lines_type_0_item = InspectionLineDto.from_dict(lines_type_0_item_data)



                    lines_type_0.append(lines_type_0_item)

                return lines_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[InspectionLineDto] | None | Unset, data)

        lines = _parse_lines(d.pop("lines", UNSET))


        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))


        def _parse_supplier_certificate_no(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        supplier_certificate_no = _parse_supplier_certificate_no(d.pop("supplierCertificateNo", UNSET))


        def _parse_supplier_declarations(data: object) -> list[SupplierDeclaration] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                supplier_declarations_type_0 = []
                _supplier_declarations_type_0 = data
                for supplier_declarations_type_0_item_data in (_supplier_declarations_type_0):
                    supplier_declarations_type_0_item = SupplierDeclaration.from_dict(supplier_declarations_type_0_item_data)



                    supplier_declarations_type_0.append(supplier_declarations_type_0_item)

                return supplier_declarations_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[SupplierDeclaration] | None | Unset, data)

        supplier_declarations = _parse_supplier_declarations(d.pop("supplierDeclarations", UNSET))


        inspection_dto = cls(
            summary=summary,
            lines=lines,
            note=note,
            supplier_certificate_no=supplier_certificate_no,
            supplier_declarations=supplier_declarations,
        )

        return inspection_dto

