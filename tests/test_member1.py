import ai_parser
import config
import service


def test_done_repair_cannot_be_changed(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DB_FILE", str(tmp_path / "test.db"))
    service.init()
    service.create_repair("A棟的冷氣不冷", ask_fn=ai_parser.ask_fake)
    assert service.change_status(1, "已完成") == "1 號狀態已改為 已完成。"
    assert service.change_status(1, "處理中") == "1 號已完成，不能再修改。"