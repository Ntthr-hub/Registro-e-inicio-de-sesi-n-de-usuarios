from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "unaclavesecreta"

#pagina inicial
@app.route("/")
def index():
    if "usuario" in session:
        return redirect(url_for("inicio"))
    return render_template("index.html", vista="login")
# ruta de login

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        usuario = request.form["usuario"]
        password = request.form["password"]

        # Caso de admin
        if usuario == "admin" and password == "12345678":
            session["usuario"] = {"nombre": "admin", "color": "#87CEEB"}
            return redirect(url_for("inicio"))

        # Usuarios registrados
        usuarios = session.get("usuarios", {})
        if usuario in usuarios and usuarios[usuario]["password"] == password:
            session["usuario"] = {"nombre": usuario, "color": usuarios[usuario]["color"]}
            return redirect(url_for("inicio"))
        else:
            error = "Credenciales inválidas"

    return render_template("index.html", vista="login", error=error)

# ruta de registro
@app.route("/registro", methods=["GET", "POST"])
def registro():
    if request.method == "POST":
        usuario = request.form["usuario"]
        password = request.form["password"]
        color = request.form["color"]

        if "usuarios" not in session:
            session["usuarios"] = {}

        # Guardamos el nuevo usuario en sesión
        session["usuarios"][usuario] = {"password": password, "color": color}
        session.modified = True

        return redirect(url_for("login"))

    return render_template("index.html", vista="registro")

# inicio-bienvenida
@app.route("/inicio")
def inicio():
    if "usuario" not in session:
        return redirect(url_for("login"))

    usuario = session["usuario"]["nombre"]
    color = session["usuario"]["color"]
    return render_template("index.html", vista="inicio", usuario=usuario, color=color)


@app.route("/logout")
def logout():
    session.pop("usuario", None)
    return redirect(url_for("login"))


if __name__ == "__main__":
    app.run(debug=True)
