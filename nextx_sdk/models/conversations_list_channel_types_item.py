from typing import Literal

ConversationsListChannelTypesItem = Literal['Email', 'Facebook', 'GoogleShopping', 'Instagram', 'KakaoTalk', 'Lazada', 'Shopee', 'Shopify', 'SupportWidget', 'Telegram', 'TelegramPersonal', 'Threads', 'Tiki', 'TiktokBusiness', 'TiktokLive', 'TiktokPersonal', 'TiktokShop', 'WhatsApp', 'Widget', 'YouTube', 'ZaloOa', 'ZaloPersonal']

CONVERSATIONS_LIST_CHANNEL_TYPES_ITEM_VALUES: set[ConversationsListChannelTypesItem] = { 'Email', 'Facebook', 'GoogleShopping', 'Instagram', 'KakaoTalk', 'Lazada', 'Shopee', 'Shopify', 'SupportWidget', 'Telegram', 'TelegramPersonal', 'Threads', 'Tiki', 'TiktokBusiness', 'TiktokLive', 'TiktokPersonal', 'TiktokShop', 'WhatsApp', 'Widget', 'YouTube', 'ZaloOa', 'ZaloPersonal',  }

def check_conversations_list_channel_types_item(value: str) -> ConversationsListChannelTypesItem:
    if value in CONVERSATIONS_LIST_CHANNEL_TYPES_ITEM_VALUES:
        return value
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONVERSATIONS_LIST_CHANNEL_TYPES_ITEM_VALUES!r}")
