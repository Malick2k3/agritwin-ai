def test_farmer_can_register_and_manage_owned_farms(client) -> None:
    register_response = client.post(
        "/auth/register",
        json={
            "full_name": "El Hadji Malick Niang",
            "email": "hadjimalickni@gmail.com",
            "password": "SecurePass123",
        },
    )

    assert register_response.status_code == 201
    body = register_response.json()
    assert body["user"]["email"] == "hadjimalickni@gmail.com"

    farm_response = client.post(
        "/farms",
        json={"name": "Ndiaye Farm", "location": "Thiès", "notes": "Pilot field"},
    )
    assert farm_response.status_code == 201
    farm_id = farm_response.json()["id"]

    field_response = client.post(
        f"/farms/{farm_id}/fields",
        json={"name": "North Plot", "crop_name": "Tomato"},
    )
    assert field_response.status_code == 201
    assert field_response.json()["crop_name"] == "Tomato"

    list_response = client.get("/farms")
    assert list_response.status_code == 200
    farms = list_response.json()
    assert len(farms) == 1
    assert farms[0]["name"] == "Ndiaye Farm"
    assert len(farms[0]["fields"]) == 1


def test_protected_farm_routes_require_authentication(client) -> None:
    response = client.get("/farms")

    assert response.status_code == 401
    assert response.json()["detail"] == "Authentication required."
