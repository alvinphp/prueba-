
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import os


class CargadorImagenes:
    def __init__(self, root):
        self.root = root
        self.root.title("Cargador de Imágenes GIS")
        self.root.geometry("900x600")
        self.root.configure(bg="#f5f5f5")

        # Lista de rutas seleccionadas
        self.archivos = []

        # Crear menú
        self.crear_menu()

        # Crear interfaz
        self.crear_interfaz()

    def crear_menu(self):
        # Barra de menú principal
        barra_menu = tk.Menu(self.root)

        # Menú Archivo
        menu_archivo = tk.Menu(barra_menu, tearoff=0)
        menu_archivo.add_command(
            label="Salir",
            command=self.salir
        )

        # Agregar menú a la barra
        barra_menu.add_cascade(
            label="Archivo",
            menu=menu_archivo
        )

        # Asignar barra de menú a la ventana
        self.root.config(menu=barra_menu)

    def salir(self):
        respuesta = messagebox.askyesno(
            "Salir",
            "¿Desea cerrar la aplicación?"
        )

        if respuesta:
            self.root.destroy()

    def crear_interfaz(self):
        # Título
        tk.Label(
            self.root,
            text="Sistema de Carga de Imágenes",
            font=("Arial", 22, "bold"),
            bg="#f5f5f5",
            fg="#1f3b4d"
        ).pack(pady=20)

        tk.Label(
            self.root,
            text="Seleccione una o múltiples imágenes sin límite",
            font=("Arial", 11),
            bg="#f5f5f5"
        ).pack(pady=5)

        # Botón principal
        tk.Button(
            self.root,
            text="Cargar Imágenes",
            width=30,
            height=2,
            bg="#2196F3",
            fg="white",
            font=("Arial", 11, "bold"),
            command=self.cargar_imagenes
        ).pack(pady=15)

        # Frame de botones secundarios
        frame_botones = tk.Frame(self.root, bg="#f5f5f5")
        frame_botones.pack(pady=5)

        tk.Button(
            frame_botones,
            text="Limpiar Lista",
            width=15,
            height=2,
            bg="#FF9800",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.limpiar_lista
        ).grid(row=0, column=0, padx=10)

        tk.Button(
            frame_botones,
            text="Procesar Imágenes",
            width=20,
            height=2,
            bg="#673AB7",
            fg="white",
            font=("Arial", 10, "bold"),
            command=self.procesar_imagenes
        ).grid(row=0, column=1, padx=10)

        # Información
        self.lbl_total = tk.Label(
            self.root,
            text="Total de imágenes: 0",
            font=("Arial", 11, "bold"),
            bg="#f5f5f5",
            fg="#333333"
        )
        self.lbl_total.pack(pady=10)

        # Tabla
        columnas = ("numero", "nombre", "ruta")
        self.tree = ttk.Treeview(
            self.root,
            columns=columnas,
            show="headings",
            height=18
        )

        self.tree.heading("numero", text="#")
        self.tree.heading("nombre", text="Nombre del Archivo")
        self.tree.heading("ruta", text="Ruta Completa")

        self.tree.column("numero", width=50, anchor="center")
        self.tree.column("nombre", width=220)
        self.tree.column("ruta", width=580)

        self.tree.pack(fill="both", expand=True, padx=20, pady=10)

    def tipos_archivo(self):
        return [
            (
                "Imágenes y datos GIS",
                "*.tif *.tiff *.img *.jpg *.jpeg *.png *.bmp"
            ),
            ("Todos los archivos", "*.*")
        ]

    def cargar_imagenes(self):
        archivos = filedialog.askopenfilenames(
            title="Seleccionar una o más imágenes",
            filetypes=self.tipos_archivo()
        )

        if not archivos:
            return

        archivos = list(archivos)

        # Agregar archivos sin duplicarlos
        for archivo in archivos:
            if archivo not in self.archivos:
                self.archivos.append(archivo)

        # Actualizar tabla
        self.actualizar_tabla()

    def actualizar_tabla(self):
        # Limpiar tabla
        for item in self.tree.get_children():
            self.tree.delete(item)

        # Agregar archivos
        for i, ruta in enumerate(self.archivos, start=1):
            nombre = os.path.basename(ruta)
            self.tree.insert("", "end", values=(i, nombre, ruta))

        # Actualizar contador
        self.lbl_total.config(
            text=f"Total de imágenes: {len(self.archivos)}"
        )

    def limpiar_lista(self):
        self.archivos = []
        self.actualizar_tabla()

    def procesar_imagenes(self):
        if not self.archivos:
            messagebox.showwarning(
                "Advertencia",
                "No se han seleccionado imágenes."
            )
            return

        mensaje = "Imágenes seleccionadas:\n\n"

        for i, ruta in enumerate(self.archivos, start=1):
            mensaje += f"{i}. {os.path.basename(ruta)}\n"

        mensaje += (
            "\nAquí puedes ejecutar ArcPy, TensorFlow "
            "o cualquier otro proceso."
        )

        messagebox.showinfo("Procesamiento", mensaje)


if __name__ == "__main__":
    root = tk.Tk()
    app = CargadorImagenes(root)
    root.mainloop()