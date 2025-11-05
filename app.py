from flask import Flask, render_template, request, redirect, url_for, session
from database import SessionLocal
from models import Usuario, Busqueda
import requests

app = Flask(__name__)
app.secret_key = "clave_secreta"

# Página de inicio (Login)
@app.route("/")
def index():
    return render_template("login.html")

# Procesar inicio de sesión
@app.route("/login", methods=["POST"])
def login():
    db = SessionLocal()
    usuario = request.form["usuario"]
    clave = request.form["clave"]

    user = db.query(Usuario).filter_by(nombre=usuario, contrasena=clave).first()

    if user:
        session["usuario"] = usuario
        session["usuario_id"] = user.id
        return redirect(url_for("dashboard"))
    else:
        return render_template("login.html", error="Usuario o contraseña incorrectos")

# Página principal con búsqueda de Pokémon
@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    if "usuario" not in session:
        return redirect(url_for("index"))

    db = SessionLocal()
    datos_pokemon = None
    historial = db.query(Busqueda).filter_by(usuario_id=session["usuario_id"]).all()

    if request.method == "POST":
        nombre = request.form["nombre"].lower()
        url = f"https://pokeapi.co/api/v2/pokemon/{nombre}"
        respuesta = requests.get(url)

        if respuesta.status_code == 200:
            datos_pokemon = respuesta.json()

            # Guardar búsqueda en PostgreSQL
            nueva_busqueda = Busqueda(termino=nombre, usuario_id=session["usuario_id"])
            db.add(nueva_busqueda)
            db.commit()
        else:
            datos_pokemon = "No se encontró el Pokémon"

        historial = db.query(Busqueda).filter_by(usuario_id=session["usuario_id"]).all()

    db.close()
    return render_template(
        "dashboard.html",
        usuario=session["usuario"],
        datos_pokemon=datos_pokemon,
        historial=historial,
    )

# Cerrar sesión
@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
