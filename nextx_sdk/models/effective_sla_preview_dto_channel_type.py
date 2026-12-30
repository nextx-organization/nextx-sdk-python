from typing import Literal

EffectiveSlaPreviewDtoChannelType = Literal['Email', 'Facebook', 'GoogleShopping', 'Instagram', 'KakaoTalk', 'Lazada', 'Shopee', 'Shopify', 'SupportWidget', 'Telegram', 'TelegramPersonal', 'Threads', 'Tiki', 'TiktokBusiness', 'TiktokLive', 'TiktokPersonal', 'TiktokShop', 'WhatsApp', 'Widget', 'YouTube', 'ZaloOa', 'ZaloPersonal']

EFFECTIVE_SLA_PREVIEW_DTO_CHANNEL_TYPE_VALUES: set[EffectiveSlaPreviewDtoChannelType] = { 'Email', 'Facebook', 'GoogleShopping', 'Instagram', 'KakaoTalk', 'Lazada', 'Shopee', 'Shopify', 'SupportWidget', 'Telegram', 'TelegramPersonal', 'Threads', 'Tiki', 'TiktokBusiness', 'TiktokLive', 'TiktokPersonal', 'TiktokShop', 'WhatsApp', 'Widget', 'YouTube', 'ZaloOa', 'ZaloPersonal',  }

def check_effective_sla_preview_dto_channel_type(value: str) -> EffectiveSlaPreviewDtoChannelType:
    if value in EFFECTIVE_SLA_PREVIEW_DTO_CHANNEL_TYPE_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {EFFECTIVE_SLA_PREVIEW_DTO_CHANNEL_TYPE_VALUES!r}")
