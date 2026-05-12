import tkinter as tk
from tkinter import ttk, messagebox
import logging

from cliente import Cliente
from servicio import ReservaSala, AlquilerEquipo, AsesoriaEspecializado
from reserva import Reserva
from gestor import GestorSistema

# =========================
# CONFIGURAR LOGS
# =========================
logging.basicConfig(
    filename="logs.txt",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

# =========================
# CREAR SISTEMA
# =========================
sistema = GestorSistema()

logging.info("Sistema iniciado")

# =========================
# VENTANA PRINCIPAL
# =========================

import tkinter as tk 
ventana = tk.Tk()
ventana.title("Software FJ")
ventana.state("zoomed")
# ventana.geometry("1200x800")
ventana.config(bg="#f0f0f0")

# =========================
# TÍTULO
# =========================
titulo = tk.Label(
    ventana,
    text="Software FJ",
    font=("Arial", 16, "bold"),
    bg="#f0f0f0",
    fg="blue"
)

titulo.pack(pady=10)

# =========================
# FRAME FORMULARIOS
# =========================
frame_form = tk.Frame(ventana, bg="#f0f0f0")
frame_form.pack(pady=10)

# =========================
# CLIENTE
# =========================
tk.Label(frame_form, text="Nombre").grid(row=0, column=0)
entry_nombre = tk.Entry(frame_form)
entry_nombre.grid(row=0, column=1)

tk.Label(frame_form, text="Correo").grid(row=1, column=0)
entry_correo = tk.Entry(frame_form)
entry_correo.grid(row=1, column=1)

tk.Label(frame_form, text="Teléfono").grid(row=2, column=0)
entry_telefono = tk.Entry(frame_form)
entry_telefono.grid(row=2, column=1)

# =========================
# SERVICIOS
# =========================
tk.Label(frame_form, text="Tipo Servicio").grid(row=0, column=2)

combo_tipo = ttk.Combobox(
    frame_form,
    values=["Reserva Sala", "Alquiler Equipo", "Asesorias Especializado"]
)

combo_tipo.grid(row=0, column=3)

tk.Label(frame_form, text="Nombre Servicio").grid(row=1, column=2)
entry_servicio = tk.Entry(frame_form)
entry_servicio.grid(row=1, column=3)

tk.Label(frame_form, text="Costo").grid(row=2, column=2)
entry_costo = tk.Entry(frame_form)
entry_costo.grid(row=2, column=3)

tk.Label(frame_form, text="Horas").grid(row=3, column=2)
entry_extra = tk.Entry(frame_form)
entry_extra.grid(row=3, column=3)

# =========================
# TABLA CLIENTES
# =========================
frame_clientes = tk.LabelFrame(
    ventana,
    text="Clientes",
    padx=10,
    pady=10
)

frame_clientes.pack(fill="x", padx=10, pady=5)

tabla_clientes = ttk.Treeview(
    frame_clientes,
    columns=("Nombre", "Correo", "Teléfono"),
    show="headings",
    height=5
)

tabla_clientes.heading("Nombre", text="Nombre")
tabla_clientes.heading("Correo", text="Correo")
tabla_clientes.heading("Teléfono", text="Teléfono")

tabla_clientes.pack(fill="x")

# =========================
# TABLA SERVICIOS
# =========================
frame_servicios = tk.LabelFrame(
    ventana,
    text="Servicios",
    padx=10,
    pady=10
)

frame_servicios.pack(fill="x", padx=10, pady=5)

tabla_servicios = ttk.Treeview(
    frame_servicios,
    columns=("nombre Servicio", "Costo", "tipo servicio"),
    show="headings",
    height=5
)

tabla_servicios.heading("nombre Servicio", text="Nombre Servicio")
tabla_servicios.heading("Costo", text="Costo")
tabla_servicios.heading("tipo servicio", text="Tipo de Servicio")

tabla_servicios.pack(fill="x")

# =========================
# TABLA RESERVAS
# =========================
frame_reservas = tk.LabelFrame(
    ventana,
    text="Reservas",
    padx=10,
    pady=10
)

frame_reservas.pack(fill="x", padx=10, pady=5)

tabla_reservas = ttk.Treeview(
    frame_reservas,
    columns=("Cliente", "Servicio", "Total"),
    show="headings",
    height=4
)

tabla_reservas.heading("Cliente", text="Cliente")
tabla_reservas.heading("Servicio", text="Servicio")
tabla_reservas.heading("Total", text="Total")

tabla_reservas.pack(fill="both", expand=True)

# =========================
# FUNCIONES
# =========================

def registrar_cliente():

    try:

        nombre = entry_nombre.get()
        correo = entry_correo.get()
        telefono = entry_telefono.get()

        if nombre == "" or correo == "" or telefono == "":
            raise ValueError("Complete todos los campos")

        cliente = Cliente(
            nombre,
            correo,
            telefono
        )
        
        
        
        sistema.agregar_cliente(cliente)

        tabla_clientes.insert(
            "",
            "end",
            values=(nombre, correo, telefono)
        )

        logging.info(f"Cliente registrado: {nombre}")

        messagebox.showinfo(
            "Éxito",
            "Cliente registrado correctamente"
        )
        limpiar_campos()

    except Exception as e:

        logging.error(f"Error cliente: {e}")

        messagebox.showerror(
            "ERROR",
            str(e)
        )


def crear_servicio():

    try:

        tipo = combo_tipo.get()

        nombre = entry_servicio.get()

        costo = float(entry_costo.get())

        extra = int(entry_extra.get())

        if costo <= 0:
            raise ValueError("Costo inválido")

        if tipo == "Reserva Sala":

            servicio = ReservaSala(
                nombre,
                costo,
                extra
            )

        elif tipo == "Alquiler Equipo":

            servicio = AlquilerEquipo(
                nombre,
                costo,
                extra
            )
        
        elif tipo == "Asesorias Especializado":

            servicio = AsesoriaEspecializado(
                nombre,
                costo,
                extra
            )

        else:
            raise ValueError("Seleccione un tipo")

        sistema.agregar_servicio(servicio)

        tabla_servicios.insert(
            "",
            "end",
            values=(
                servicio.nombre,
                servicio.calcular_costo(),
                combo_tipo.get()
            )
        )

        logging.info(f"Servicio creado: {nombre}")

        messagebox.showinfo(
            "Éxito",
            "Servicio creado correctamente"
        )

    except Exception as e:

        logging.error(f"Error servicio: {e}")

        messagebox.showerror(
            "ERROR",
            str(e)
        )

    limpiar_campos()



def crear_reserva():

    try:

        cliente_item = tabla_clientes.selection()
        servicio_item = tabla_servicios.selection()

        if not cliente_item:
            raise ValueError("Seleccione un cliente")

        if not servicio_item:
            raise ValueError("Seleccione un servicio")

        cliente_index = tabla_clientes.index(cliente_item)
        servicio_index = tabla_servicios.index(servicio_item)

        cliente = sistema.clientes[cliente_index]
        servicio = sistema.servicios[servicio_index]

        reserva = Reserva(
            cliente,
            servicio
        )

        reserva.confirmar()

        sistema.agregar_reserva(reserva)

        total = servicio.calcular_costo()

        tabla_reservas.insert(
            "",
            "end",
            values=(
                cliente.nombre,
                servicio.nombre,
                total
            )
        )

        logging.info(
            f"Reserva creada | Cliente: {cliente.nombre} | Servicio: {servicio.nombre}"
        )

        messagebox.showinfo(
            "Éxito",
            "Reserva creada correctamente"
        )

    except Exception as e:

        logging.error(f"Error reserva: {e}")

        messagebox.showerror(
            "ERROR",
            str(e)
        )
        

# =========================
# SIMULADOR 10 OPERACIONES
# =========================
def simular_operaciones():

    try:

        # =========================
        # 1 CLIENTE VÁLIDO
        # =========================
        c1 = Cliente(
            "Steven",
            "steven@gmail.com",
            "3124567890"
        )

        sistema.agregar_cliente(c1)

        tabla_clientes.insert(
            "",
            "end",
            values=(
                "Steven",
                "steven@gmail.com",
                "3124567890"
            )
        )

        logging.info("SIMULACIÓN -> Cliente válido registrado")

        # =========================
        # 2 CLIENTE INVÁLIDO
        # =========================
        try:

            c2 = Cliente(
                "",
                "correo",
                "abc"
            )

            sistema.agregar_cliente(c2)

        except Exception as e:

            logging.error(f"SIMULACIÓN ERROR Cliente inválido: {e}")

        # =========================
        # 3 SERVICIO VÁLIDO
        # =========================
        s1 = ReservaSala(
            "Sala VIP",
            50000,
            3
        )

        sistema.agregar_servicio(s1)

        tabla_servicios.insert(
            "",
            "end",
            values=(
                s1.nombre,
                s1.calcular_costo()
            )
        )

        logging.info("SIMULACIÓN -> Servicio válido creado")

        # =========================
        # 4 SERVICIO INVÁLIDO
        # =========================
        try:

            s2 = ReservaSala(
                "Sala Error",
                -1000,
                2
            )

            sistema.agregar_servicio(s2)

        except Exception as e:

            logging.error(f"SIMULACIÓN ERROR Servicio inválido: {e}")

        # =========================
        # 5 RESERVA EXITOSA
        # =========================
        r1 = Reserva(c1, s1)

        r1.confirmar()

        sistema.agregar_reserva(r1)

        tabla_reservas.insert(
            "",
            "end",
            values=(
                c1.nombre,
                s1.nombre,
                s1.calcular_costo()
            )
        )

        logging.info("SIMULACIÓN -> Reserva exitosa")

        # =========================
        # 6 RESERVA FALLIDA
        # =========================
        try:

            r2 = Reserva(None, s1)

            r2.confirmar()

        except Exception as e:

            logging.error(f"SIMULACIÓN ERROR Reserva inválida: {e}")

        # =========================
        # 7 CLIENTE VÁLIDO
        # =========================
        c3 = Cliente(
            "Laura",
            "laura@gmail.com",
            "3001112233"
        )

        sistema.agregar_cliente(c3)

        tabla_clientes.insert(
            "",
            "end",
            values=(
                c3.nombre,
                c3.correo,
                c3.telefono
            )
        )

        logging.info("SIMULACIÓN -> Segundo cliente válido")

        # =========================
        # 8 SERVICIO VÁLIDO
        # =========================
        s3 = AlquilerEquipo(
            "Computador Gamer",
            80000,
            2
        )

        sistema.agregar_servicio(s3)

        tabla_servicios.insert(
            "",
            "end",
            values=(
                s3.nombre,
                s3.calcular_costo()
            )
        )

        logging.info("SIMULACIÓN -> Segundo servicio válido")

        # =========================
        # 9 RESERVA EXITOSA
        # =========================
        r3 = Reserva(c3, s3)

        r3.confirmar()

        sistema.agregar_reserva(r3)

        tabla_reservas.insert(
            "",
            "end",
            values=(
                c3.nombre,
                s3.nombre,
                s3.calcular_costo()
            )
        )

        logging.info("SIMULACIÓN -> Segunda reserva exitosa")

        # =========================
        # 10 ERROR CONTROLADO
        # =========================
        try:

            numero = 10 / 0

        except Exception as e:

            logging.error(f"SIMULACIÓN ERROR Matemático: {e}")

        messagebox.showinfo(
            "SIMULACIÓN",
            "Las 10 operaciones fueron ejecutadas correctamente"
        )

    except Exception as e:

        logging.critical(
            f"ERROR GRAVE EN SIMULACIÓN: {e}"
        )

        messagebox.showerror(
            "ERROR CRÍTICO",
            str(e)
        )



    limpiar_campos()

# =========================
# LIMPIAR CAMPOS
# =========================
def limpiar_campos():

    # CLIENTE
    entry_nombre.delete(0, tk.END)
    entry_correo.delete(0, tk.END)
    entry_telefono.delete(0, tk.END)

    # SERVICIO
    entry_servicio.delete(0, tk.END)
    entry_costo.delete(0, tk.END)
    entry_extra.delete(0, tk.END)

    combo_tipo.set("")


# =========================
# BOTONES
# =========================
frame_botones = tk.Frame(ventana, bg="#f0f0f0")
frame_botones.pack(pady=10)

btn_cliente = tk.Button(
    frame_botones,
    text="Registrar Cliente",
    bg="green",
    fg="white",
    width=20,
    command=registrar_cliente
)

btn_cliente.grid(row=0, column=0, padx=5)

btn_servicio = tk.Button(
    frame_botones,
    text="Crear Servicio",
    bg="blue",
    fg="white",
    width=20,
    command=crear_servicio
)

btn_servicio.grid(row=0, column=1, padx=5)

btn_reserva = tk.Button(
    frame_botones,
    text="Crear Reserva",
    bg="orange",
    fg="white",
    width=20,
    command=crear_reserva
)

btn_reserva.grid(row=0, column=2, padx=5)

btn_simulador = tk.Button(
    frame_botones,
    text="Simular 10 Operaciones",
    bg="red",
    fg="white",
    width=20,
    command=simular_operaciones
)

btn_simulador.grid(row=0, column=3, padx=5)




# =========================
# EJECUTAR
# =========================
ventana.mainloop()