import pytest

from utils.datos import leer_json

DATOS = leer_json("api.json")
POSTS_NUEVOS = DATOS["posts_nuevos"]
USUARIOS_CON_POSTS = DATOS["usuarios_con_posts"]
CAMPOS_POST = {"userId", "id", "title", "body"}


@pytest.mark.api
@pytest.mark.smoke
def test_obtener_post_existente(api):
    respuesta = api.get("/posts/1")

    assert respuesta.status_code == 200
    assert "application/json" in respuesta.headers["Content-Type"]
    post = respuesta.json()
    assert CAMPOS_POST.issubset(post.keys())
    assert post["id"] == 1
    assert isinstance(post["userId"], int)
    assert isinstance(post["title"], str) and post["title"] != ""


@pytest.mark.api
def test_listar_usuarios(api):
    respuesta = api.get("/users")

    assert respuesta.status_code == 200
    usuarios = respuesta.json()
    assert len(usuarios) == 10
    for usuario in usuarios:
        assert {"id", "name", "username", "email"}.issubset(usuario.keys())
        assert "@" in usuario["email"]


@pytest.mark.api
@pytest.mark.negativo
def test_obtener_post_inexistente_devuelve_404(api):
    respuesta = api.get("/posts/99999")

    assert respuesta.status_code == 404
    assert respuesta.json() == {}


@pytest.mark.api
@pytest.mark.parametrize("post", POSTS_NUEVOS, ids=[p["caso"] for p in POSTS_NUEVOS])
def test_crear_post(api, post):
    datos = {"title": post["title"], "body": post["body"], "userId": post["userId"]}

    respuesta = api.post("/posts", datos)

    assert respuesta.status_code == 201
    creado = respuesta.json()
    assert creado["title"] == post["title"]
    assert creado["body"] == post["body"]
    assert creado["userId"] == post["userId"]
    assert isinstance(creado["id"], int)


@pytest.mark.api
def test_actualizar_post(api):
    datos = {"id": 1, "title": "Titulo modificado", "body": "Cuerpo modificado", "userId": 1}

    respuesta = api.put("/posts/1", datos)

    assert respuesta.status_code == 200
    assert respuesta.json()["title"] == "Titulo modificado"


@pytest.mark.api
def test_eliminar_post(api):
    respuesta = api.delete("/posts/1")

    assert respuesta.status_code == 200
    assert respuesta.json() == {}


@pytest.mark.api
@pytest.mark.parametrize("id_usuario", USUARIOS_CON_POSTS)
def test_filtrar_posts_por_usuario(api, id_usuario):
    respuesta = api.get("/posts", params={"userId": id_usuario})

    assert respuesta.status_code == 200
    posts = respuesta.json()
    assert len(posts) > 0
    assert all(post["userId"] == id_usuario for post in posts)


@pytest.mark.api
@pytest.mark.e2e
def test_flujo_encadenado_usuario_posts_y_comentarios(api):
    respuesta_usuario = api.get("/users/1")
    assert respuesta_usuario.status_code == 200
    usuario = respuesta_usuario.json()

    respuesta_posts = api.get("/posts", params={"userId": usuario["id"]})
    assert respuesta_posts.status_code == 200
    primer_post = respuesta_posts.json()[0]

    respuesta_comentarios = api.get(f"/posts/{primer_post['id']}/comments")
    assert respuesta_comentarios.status_code == 200
    comentarios = respuesta_comentarios.json()
    assert len(comentarios) > 0
    assert all(comentario["postId"] == primer_post["id"] for comentario in comentarios)

    nuevo = api.post(
        "/posts",
        {"title": f"Respuesta de {usuario['username']}", "body": comentarios[0]["body"], "userId": usuario["id"]},
    )
    assert nuevo.status_code == 201
    assert nuevo.json()["userId"] == usuario["id"]
