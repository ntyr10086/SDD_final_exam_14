import ai_parser
import config
import service


def test_create_repair_shows_contact_time(tmp_path, monkeypatch):
    monkeypatch.setattr(config, "DB_FILE", str(tmp_path / "test.db"))
    service.init()
    message = service.create_repair("B棟的門鎖壞了", ask_fn=ai_parser.ask_fake)
    assert message.startswith("已建立報修單 1 號：B棟門鎖")
    assert message.endswith("維修人員將於 24 小時內聯絡。")
