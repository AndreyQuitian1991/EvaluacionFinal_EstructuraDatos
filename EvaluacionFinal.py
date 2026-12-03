import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os

NOMBRE_ESTUDIANTE = "Anderson Andrey Quitian Pérez"
NOMBRE_APLICACION = "EVALUACIÓN FINAL"
CURSO = "Estructura de Datos"
CODIGO_CURSO = "301305"
GRUPO = "272"
TUTORA = "Nidian Yoana Bastidas Alba"
PASSWORD = "FINAL"
CARPETA_PROGRAMA = os.path.dirname(os.path.abspath(__file__))


class EvaluacionFinal:
    def __init__(self, ventana):
        self.ventana = ventana
        self.ventana.title("Evaluación Final - Estructura de Datos")
        self.ventana.geometry("850x600")
        self.ventana.resizable(False, False)
        self.ventana.configure(bg="#EAF2F8")
        self.mostrar_inicio()

    def limpiar_ventana(self):
        for elemento in self.ventana.winfo_children():
            elemento.destroy()

    def mostrar_inicio(self):
        self.limpiar_ventana()
        tk.Label(self.ventana, text=NOMBRE_APLICACION, font=("Arial", 28, "bold"), bg="#EAF2F8", fg="#17365D").pack(pady=25)
        tk.Label(self.ventana, text=NOMBRE_ESTUDIANTE, font=("Arial", 16), bg="#EAF2F8").pack(pady=8)
        tk.Label(self.ventana, text=f"{CURSO} - Código {CODIGO_CURSO}", font=("Arial", 13), bg="#EAF2F8").pack(pady=5)
        tk.Label(self.ventana, text=f"Grupo: {GRUPO}", font=("Arial", 12), bg="#EAF2F8").pack(pady=5)
        tk.Label(self.ventana, text=f"Tutora: {TUTORA}", font=("Arial", 12), bg="#EAF2F8").pack(pady=5)
        tk.Label(self.ventana, text="Contraseña de acceso:", font=("Arial", 14), bg="#EAF2F8").pack(pady=(30, 8))
        self.entrada_password = tk.Entry(self.ventana, font=("Arial", 15), show="*", justify="center", width=25)
        self.entrada_password.pack(pady=5)
        tk.Button(self.ventana, text="INGRESAR", font=("Arial", 12, "bold"), bg="#2874A6", fg="white", width=18, command=self.verificar_password).pack(pady=20)
        self.entrada_password.bind("<Return>", lambda event: self.verificar_password())
        self.entrada_password.focus_set()

    def verificar_password(self):
        if self.entrada_password.get() == PASSWORD:
            self.mostrar_menu()
        else:
            messagebox.showerror("Acceso denegado", "La contraseña ingresada es incorrecta.")
            self.entrada_password.delete(0, tk.END)
            self.entrada_password.focus_set()

    def mostrar_menu(self):
        self.limpiar_ventana()
        tk.Label(self.ventana, text="MENÚ DE OPCIONES", font=("Arial", 25, "bold"), bg="#EAF2F8", fg="#17365D").pack(pady=35)
        tk.Label(self.ventana, text=NOMBRE_ESTUDIANTE, font=("Arial", 13), bg="#EAF2F8").pack(pady=5)
        tk.Label(self.ventana, text="Seleccione la aplicación que desea ejecutar", font=("Arial", 13), bg="#EAF2F8").pack(pady=20)
        opciones = [
            ("FASE 2 - SABOR & SAZÓN", "Fase2_SaborSazon.py", "#AED6F1"),
            ("FASE 3 - COMPENSÁNDOTE", "Fase3_Compensandote.py", "#D5F5E3"),
            ("FASE 4 - ÁRBOLES BINARIOS", "Fase4_ArbolesBinarios.py", "#FCF3CF"),
        ]
        for texto, archivo, color in opciones:
            tk.Button(self.ventana, text=texto, font=("Arial", 13, "bold"), bg=color, width=35, height=2, command=lambda a=archivo: self.abrir_programa(a)).pack(pady=10)
        tk.Button(self.ventana, text="SALIR", font=("Arial", 12, "bold"), bg="#CD6155", fg="white", width=18, command=self.ventana.destroy).pack(pady=25)

    def abrir_programa(self, nombre_archivo):
        ruta_programa = os.path.join(CARPETA_PROGRAMA, nombre_archivo)
        if not os.path.isfile(ruta_programa):
            messagebox.showerror("Archivo no encontrado", f"No se encontró el archivo:\n{ruta_programa}")
            return
        try:
            subprocess.Popen([sys.executable, ruta_programa, "--integrated"], cwd=CARPETA_PROGRAMA)
        except Exception as error:
            messagebox.showerror("Error al abrir la aplicación", str(error))


if __name__ == "__main__":
    ventana = tk.Tk()
    aplicacion = EvaluacionFinal(ventana)
    ventana.mainloop()
