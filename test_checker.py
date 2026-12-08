from checker import EXAMPLES, check_answer


def test_fully_supported_example():
    results = check_answer(EXAMPLES[0]["reference"], EXAMPLES[0]["answer"])
    assert [item["verdict"] for item in results] == ["supported"]
    assert results[0]["evidence"] == EXAMPLES[0]["reference"]


def test_not_supported_example():
    results = check_answer(EXAMPLES[1]["reference"], EXAMPLES[1]["answer"])
    assert [item["verdict"] for item in results] == ["not supported"]
    assert results[0]["evidence"] == ""


def test_in_between_example():
    results = check_answer(EXAMPLES[2]["reference"], EXAMPLES[2]["answer"])
    assert [item["verdict"] for item in results] == [
        "partially supported",
        "not supported",
    ]
    assert results[0]["evidence"] == EXAMPLES[2]["reference"]

