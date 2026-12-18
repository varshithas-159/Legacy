"""Generated API tests: CRUD per entity, nested routes, and validation rules."""


def test_modernizedapp_records_crud(client):
    created = client.post("/api/modernizedapp_records", json={"code": "sample-code", "name": "sample-name"})
    assert created.status_code == 201, created.text
    item_id = created.json()["id"]
    assert client.get("/api/modernizedapp_records/" + str(item_id)).status_code == 200
    listed = client.get("/api/modernizedapp_records")
    assert listed.status_code == 200
    assert any(item["id"] == item_id for item in listed.json())
    updated = client.put("/api/modernizedapp_records/" + str(item_id), json={"code": "sample-code", "name": "sample-name"})
    assert updated.status_code == 200, updated.text
    assert client.delete("/api/modernizedapp_records/" + str(item_id)).status_code == 204
    assert client.get("/api/modernizedapp_records/" + str(item_id)).status_code == 404


def test_modernizedapp_records_rejects_missing_required_code(client):
    payload = dict({"code": "sample-code", "name": "sample-name"})
    payload.pop("code")
    response = client.post("/api/modernizedapp_records", json=payload)
    assert response.status_code == 422