# Simple Python Users REST API

A lightweight, dependency-free RESTful API built using Python's standard library (`http.server`). It allows clients to retrieve, filter, and add user records stored in memory.

---

## Features

* **Zero external dependencies:** Built purely with Python's built-in `http.server`, `urllib.parse`, and `json` modules.
* **Retrieve all users:** Fetch the complete list of stored users in JSON format.
* **Query filtering:** Filter users dynamically by their `country`.
* **Data validation:** Validates incoming JSON payloads for required fields, data types, and non-empty strings.
* **Standard HTTP status codes:** Returns clear JSON responses with appropriate status codes (`200`, `201`, `400`, `404`).

---

## Prerequisites

* **Python 3.6+** installed on your machine.

---

## Getting Started

1. **Save the code** to a file named `RestApi.py`.
2. **Start the server** from your terminal:
   ```bash
   python3 RestApi.py
   or
   python RestApi.py
   ```
3. The server will start locally and print the base URL:
   ```text
   http://localhost:8080/api/users
   ```

---

## API Endpoints

### 1. Get All Users
Retrieves the full list of users currently stored in memory.

* **URL:** `/api/users`
* **Method:** `GET`
* **Success Response (`200 OK`):**
  ```json
  [
      {
          "name": "Tavershima",
          "country": "Nigeria"
      },
      {
          "name": "Elvis",
          "country": "Nigeria"
      },
      {
          "name": "James",
          "country": "Nigeria"
      },
      {
          "name": "Alice",
          "country": "usa"
      }
  ]
  ```

---

### 2. Filter Users by Country
Retrieves all users matching a specific country (case-sensitive).

* **URL:** `/api/users?country=<country_name>`
* **Method:** `GET`
* **Query Parameters:**
  * `country` *(required)* — The exact country name to filter by (e.g., `Nigeria`).
* **Example Request:**
  ```bash
  curl "http://localhost:8080/api/users?country=Nigeria"
  ```
* **Success Response (`200 OK`):**
  ```json
  [
      {
          "name": "Tavershima",
          "country": "Nigeria"
      },
      {
          "name": "Elvis",
          "country": "Nigeria"
      },
      {
          "name": "James",
          "country": "Nigeria"
      }
  ]
  ```
* **Error Response (`400 Bad Request`):**
  ```json
  {
      "Error": "empty or missing data"
  }
  ```

---

### 3. Add a New User
Validates and appends a new user object to the in-memory list, returning the updated list.

* **URL:** `/api/users`
* **Method:** `POST`
* **Headers:** `Content-Type: application/json`
* **Request Body:**
  ```json
  {
      "name": "Chidi",
      "country": "Nigeria"
  }
  ```
* **Example Request:**
  ```bash
  curl -X POST http://localhost:8080/api/users \
       -H "Content-Type: application/json" \
       -d '{"name": "Chidi", "country": "Nigeria"}'
  ```
* **Success Response (`201 Created`):**
  Returns the updated JSON array containing all users, including the newly added record.
* **Error Responses (`400 Bad Request`):**
  * Invalid JSON syntax:
    ```json
    {
        "error": "faild decoding json"
    }
    ```
  * Missing, non-string, or blank `name` / `country` fields:
    ```json
    {
        "error": "empty field or missing field"
    }
    ```

---

## Error Handling Summary

| Status Code | Meaning | Trigger |
| :--- | :--- | :--- |
| `200 OK` | Request succeeded | Valid `GET` request to `/api/users` |
| `201 Created` | Resource created | Valid `POST` payload sent to `/api/users` |
| `400 Bad Request` | Client input error | Missing query value, malformed JSON, invalid fields, or wrong `POST` path |
| `404 Not Found` | Endpoint does not exist | `GET` request to any route other than `/api/users` |

---

## Limitations

* **In-Memory Storage:** Data is stored in a Python list (`names`). Restarting the server resets the data back to the initial four users.
* **Case-Sensitive Filtering:** Searching `?country=nigeria` will not match `"Nigeria"`.
