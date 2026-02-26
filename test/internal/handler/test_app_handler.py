from pkg.response import HttpCode
import pytest

class TestAppHandler:

    @pytest.mark.parametrize("query", [None, "你好，你是？"])
    def test_completion(self, query, client):
        resp = client.post("/app/completion", json={"query": query})
        assert resp.status_code == 200
        if query is None:
            assert HttpCode.VAIDATION_ERROR == resp.json.get("code")
        else:
            assert HttpCode.SUCCESS == resp.json.get("code")
        print("响应数据：", resp.json)