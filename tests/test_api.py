from uuid import UUID


def test_add_expense(client):
    response = client.post(
        "/expenses",
        json={
            "title": "Lunch",
            "amount": 250,
            "category": "Food",
            "date": "2026-08-01",
        },
    )

    assert response.status_code == 201

    data = response.json()

    assert data["title"] == "Lunch"
    assert UUID(data["id"])


def test_get_all_expenses(client):
    client.post(
        "/expenses",
        json={
            "title": "Coffee",
            "amount": 100,
            "category": "Food",
            "date": "2026-08-01",
        },
    )

    response = client.get("/expenses")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_filter_by_category(client):
    client.post(
        "/expenses",
        json={
            "title": "Uber",
            "amount": 300,
            "category": "Travel",
            "date": "2026-08-01",
        },
    )

    response = client.get("/expenses?category=Travel")

    assert response.status_code == 200
    assert response.json()[0]["category"] == "Travel"


def test_summary(client):
    client.post(
        "/expenses",
        json={
            "title": "Book",
            "amount": 500,
            "category": "Education",
            "date": "2026-08-01",
        },
    )

    response = client.get("/expenses/summary")

    assert response.status_code == 200
    assert response.json()["total"] == 500


def test_delete_expense(client):
    response = client.post(
        "/expenses",
        json={
            "title": "Movie",
            "amount": 350,
            "category": "Entertainment",
            "date": "2026-08-01",
        },
    )

    expense_id = response.json()["id"]

    delete_response = client.delete(f"/expenses/{expense_id}")

    assert delete_response.status_code == 200