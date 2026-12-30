from typing import Literal

MrpSettingsDtoLotPickRule = Literal['FEFO', 'FIFO']

MRP_SETTINGS_DTO_LOT_PICK_RULE_VALUES: set[MrpSettingsDtoLotPickRule] = { 'FEFO', 'FIFO',  }

def check_mrp_settings_dto_lot_pick_rule(value: str) -> MrpSettingsDtoLotPickRule:
    if value in MRP_SETTINGS_DTO_LOT_PICK_RULE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {MRP_SETTINGS_DTO_LOT_PICK_RULE_VALUES!r}")
