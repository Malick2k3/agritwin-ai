from io import BytesIO


def _register_and_create_field(client) -> tuple[int, int]:
    client.post(
        "/auth/register",
        json={
            "full_name": "El Hadji Malick Niang",
            "email": "hadjimalickni@gmail.com",
            "password": "SecurePass123",
        },
    )
    farm_response = client.post(
        "/farms",
        json={"name": "Ndiaye Farm", "location": "Thiès"},
    )
    farm_id = farm_response.json()["id"]
    field_response = client.post(
        f"/farms/{farm_id}/fields",
        json={"name": "North Plot", "crop_name": "Tomato"},
    )
    return farm_id, field_response.json()["id"]


def test_farmer_can_upload_leaf_image_and_receive_diagnosis(client) -> None:
    farm_id, field_id = _register_and_create_field(client)

    response = client.post(
        "/diagnosis/predict",
        data={"farm_id": farm_id, "field_id": field_id},
        files={"image": ("leaf.jpg", BytesIO(b"fake-jpeg-bytes"), "image/jpeg")},
    )

    assert response.status_code == 201
    body = response.json()
    assert body["field_id"] == field_id
    assert body["crop_name"] == "Tomato"
    assert body["predicted_label"] == "tomato_early_blight"
    assert body["recommendation"]["action_level"] == "act_now"
    assert len(body["top_predictions"]) == 3


def test_diagnosis_rejects_unsupported_file_types(client) -> None:
    farm_id, field_id = _register_and_create_field(client)

    response = client.post(
        "/diagnosis/predict",
        data={"farm_id": farm_id, "field_id": field_id},
        files={"image": ("leaf.txt", BytesIO(b"not-an-image"), "text/plain")},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Only JPEG and PNG leaf images are allowed."


def test_farmer_can_view_diagnosis_history(client) -> None:
    farm_id, field_id = _register_and_create_field(client)
    client.post(
        "/diagnosis/predict",
        data={"farm_id": farm_id, "field_id": field_id},
        files={"image": ("leaf.png", BytesIO(b"fake-png-bytes"), "image/png")},
    )

    response = client.get("/diagnosis/history")

    assert response.status_code == 200
    body = response.json()
    assert len(body["items"]) == 1
    assert body["items"][0]["field_id"] == field_id
