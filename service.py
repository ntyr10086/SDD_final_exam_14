"""應用邏輯：各種情況的檢查與訊息、排序規則、「已完成不能再改」。"""

import ai_parser
import config
import repository


def init():
    repository.create_table()


def create_repair(description, ask_fn=ai_parser.ask_ai):
    """新增報修，回傳要顯示的訊息。測試時可以用 ask_fn 傳入假的 AI。"""
    description = (description or "").strip()
    if not description:
        return "請輸入報修內容。"
    if len(description) > config.MAX_DESCRIPTION_LENGTH:
        return f"描述太長，請在 {config.MAX_DESCRIPTION_LENGTH} 字以內。"

    try:
        reply = ask_fn(description)
    except Exception as error:
        print(f"AI 呼叫失敗：{type(error).__name__}")
        return "AI 暫時無法回應，請稍後再試。"

    result = ai_parser.parse_reply(reply)
    if result["category"] == config.UNKNOWN:
        return "請說明是什麼問題（例如：水電、網路、家具）。"
    if result["building"] == config.UNKNOWN:
        return "請說明在哪一棟（例如：A棟、B棟）。"

    repair_id = repository.insert_repair(
        description=description, status=config.INITIAL_STATUS, **result
    )
    return (
        f"已建立報修單 {repair_id} 號："
        f"{result['building']}{result['category']}（緊急程度：{result['urgency']}）。"
        "維修人員將於 24 小時內聯絡。"
    )


def search_repairs(category=config.ALL):
    """查詢報修單，回傳（排序後的報修單, 訊息）。"""
    repairs = repository.list_repairs(None if category == config.ALL else category)
    repairs.sort(
        key=lambda repair: (config.URGENCIES.index(repair["urgency"]), repair["id"])
    )
    return repairs, "" if repairs else "目前沒有符合的報修單。"


def change_status(repair_id, status):
    """更新處理狀態，回傳要顯示的訊息。"""
    if repair_id is None:
        return "請輸入報修單號。"
    repair_id = int(repair_id)
    repair = repository.get_repair(repair_id)
    if repair is None:
        return f"找不到 {repair_id} 號報修單。"
    if status not in config.STATUSES:
        return "請選擇正確的狀態。"
    if repair["status"] == config.DONE_STATUS:
        return f"{repair_id} 號已完成，不能再修改。"

    repository.update_status(repair_id, status)
    return f"{repair_id} 號狀態已改為 {status}。"
