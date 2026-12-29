import ai_parser
import service


def test_fake_ai_reply_is_parsed():
    result = ai_parser.parse_reply(ai_parser.ask_fake("C棟走廊照明壞了"))
    assert result["category"] == "照明"
    assert result["building"] == "C棟"


def test_missing_building_asks_again():
    message = service.create_repair("照明壞了", ask_fn=ai_parser.ask_fake)
    assert message == "請說明在哪一棟（例如：A棟、B棟）。"