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

if TYPE_CHECKING:
  from ..models.body_photo_input import BodyPhotoInput





T = TypeVar("T", bound="RecordBodyMeasurementRequest")



@_attrs_define
class RecordBodyMeasurementRequest:
    

    measured_at: datetime.datetime
    """ Thời điểm đo """
    measured_by: None | UUID
    """ Id người đo """
    source: None | str
    """ Nguồn """
    weight_kg: float | Unset = UNSET
    """ Cân nặng, kg """
    height_cm: float | None | Unset = UNSET
    """ Chiều cao, cm """
    body_fat_pct: float | None | Unset = UNSET
    """ Tỷ lệ mỡ cơ thể, % """
    body_fat_kg: float | None | Unset = UNSET
    """ Khối lượng mỡ, kg """
    skeletal_muscle_mass_kg: float | None | Unset = UNSET
    """ Khối lượng cơ xương, kg """
    muscle_mass_kg: float | None | Unset = UNSET
    """ Khối lượng cơ, kg """
    total_body_water_kg: float | None | Unset = UNSET
    """ Lượng nước trong cơ thể, kg """
    visc_fat_level: int | None | Unset = UNSET
    """ Mức mỡ nội tạng """
    bmr_kcal: int | None | Unset = UNSET
    """ Năng lượng cơ thể tiêu hao khi nghỉ, kcal một ngày """
    inbody_score: int | None | Unset = UNSET
    """ Điểm InBody """
    notes: None | str | Unset = UNSET
    """ Ghi chú """
    photo_keys: list[str] | None | Unset = UNSET
    """ Khoá các ảnh đã tải lên """
    photos: list[BodyPhotoInput] | None | Unset = UNSET
    """ Danh sách ảnh """
    waist_cm: float | None | Unset = UNSET
    """ Vòng eo, cm """
    abdomen_cm: float | None | Unset = UNSET
    """ Vòng bụng, cm """
    hip_cm: float | None | Unset = UNSET
    """ Vòng mông, cm """
    chest_cm: float | None | Unset = UNSET
    """ Vòng ngực, cm """
    arm_cm: float | None | Unset = UNSET
    """ Vòng tay, cm """
    thigh_cm: float | None | Unset = UNSET
    """ Vòng đùi, cm """
    scan_photo_key: None | str | Unset = UNSET
    """ Khoá ảnh phiếu đo đã tải lên """
    neck_cm: float | None | Unset = UNSET
    """ Vòng cổ, cm """
    shoulder_cm: float | None | Unset = UNSET
    """ Vòng vai, cm """
    calf_cm: float | None | Unset = UNSET
    """ Vòng bắp chân, cm """





    def to_dict(self) -> dict[str, Any]:
        from ..models.body_photo_input import BodyPhotoInput # noqa: PLC0415
        measured_at = self.measured_at.isoformat()

        measured_by: None | str
        if isinstance(self.measured_by, UUID):
            measured_by = str(self.measured_by)
        else:
            measured_by = self.measured_by

        source: None | str
        source = self.source

        weight_kg = self.weight_kg

        height_cm: float | None | Unset
        if isinstance(self.height_cm, Unset):
            height_cm = UNSET
        else:
            height_cm = self.height_cm

        body_fat_pct: float | None | Unset
        if isinstance(self.body_fat_pct, Unset):
            body_fat_pct = UNSET
        else:
            body_fat_pct = self.body_fat_pct

        body_fat_kg: float | None | Unset
        if isinstance(self.body_fat_kg, Unset):
            body_fat_kg = UNSET
        else:
            body_fat_kg = self.body_fat_kg

        skeletal_muscle_mass_kg: float | None | Unset
        if isinstance(self.skeletal_muscle_mass_kg, Unset):
            skeletal_muscle_mass_kg = UNSET
        else:
            skeletal_muscle_mass_kg = self.skeletal_muscle_mass_kg

        muscle_mass_kg: float | None | Unset
        if isinstance(self.muscle_mass_kg, Unset):
            muscle_mass_kg = UNSET
        else:
            muscle_mass_kg = self.muscle_mass_kg

        total_body_water_kg: float | None | Unset
        if isinstance(self.total_body_water_kg, Unset):
            total_body_water_kg = UNSET
        else:
            total_body_water_kg = self.total_body_water_kg

        visc_fat_level: int | None | Unset
        if isinstance(self.visc_fat_level, Unset):
            visc_fat_level = UNSET
        else:
            visc_fat_level = self.visc_fat_level

        bmr_kcal: int | None | Unset
        if isinstance(self.bmr_kcal, Unset):
            bmr_kcal = UNSET
        else:
            bmr_kcal = self.bmr_kcal

        inbody_score: int | None | Unset
        if isinstance(self.inbody_score, Unset):
            inbody_score = UNSET
        else:
            inbody_score = self.inbody_score

        notes: None | str | Unset
        if isinstance(self.notes, Unset):
            notes = UNSET
        else:
            notes = self.notes

        photo_keys: list[str] | None | Unset
        if isinstance(self.photo_keys, Unset):
            photo_keys = UNSET
        elif isinstance(self.photo_keys, list):
            photo_keys = self.photo_keys


        else:
            photo_keys = self.photo_keys

        photos: list[dict[str, Any]] | None | Unset
        if isinstance(self.photos, Unset):
            photos = UNSET
        elif isinstance(self.photos, list):
            photos = []
            for photos_type_0_item_data in self.photos:
                photos_type_0_item = photos_type_0_item_data.to_dict()
                photos.append(photos_type_0_item)


        else:
            photos = self.photos

        waist_cm: float | None | Unset
        if isinstance(self.waist_cm, Unset):
            waist_cm = UNSET
        else:
            waist_cm = self.waist_cm

        abdomen_cm: float | None | Unset
        if isinstance(self.abdomen_cm, Unset):
            abdomen_cm = UNSET
        else:
            abdomen_cm = self.abdomen_cm

        hip_cm: float | None | Unset
        if isinstance(self.hip_cm, Unset):
            hip_cm = UNSET
        else:
            hip_cm = self.hip_cm

        chest_cm: float | None | Unset
        if isinstance(self.chest_cm, Unset):
            chest_cm = UNSET
        else:
            chest_cm = self.chest_cm

        arm_cm: float | None | Unset
        if isinstance(self.arm_cm, Unset):
            arm_cm = UNSET
        else:
            arm_cm = self.arm_cm

        thigh_cm: float | None | Unset
        if isinstance(self.thigh_cm, Unset):
            thigh_cm = UNSET
        else:
            thigh_cm = self.thigh_cm

        scan_photo_key: None | str | Unset
        if isinstance(self.scan_photo_key, Unset):
            scan_photo_key = UNSET
        else:
            scan_photo_key = self.scan_photo_key

        neck_cm: float | None | Unset
        if isinstance(self.neck_cm, Unset):
            neck_cm = UNSET
        else:
            neck_cm = self.neck_cm

        shoulder_cm: float | None | Unset
        if isinstance(self.shoulder_cm, Unset):
            shoulder_cm = UNSET
        else:
            shoulder_cm = self.shoulder_cm

        calf_cm: float | None | Unset
        if isinstance(self.calf_cm, Unset):
            calf_cm = UNSET
        else:
            calf_cm = self.calf_cm


        field_dict: dict[str, Any] = {}

        field_dict.update({
            "measuredAt": measured_at,
            "measuredBy": measured_by,
            "source": source,
        })
        if weight_kg is not UNSET:
            field_dict["weightKg"] = weight_kg
        if height_cm is not UNSET:
            field_dict["heightCm"] = height_cm
        if body_fat_pct is not UNSET:
            field_dict["bodyFatPct"] = body_fat_pct
        if body_fat_kg is not UNSET:
            field_dict["bodyFatKg"] = body_fat_kg
        if skeletal_muscle_mass_kg is not UNSET:
            field_dict["skeletalMuscleMassKg"] = skeletal_muscle_mass_kg
        if muscle_mass_kg is not UNSET:
            field_dict["muscleMassKg"] = muscle_mass_kg
        if total_body_water_kg is not UNSET:
            field_dict["totalBodyWaterKg"] = total_body_water_kg
        if visc_fat_level is not UNSET:
            field_dict["viscFatLevel"] = visc_fat_level
        if bmr_kcal is not UNSET:
            field_dict["bmrKcal"] = bmr_kcal
        if inbody_score is not UNSET:
            field_dict["inbodyScore"] = inbody_score
        if notes is not UNSET:
            field_dict["notes"] = notes
        if photo_keys is not UNSET:
            field_dict["photoKeys"] = photo_keys
        if photos is not UNSET:
            field_dict["photos"] = photos
        if waist_cm is not UNSET:
            field_dict["waistCm"] = waist_cm
        if abdomen_cm is not UNSET:
            field_dict["abdomenCm"] = abdomen_cm
        if hip_cm is not UNSET:
            field_dict["hipCm"] = hip_cm
        if chest_cm is not UNSET:
            field_dict["chestCm"] = chest_cm
        if arm_cm is not UNSET:
            field_dict["armCm"] = arm_cm
        if thigh_cm is not UNSET:
            field_dict["thighCm"] = thigh_cm
        if scan_photo_key is not UNSET:
            field_dict["scanPhotoKey"] = scan_photo_key
        if neck_cm is not UNSET:
            field_dict["neckCm"] = neck_cm
        if shoulder_cm is not UNSET:
            field_dict["shoulderCm"] = shoulder_cm
        if calf_cm is not UNSET:
            field_dict["calfCm"] = calf_cm

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.body_photo_input import BodyPhotoInput # noqa: PLC0415
        d = dict(src_dict)
        measured_at = datetime.datetime.fromisoformat(d.pop("measuredAt"))




        def _parse_measured_by(data: object) -> None | UUID:
            if data is None:
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                measured_by_type_0 = UUID(data)



                return measured_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | UUID, data)

        measured_by = _parse_measured_by(d.pop("measuredBy"))


        def _parse_source(data: object) -> None | str:
            if data is None:
                return data
            return cast(None | str, data)

        source = _parse_source(d.pop("source"))


        weight_kg = d.pop("weightKg", UNSET)

        def _parse_height_cm(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        height_cm = _parse_height_cm(d.pop("heightCm", UNSET))


        def _parse_body_fat_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        body_fat_pct = _parse_body_fat_pct(d.pop("bodyFatPct", UNSET))


        def _parse_body_fat_kg(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        body_fat_kg = _parse_body_fat_kg(d.pop("bodyFatKg", UNSET))


        def _parse_skeletal_muscle_mass_kg(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        skeletal_muscle_mass_kg = _parse_skeletal_muscle_mass_kg(d.pop("skeletalMuscleMassKg", UNSET))


        def _parse_muscle_mass_kg(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        muscle_mass_kg = _parse_muscle_mass_kg(d.pop("muscleMassKg", UNSET))


        def _parse_total_body_water_kg(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        total_body_water_kg = _parse_total_body_water_kg(d.pop("totalBodyWaterKg", UNSET))


        def _parse_visc_fat_level(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        visc_fat_level = _parse_visc_fat_level(d.pop("viscFatLevel", UNSET))


        def _parse_bmr_kcal(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        bmr_kcal = _parse_bmr_kcal(d.pop("bmrKcal", UNSET))


        def _parse_inbody_score(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        inbody_score = _parse_inbody_score(d.pop("inbodyScore", UNSET))


        def _parse_notes(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        notes = _parse_notes(d.pop("notes", UNSET))


        def _parse_photo_keys(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                photo_keys_type_0 = cast(list[str], data)

                return photo_keys_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        photo_keys = _parse_photo_keys(d.pop("photoKeys", UNSET))


        def _parse_photos(data: object) -> list[BodyPhotoInput] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                photos_type_0 = []
                _photos_type_0 = data
                for photos_type_0_item_data in (_photos_type_0):
                    photos_type_0_item = BodyPhotoInput.from_dict(photos_type_0_item_data)



                    photos_type_0.append(photos_type_0_item)

                return photos_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[BodyPhotoInput] | None | Unset, data)

        photos = _parse_photos(d.pop("photos", UNSET))


        def _parse_waist_cm(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        waist_cm = _parse_waist_cm(d.pop("waistCm", UNSET))


        def _parse_abdomen_cm(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        abdomen_cm = _parse_abdomen_cm(d.pop("abdomenCm", UNSET))


        def _parse_hip_cm(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        hip_cm = _parse_hip_cm(d.pop("hipCm", UNSET))


        def _parse_chest_cm(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        chest_cm = _parse_chest_cm(d.pop("chestCm", UNSET))


        def _parse_arm_cm(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        arm_cm = _parse_arm_cm(d.pop("armCm", UNSET))


        def _parse_thigh_cm(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        thigh_cm = _parse_thigh_cm(d.pop("thighCm", UNSET))


        def _parse_scan_photo_key(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        scan_photo_key = _parse_scan_photo_key(d.pop("scanPhotoKey", UNSET))


        def _parse_neck_cm(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        neck_cm = _parse_neck_cm(d.pop("neckCm", UNSET))


        def _parse_shoulder_cm(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        shoulder_cm = _parse_shoulder_cm(d.pop("shoulderCm", UNSET))


        def _parse_calf_cm(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        calf_cm = _parse_calf_cm(d.pop("calfCm", UNSET))


        record_body_measurement_request = cls(
            measured_at=measured_at,
            measured_by=measured_by,
            source=source,
            weight_kg=weight_kg,
            height_cm=height_cm,
            body_fat_pct=body_fat_pct,
            body_fat_kg=body_fat_kg,
            skeletal_muscle_mass_kg=skeletal_muscle_mass_kg,
            muscle_mass_kg=muscle_mass_kg,
            total_body_water_kg=total_body_water_kg,
            visc_fat_level=visc_fat_level,
            bmr_kcal=bmr_kcal,
            inbody_score=inbody_score,
            notes=notes,
            photo_keys=photo_keys,
            photos=photos,
            waist_cm=waist_cm,
            abdomen_cm=abdomen_cm,
            hip_cm=hip_cm,
            chest_cm=chest_cm,
            arm_cm=arm_cm,
            thigh_cm=thigh_cm,
            scan_photo_key=scan_photo_key,
            neck_cm=neck_cm,
            shoulder_cm=shoulder_cm,
            calf_cm=calf_cm,
        )

        return record_body_measurement_request

