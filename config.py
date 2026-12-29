"""設定：各種清單、字數上限、模型名稱、資料庫檔名。這裡不放任何邏輯。"""

CATEGORIES = [
    "水電",
    "網路",
    "家具",
    "熱水器",
    "照明",
    "門鎖",
    "冷氣",
    "其他",
]
URGENCIES = ["高", "中", "低"]
BUILDINGS = ["A棟", "B棟", "C棟"]
STATUSES = ["待處理", "處理中", "已完成"]

DEFAULT_URGENCY = "中"
INITIAL_STATUS = "待處理"
DONE_STATUS = "已完成"

UNKNOWN = "未知"
ALL = "全部"

MAX_DESCRIPTION_LENGTH = 300
MODEL_NAME = "openai/gpt-oss-20b"
DB_FILE = "repairs.db"
