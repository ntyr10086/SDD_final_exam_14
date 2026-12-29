"""介面：Gradio 畫面，分成新增報修、查詢報修單、更新狀態三區。"""

import gradio as gr

import config
import service

COLUMNS = {
    "id": "單號",
    "description": "描述",
    "category": "類別",
    "urgency": "緊急程度",
    "building": "棟別",
    "status": "狀態",
}


def show_repairs(category):
    repairs, message = service.search_repairs(category)
    return [[repair[key] for key in COLUMNS] for repair in repairs], message


def build_ui():
    with gr.Blocks(title="AI 宿舍報修系統") as demo:
        gr.Markdown("使用說明：用一句話描述問題和棟別，系統會自動建立報修單。")
        gr.Markdown("# AI 宿舍報修系統")

        gr.Markdown("## 新增報修")
        description = gr.Textbox(
            label="報修內容", placeholder="例如：A棟三樓走廊的燈不亮了", lines=3
        )
        create_button = gr.Button("送出報修", variant="primary")
        create_message = gr.Textbox(label="新增結果", interactive=False)
        create_button.click(service.create_repair, description, create_message)

        gr.Markdown("## 查詢報修單")
        category = gr.Dropdown(
            [config.ALL] + config.CATEGORIES, value=config.ALL, label="類別"
        )
        search_button = gr.Button("查詢")
        search_message = gr.Textbox(label="查詢結果", interactive=False)
        table = gr.Dataframe(headers=list(COLUMNS.values()), interactive=False)
        search_button.click(show_repairs, category, [table, search_message])

        gr.Markdown("## 更新狀態")
        repair_id = gr.Number(label="單號", precision=0)
        status = gr.Dropdown(config.STATUSES, value=None, label="新狀態")
        update_button = gr.Button("更新狀態")
        update_message = gr.Textbox(label="更新結果", interactive=False)
        update_button.click(service.change_status, [repair_id, status], update_message)

    return demo


if __name__ == "__main__":
    service.init()
    build_ui().launch()
