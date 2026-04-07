import requests

BASE_URL = "http://127.0.0.1:8000"


def prueba_get():
    r = requests.get(BASE_URL + "/libros")
    print(r.json())
    print(r.status_code)


def prueba_error():
    r = requests.get(BASE_URL + "/libro-validado/99")

    if r.status_code == 404:
        detail = r.json()["detail"]
        print("ID:", detail["id"])
        print("Mensaje:", detail["mensaje"])
    else:
        print(r.json())


def prueba_post_params():
    r = requests.post(
        BASE_URL + "/agregar-libro",
        params={"nombre_libro": "Nuevo libro"}
    )
    print(r.json())
    print(r.status_code)


def prueba_post_json():
    r = requests.post(
        BASE_URL + "/crear-libro-json",
        json={
            "nombre": "Libro JSON",
            "cantidad": 5
        }
    )
    print(r.json())
    print("status:", r.status_code)


if __name__ == "__main__":
    prueba_get()
    prueba_error()
    prueba_post_params()
    prueba_post_json()