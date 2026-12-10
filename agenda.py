
"""Actividad 6 - Administrador de contactos."""

import os
import re
import tkinter as tk
from tkinter import ttk, messagebox


RUTA_DATOS = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "contactos.txt"
)

DELIMITADOR = ";"

VALIDAR_EMAIL = re.compile(
    r"^[^@\s;]+@[^@\s;]+\.[^@\s;]+$"
)

VALIDAR_CELULAR = re.compile(
    r"^\+?[0-9 ]{7,15}$"
)


# ======================== CLASE DE CONTACTO ========================

class RegistroContacto:

    def __init__(self, nombre, celular, email):
        self.nombre = nombre
        self.celular = celular
        self.email = email

    def convertir_texto(self):
        return DELIMITADOR.join(
            [self.nombre, self.celular, self.email]
        )

    @classmethod
    def convertir_registro(cls, linea):
        datos = linea.rstrip("\n").split(DELIMITADOR)

        if len(datos) != 3:
            return None

        return cls(datos[0], datos[1], datos[2])

    def comprobar_datos(self):

        if not self.nombre:
            raise ValueError("Debe ingresar el nombre del contacto.")

        if DELIMITADOR in self.nombre:
            raise ValueError(
                f"El nombre no puede contener el símbolo {DELIMITADOR}."
            )

        if not VALIDAR_CELULAR.match(self.celular):
            raise ValueError(
                "Ingrese un teléfono válido de 7 a 15 dígitos."
            )

        if not VALIDAR_EMAIL.match(self.email):
            raise ValueError(
                "Ingrese un correo válido. Ejemplo: usuario@correo.com"
            )


# ======================== ARCHIVO DE CONTACTOS ========================

class ArchivoAgenda:

    def __init__(self, ubicacion=RUTA_DATOS):
        self.ubicacion = ubicacion

        if not os.path.exists(self.ubicacion):
            with open(self.ubicacion, "w", encoding="utf-8"):
                pass

    def cargar_registros(self):
        with open(self.ubicacion, "r", encoding="utf-8") as archivo:
            registros = [
                RegistroContacto.convertir_registro(linea)
                for linea in archivo if linea.strip()
            ]

        return [r for r in registros if r is not None]

    def filtrar_registros(self, criterio):
        criterio = criterio.lower()

        return [
            r for r in self.cargar_registros()
            if criterio in r.nombre.lower()
            or criterio in r.celular
            or criterio in r.email.lower()
        ]

    def nombre_repetido(self, nombre, registros):
        return any(
            r.nombre.lower() == nombre.lower()
            for r in registros
        )

    def guardar_registros(self, registros):
        with open(self.ubicacion, "w", encoding="utf-8") as archivo:
            for registro in registros:
                archivo.write(registro.convertir_texto() + "\n")

    # CREATE
    def agregar_registro(self, nuevo):
        nuevo.comprobar_datos()
        registros = self.cargar_registros()

        if self.nombre_repetido(nuevo.nombre, registros):
            raise ValueError(
                f"El contacto {nuevo.nombre} ya está registrado."
            )

        with open(self.ubicacion, "a", encoding="utf-8") as archivo:
            archivo.write(nuevo.convertir_texto() + "\n")

    # UPDATE
    def modificar_registro(self, anterior, actualizado):
        actualizado.comprobar_datos()
        registros = self.cargar_registros()

        posicion = next(
            (
                i for i, r in enumerate(registros)
                if r.nombre.lower() == anterior.lower()
            ),
            None
        )

        if posicion is None:
            raise ValueError(
                f"No se encontró el contacto {anterior}."
            )

        restantes = registros[:posicion] + registros[posicion + 1:]

        if self.nombre_repetido(actualizado.nombre, restantes):
            raise ValueError(
                f"Ya existe un contacto llamado {actualizado.nombre}."
            )

        registros[posicion] = actualizado
        self.guardar_registros(registros)

    # DELETE
    def quitar_registro(self, nombre):
        registros = self.cargar_registros()

        nuevos = [
            r for r in registros
            if r.nombre.lower() != nombre.lower()
        ]

        if len(nuevos) == len(registros):
            raise ValueError(
                f"No existe el contacto {nombre}."
            )

        self.guardar_registros(nuevos)


# ======================== INTERFAZ PRINCIPAL ========================

class AdministradorAgenda(tk.Tk):

    def __init__(self, archivo=None):
        super().__init__()

        self.gestor = archivo or ArchivoAgenda()
        self.title("Administrador de contactos")
        self.geometry("1150x750")
        self.minsize(1050, 680)
        self.state("zoomed") 

        self.config(bg="#edf1f5")

        self.dato_nombre = tk.StringVar()
        self.dato_email = tk.StringVar()
        self.dato_celular = tk.StringVar()

        self.contacto_actual = None

        self.crear_estilos()
        self.crear_encabezado()
        self.crear_distribucion()

        self.actualizar_tabla(
            self.gestor.cargar_registros()
        )

    # -------------------- DISEÑO --------------------

    def crear_estilos(self):
        estilo = ttk.Style(self)
        estilo.theme_use("clam")

        estilo.configure(
            "Treeview",
            rowheight=29,
            font=("Arial", 10),
            background="white",
            fieldbackground="white"
        )

        estilo.configure(
            "Treeview.Heading",
            font=("Arial", 10, "bold"),
            background="#dce5ef"
        )

        estilo.configure(
            "TButton",
            font=("Arial", 9, "bold"),
            padding=7
        )

    def crear_encabezado(self):
        encabezado = tk.Frame(
            self,
            bg="#263f5c",
            height=85
        )
        encabezado.pack(fill="x")
        encabezado.pack_propagate(False)

        tk.Label(
            encabezado,
            text="AGENDA PERSONAL",
            bg="#263f5c",
            fg="white",
            font=("Arial", 19, "bold")
        ).pack(anchor="w", padx=25, pady=(15, 2))

        tk.Label(
            encabezado,
            text="Administración de información de contactos",
            bg="#263f5c",
            fg="#dce6f0",
            font=("Arial", 10)
        ).pack(anchor="w", padx=27)

    def crear_distribucion(self):

        contenido = tk.Frame(self, bg="#edf1f5")
        contenido.pack(
            fill="both",
            expand=True,
            padx=18,
            pady=16
        )

        # Panel izquierdo: formulario y operaciones
        panel_izquierdo = tk.Frame(
            contenido,
            bg="white",
            width=270,
            padx=15,
            pady=15
        )
        panel_izquierdo.pack(
            side="left",
            fill="y",
            padx=(0, 14)
        )
        panel_izquierdo.pack_propagate(False)

        tk.Label(
            panel_izquierdo,
            text="Información personal",
            bg="white",
            fg="#263f5c",
            font=("Arial", 12, "bold")
        ).pack(anchor="w", pady=(2, 15))

        self.crear_campo(
            panel_izquierdo,
            "Nombre completo",
            self.dato_nombre
        )

        self.crear_campo(
            panel_izquierdo,
            "Correo electrónico",
            self.dato_email
        )

        self.crear_campo(
            panel_izquierdo,
            "Número telefónico",
            self.dato_celular
        )

        ttk.Separator(
            panel_izquierdo,
            orient="horizontal"
        ).pack(fill="x", pady=17)

        tk.Label(
            panel_izquierdo,
            text="Operaciones",
            bg="white",
            fg="#263f5c",
            font=("Arial", 11, "bold")
        ).pack(anchor="w", pady=(0, 10))

        operaciones = [
            ("Crear (create)", self.insertar),
            ("Leer (read)", self.consultar),
            ("Actualizar (update)", self.editar),
            ("Eliminar (delete)", self.borrar),
            ("Vaciar ", self.reiniciar)
        ]

        for texto, funcion in operaciones:
            ttk.Button(
                panel_izquierdo,
                text=texto,
                command=funcion
            ).pack(fill="x", pady=4)

        # Panel derecho: listado
        panel_derecho = tk.Frame(
            contenido,
            bg="white",
            padx=14,
            pady=14
        )
        panel_derecho.pack(
            side="right",
            fill="both",
            expand=True
        )

        tk.Label(
            panel_derecho,
            text="Contactos registrados",
            bg="white",
            fg="#263f5c",
            font=("Arial", 13, "bold")
        ).pack(anchor="w", pady=(2, 12))

        zona_tabla = tk.Frame(panel_derecho, bg="white")
        zona_tabla.pack(fill="both", expand=True)

        self.lista = ttk.Treeview(
            zona_tabla,
            columns=("nombre", "email", "celular"),
            show="headings",
            height=12
        )

        self.lista.heading("nombre", text="Nombre")
        self.lista.heading("email", text="Correo")
        self.lista.heading("celular", text="Teléfono")

        self.lista.column("nombre", width=145)
        self.lista.column("email", width=190)
        self.lista.column("celular", width=120)

        barra = ttk.Scrollbar(
            zona_tabla,
            orient="vertical",
            command=self.lista.yview
        )

        self.lista.configure(yscrollcommand=barra.set)

        self.lista.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")

        self.lista.bind(
            "<<TreeviewSelect>>",
            self.seleccionar_registro
        )

        self.mensaje_estado = tk.Label(
            panel_derecho,
            text="",
            bg="white",
            fg="#526b88",
            font=("Arial", 9),
            anchor="w"
        )
        self.mensaje_estado.pack(fill="x", pady=(12, 0))

    def crear_campo(self, contenedor, etiqueta, variable):

        tk.Label(
            contenedor,
            text=etiqueta,
            bg="white",
            fg="#34495e",
            font=("Arial", 9, "bold")
        ).pack(anchor="w", pady=(5, 4))

        ttk.Entry(
            contenedor,
            textvariable=variable,
            font=("Arial", 10)
        ).pack(fill="x", pady=(0, 9))

    # -------------------- FUNCIONES AUXILIARES --------------------

    def obtener_contacto(self):
        return RegistroContacto(
            self.dato_nombre.get().strip(),
            self.dato_celular.get().strip(),
            self.dato_email.get().strip()
        )

    def actualizar_tabla(self, registros, mensaje=None):

        self.lista.delete(*self.lista.get_children())

        for registro in registros:
            self.lista.insert(
                "",
                tk.END,
                values=(
                    registro.nombre,
                    registro.email,
                    registro.celular
                )
            )

        self.mensaje_estado.config(
            text=mensaje or f"Total de contactos: {len(registros)}"
        )

    def reiniciar(self):

        self.dato_nombre.set("")
        self.dato_email.set("")
        self.dato_celular.set("")

        self.contacto_actual = None

        seleccion = self.lista.selection()

        if seleccion:
            self.lista.selection_remove(seleccion)

    def seleccionar_registro(self, evento=None):

        seleccion = self.lista.selection()

        if not seleccion:
            return

        nombre, email, celular = self.lista.item(
            seleccion[0],
            "values"
        )

        self.dato_nombre.set(nombre)
        self.dato_email.set(email)
        self.dato_celular.set(celular)

        self.contacto_actual = nombre

    # -------------------- OPERACIONES CRUD --------------------

    def insertar(self):

        try:
            contacto = self.obtener_contacto()
            self.gestor.agregar_registro(contacto)

        except ValueError as error:
            messagebox.showerror("Error de registro", str(error))
            return

        messagebox.showinfo(
            "Registro exitoso",
            "El contacto fue guardado correctamente."
        )

        self.reiniciar()
        self.actualizar_tabla(self.gestor.cargar_registros())

    def consultar(self):

        criterio = self.dato_nombre.get().strip()

        if criterio:
            encontrados = self.gestor.filtrar_registros(criterio)

            self.actualizar_tabla(
                encontrados,
                f"Coincidencias encontradas: {len(encontrados)}"
            )

            if not encontrados:
                messagebox.showinfo(
                    "Consulta",
                    "No se encontraron contactos."
                )

        else:
            registros = self.gestor.cargar_registros()
            self.actualizar_tabla(registros)

    def editar(self):

        if self.contacto_actual is None:
            messagebox.showwarning(
                "Atención",
                "Seleccione un contacto de la tabla."
            )
            return

        try:
            nuevo = self.obtener_contacto()

            self.gestor.modificar_registro(
                self.contacto_actual,
                nuevo
            )

        except ValueError as error:
            messagebox.showerror("Error al modificar", str(error))
            return

        messagebox.showinfo(
            "Actualización",
            "La información fue modificada correctamente."
        )

        self.reiniciar()
        self.actualizar_tabla(self.gestor.cargar_registros())

    def borrar(self):

        if self.contacto_actual is None:
            messagebox.showwarning(
                "Atención",
                "Seleccione primero el contacto que desea eliminar."
            )
            return

        confirmar = messagebox.askyesno(
            "Confirmar eliminación",
            f"¿Desea eliminar el contacto {self.contacto_actual}?"
        )

        if not confirmar:
            return

        try:
            self.gestor.quitar_registro(self.contacto_actual)

        except ValueError as error:
            messagebox.showerror("Error", str(error))
            return

        self.reiniciar()

        self.actualizar_tabla(
            self.gestor.cargar_registros(),
            "El contacto fue eliminado."
        )


# ======================== EJECUCIÓN ========================

if __name__ == "__main__":
    aplicacion = AdministradorAgenda()
    aplicacion.mainloop()
