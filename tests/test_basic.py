import service


def test_blank_description():
    assert service.create_repair("   ") == "請輸入報修內容。"
