import sqlite3
import argparse
from datetime import datetime
import sys

DB = "tickets.db"

def conectar():
    con = sqlite3.connect(DB)
    con.execute("""CREATE TABLE IF NOT EXISTS tickets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        usuario TEXT NOT NULL,
        descripcion TEXT NOT NULL,
        prioridad TEXT DEFAULT 'media',
        estado TEXT DEFAULT 'abierto',
        creado TEXT)""")
    return con

def crear(args):
    con = conectar()
    con.execute(
        "INSERT INTO tickets (usuario, descripcion, prioridad, creado) VALUES (?,?,?,?)",
        (args.usuario, args.descripcion, args.prioridad, datetime.now().strftime("%Y-%m-%d %H:%M")))
    con.commit()
    print("Ticket creado correctamente.")

def listar(args):
    con = conectar()
    filas = con.execute(
        "SELECT id, usuario, prioridad, estado, descripcion FROM tickets WHERE estado = ?",
        (args.estado,)).fetchall()
    for f in filas:
        print(f"#{f[0]} | {f[1]} | {f[2]} | {f[3]} | {f[4]}")

def cerrar(args):
    con = conectar()
    con.execute("UPDATE tickets SET estado = 'cerrado' WHERE id = ?", (args.id,))
    con.commit()
    print(f"Ticket #{args.id} cerrado.")

p = argparse.ArgumentParser(description="Mini mesa de ayuda")
sub = p.add_subparsers(dest="cmd", required=True)

c = sub.add_parser("crear", help="Crear un ticket")
c.add_argument("usuario")
c.add_argument("descripcion")
c.add_argument("--prioridad", default="media", choices=["baja", "media", "alta"])
c.set_defaults(func=crear)

l = sub.add_parser("listar", help="Listar tickets por estado")
l.add_argument("--estado", default="abierto", choices=["abierto", "cerrado"])
l.set_defaults(func=listar)

ce = sub.add_parser("cerrar", help="Cerrar un ticket")
ce.add_argument("id", type=int)
ce.set_defaults(func=cerrar)

if len(sys.argv) == 1:
    p.print_help()
    raise SystemExit(0)

args = p.parse_args()
args.func(args)
