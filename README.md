# Simple Python Users REST API

A lightweight, dependency-free RESTful API built using Python's standard library (`http.server`). It supports full CRUD operations—allowing clients to retrieve, filter, add, partially update, fully replace, and delete user records stored in memory.

---

## Features

* **Zero external dependencies:** Built purely with Python's built-in `http.server`, `urllib.parse`, and `json` modules.
* **Retrieve all users (`GET`):** Fetch the complete list of stored users in JSON format.
* **Query filtering (`GET`):** Filter users dynamically by their `country`.
* **Add new users (`POST`):** Create and append new user records with payload validation.
* **Partial updates (`PATCH`):** Update a specific user's `name`, `country`, or both using a case-insensitive, URL-decoded lookup (supports names with spaces).
* **Full replacement (`PUT`):** Completely overwrite an existing user record by providing both `name` and `country`.
* **Delete users (`DELETE`):** Remove a user record by name using a case-insensitive, URL-decoded lookup.
* **Standard HTTP status codes:** Returns clear JSON responses with appropriate status codes (`200`, `201`, `400`, `404`).

---

## Prerequisites

* **Python 3.6+** installed on your machine.

---

## Getting Started

1. **Save the code** to a file named `server.py`.
2. **Start the server** from your terminal:
   ```bash
   python server.py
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
      "name": "Chidi Obi",
      "country": "Nigeria"
  }
  ```
* **Example Request:**
  ```bash
  curl -X POST http://localhost:8080/api/users \
       -H "Content-Type: application/json" \
       -d '{"name": "Chidi Obi", "country": "Nigeria"}'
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

### 4. Partially Update an Existing User
Partially updates an existing user's `name`, `country`, or both. The `<name>` segment in the URL is case-insensitive and automatically URL-decoded (e.g., `%20` is converted to a space).

* **URL:** `/api/users/<name>`
* **Method:** `PATCH`
* **Headers:** `Content-Type: application/json`
* **Request Body:** *(Provide `name`, `country`, or both)*
  ```json
  {
      "country": "Ghana"
  }
  ```
* **Example Request:**
  ```bash
  curl -X PATCH http://localhost:8080/api/users/Chidi%20Obi \
       -H "Content-Type: application/json" \
       -d '{"country": "Ghana"}'
  ```
* **Success Response (`200 OK`):**
  ```json
  {
      "name": "Chidi Obi",
      "country": "Ghana"
  }
  ```
* **Error Responses:**
  * `404 Not Found` — User does not exist or invalid route:
    ```json
    {
        "error": "user not found"
    }
    ```
  * `400 Bad Request` — Empty body, invalid UTF-8/JSON, disallowed keys, or blank field values:
    ```json
    {
        "error": "Provide 'name' or 'country' to update"
    }
    ```

---

### 5. Fully Replace an Existing User
Completely overwrites an existing user record. Both `name` and `country` must be provided in the request body. The `<name>` segment in the URL is case-insensitive and automatically URL-decoded.

* **URL:** `/api/users/<name>`
* **Method:** `PUT`
* **Headers:** `Content-Type: application/json`
* **Request Body:** *(Both fields required)*
  ```json
  {
      "name": "Alice Smith",
      "country": "Canada"
  }
  ```
* **Example Request:**
  ```bash
  curl -X PUT http://localhost:8080/api/users/alice \
       -H "Content-Type: application/json" \
       -d '{"name": "Alice Smith", "country": "Canada"}'
  ```
* **Success Response (`200 OK`):**
  ```json
  {
      "name": "Alice Smith",
      "country": "Canada"
  }
  ```
* **Error Responses:**
  * `404 Not Found` — User does not exist:
    ```json
    {
        "error": "user not found"
    }
    ```
  * `400 Bad Request` — Missing either `name` or `country`, extra keys, invalid types/blank strings, malformed JSON/UTF-8, or wrong route:
    ```json
    {
        "error": "Provide 'name' and 'country' to update"
    }
    ```

---

### 6. Delete a User
Removes an existing user from the in-memory list and returns the deleted user object. The `<name>` segment in the URL is case-insensitive and automatically URL-decoded.

* **URL:** `/api/users/<name>`
* **Method:** `DELETE`
* **Example Request:**
  ```bash
  curl -X DELETE http://localhost:8080/api/users/Alice%20Smith
  ```
* **Success Response (`200 OK`):**
  ```json
  {
      "name": "Alice Smith",
      "country": "Canada"
  }
  ```
* **Error Responses:**
  * `404 Not Found` — User does not exist:
    ```json
    {
        "error": "user not found"
    }
    ```
  * `400 Bad Request` — Invalid endpoint route:
    ```json
    {
        "error": "wrong address"
    }
    ```

---

## Error Handling Summary

| Status Code | Meaning | Trigger |
| :--- | :--- | :--- |
| `200 OK` | Request succeeded | Valid `GET`, `PATCH`, `PUT`, or `DELETE` request |
| `201 Created` | Resource created | Valid `POST` payload sent to `/api/users` |
| `400 Bad Request` | Client input error | Missing query parameter, malformed JSON/UTF-8, invalid/missing fields, or wrong `POST`/`PUT`/`DELETE` path |
| `404 Not Found` | Resource or route missing | User not found in `PATCH`/`PUT`/`DELETE`, or unknown `GET`/`PATCH` endpoint |

---

## Limitations

* **In-Memory Storage:** Data is stored in a Python list (`names`). Restarting the server resets the data back to the initial four users.
* **Case-Sensitive Country Filtering:** `GET /api/users?country=nigeria` will not match `"Nigeria"`, though `PATCH`, `PUT`, and `DELETE` name lookups are case-insensitive.
