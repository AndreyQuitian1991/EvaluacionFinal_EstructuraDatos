# Curso: Estructura de Datos

# Fase 2: Fundamentos de Abstracción y Modelado de Datos

# Estudiante: Anderson Andrey Quitian Pérez

# Grupo: 272

# Aplicación: Sabor & Sazón

# Aplicación para gestionar los datos de los clientes y calcular

# el costo total del servicio según el número de sesiones

# y el tipo de menú seleccionado.



# Importamos las herramientas que utilizaremos en la aplicación.

import tkinter as tk
import sys

from tkinter import messagebox

from datetime import datetime





# Creamos la clase principal para gestionar los datos de los clientes.

class GestionClientes:



    # Inicializamos el objeto con los datos necesarios del cliente.

    def __init__(self, identificacion, nombreCompleto, genero, tipoMenu,

                 numeroSesiones, fechaRegistro, costoSesion):

        self.identificacion = identificacion

        self.nombreCompleto = nombreCompleto

        self.genero = genero

        self.tipoMenu = tipoMenu

        self.numeroSesiones = numeroSesiones

        self.fechaRegistro = fechaRegistro

        self.costoSesion = costoSesion



    # Calculamos el costo total multiplicando sesiones por costo de sesión.

    def calcularCostoTotal(self, numeroSesiones, costoSesion):

        return numeroSesiones * costoSesion





# Creamos la ventana principal de la aplicación.

ventana = tk.Tk()



# Definimos el título y el tamaño inicial de la ventana.

ventana.title("SABOR & SAZÓN")

ventana.geometry("800x600")



# Establecemos el color de fondo de la aplicación.

ventana.configure(bg="lightblue")



# Guardamos la contraseña definida para el acceso.

passwordCorrecta = "1793"



# Esta variable permitirá conservar el cliente registrado.

cliente = None





# Creamos la pantalla principal de acceso.

titulo = tk.Label(

    ventana,

    text="SABOR & SAZÓN",

    font=("Arial", 30, "bold"),

    bg="lightblue"

)

titulo.pack(pady=10)



# Mostramos el nombre del autor de la aplicación.

autor = tk.Label(

    ventana,

    text="Anderson Andrey Quitian Pérez",

    font=("Arial", 14),

    bg="lightblue"

)

autor.pack()



# Creamos la etiqueta para solicitar la contraseña.

etiquetaPassword = tk.Label(

    ventana,

    text="Contraseña:",

    font=("Arial", 14),

    bg="lightblue"

)

etiquetaPassword.pack()



# Creamos el campo donde se ingresará la contraseña.

entradaPassword = tk.Entry(

    ventana,

    font=("Arial", 14),

    show="*"

)

entradaPassword.pack()





# Creamos la función que verifica la contraseña de acceso.

def verificarPassword():

    passwordIngresada = entradaPassword.get()



    # Comprobamos si la contraseña ingresada es correcta.

    if passwordIngresada == passwordCorrecta:

        titulo.pack_forget()

        autor.pack_forget()

        etiquetaPassword.pack_forget()

        entradaPassword.pack_forget()

        botonIngresar.pack_forget()

        mostrarFormulario()

    else:

        messagebox.showerror(

            "Acceso",

            "Contraseña incorrecta."

        )





# Creamos el botón para ingresar a la aplicación.

botonIngresar = tk.Button(

    ventana,

    text="INGRESAR",

    command=verificarPassword

)

botonIngresar.pack(pady=10)





# Creamos el formulario de registro de clientes.

def mostrarFormulario():



    # Mostramos el título del formulario.

    tituloFormulario = tk.Label(

        ventana,

        text="REGISTRO DE CLIENTE",

        font=("Arial", 20, "bold"),

        bg="lightblue"

    )

    tituloFormulario.pack(pady=10)



    # Creamos el campo para la identificación.

    etiquetaIdentificacion = tk.Label(

        ventana,

        text="Identificación:",

        font=("Arial", 12),

        bg="lightblue"

    )

    etiquetaIdentificacion.pack()



    entradaIdentificacion = tk.Entry(

        ventana,

        font=("Arial", 12)

    )

    entradaIdentificacion.pack()



    # Creamos el campo para el nombre completo.

    etiquetaNombre = tk.Label(

        ventana,

        text="Nombre completo:",

        font=("Arial", 12),

        bg="lightblue"

    )

    etiquetaNombre.pack()



    entradaNombre = tk.Entry(

        ventana,

        font=("Arial", 12)

    )

    entradaNombre.pack()



    # Creamos el campo para seleccionar el género.

    etiquetaGenero = tk.Label(

        ventana,

        text="Género:",

        font=("Arial", 12),

        bg="lightblue"

    )

    etiquetaGenero.pack()



    genero = tk.StringVar(value="Masculino")



    opcionMasculino = tk.Radiobutton(

        ventana,

        text="Masculino",

        variable=genero,

        value="Masculino",

        bg="lightblue"

    )

    opcionMasculino.pack()



    opcionFemenino = tk.Radiobutton(

        ventana,

        text="Femenino",

        variable=genero,

        value="Femenino",

        bg="lightblue"

    )

    opcionFemenino.pack()



    # Creamos el campo para seleccionar el tipo de menú.

    etiquetaMenu = tk.Label(

        ventana,

        text="Tipo de menú:",

        font=("Arial", 12),

        bg="lightblue"

    )

    etiquetaMenu.pack()



    tipoMenu = tk.StringVar(value="Ejecutivo")



    # Definimos el precio correspondiente a cada tipo de menú.

    preciosMenus = {

        "Ejecutivo": 35000,

        "Vegetariano": 28000,

        "Degustación": 75000,

        "Infantil": 20000,

        "Gourmet": 95000

    }



    # Creamos el campo donde se mostrará el costo por sesión.

    costoSesion = tk.StringVar(value="35000")



    entradaCosto = tk.Entry(

        ventana,

        textvariable=costoSesion,

        font=("Arial", 12),

        state="disabled"

    )



    # Creamos las cinco opciones de menú.

    def actualizarCosto():

        costoSesion.set(str(preciosMenus[tipoMenu.get()]))



    opcionEjecutivo = tk.Radiobutton(

        ventana,

        text="Ejecutivo",

        variable=tipoMenu,

        value="Ejecutivo",

        command=actualizarCosto,

        bg="lightblue"

    )

    opcionEjecutivo.pack()



    opcionVegetariano = tk.Radiobutton(

        ventana,

        text="Vegetariano",

        variable=tipoMenu,

        value="Vegetariano",

        command=actualizarCosto,

        bg="lightblue"

    )

    opcionVegetariano.pack()



    opcionDegustacion = tk.Radiobutton(

        ventana,

        text="Degustación",

        variable=tipoMenu,

        value="Degustación",

        command=actualizarCosto,

        bg="lightblue"

    )

    opcionDegustacion.pack()



    opcionInfantil = tk.Radiobutton(

        ventana,

        text="Infantil",

        variable=tipoMenu,

        value="Infantil",

        command=actualizarCosto,

        bg="lightblue"

    )

    opcionInfantil.pack()



    opcionGourmet = tk.Radiobutton(

        ventana,

        text="Gourmet",

        variable=tipoMenu,

        value="Gourmet",

        command=actualizarCosto,

        bg="lightblue"

    )

    opcionGourmet.pack()



    # Creamos el campo para indicar el número de sesiones.

    etiquetaSesiones = tk.Label(

        ventana,

        text="Número de sesiones:",

        font=("Arial", 12),

        bg="lightblue"

    )

    etiquetaSesiones.pack()



    entradaSesiones = tk.Entry(

        ventana,

        font=("Arial", 12)

    )

    entradaSesiones.pack()



    # Mostramos la etiqueta y el costo por sesión.

    etiquetaCosto = tk.Label(

        ventana,

        text="Costo por sesión:",

        font=("Arial", 12),

        bg="lightblue"

    )

    etiquetaCosto.pack()

    entradaCosto.pack()



    # Mostramos inicialmente el costo del menú seleccionado.

    actualizarCosto()



    # Creamos la función para guardar el registro.

    def guardarRegistro():

        global cliente



        identificacion = entradaIdentificacion.get().strip()

        nombreCompleto = entradaNombre.get().strip()

        generoSeleccionado = genero.get()

        tipoMenuSeleccionado = tipoMenu.get()



        # Validamos los datos básicos antes de guardar.

        if not identificacion or not nombreCompleto:

            messagebox.showwarning(

                "Datos incompletos",

                "Ingrese la identificación y el nombre completo."

            )

            return



        # Validamos que el número de sesiones sea correcto.

        try:

            numeroSesiones = int(entradaSesiones.get())

            if numeroSesiones <= 0:

                raise ValueError

        except ValueError:

            messagebox.showwarning(

                "Dato incorrecto",

                "El número de sesiones debe ser un número mayor que cero."

            )

            return



        # Generamos automáticamente la fecha del registro.

        fechaRegistro = datetime.now()



        # Obtenemos el costo correspondiente al menú seleccionado.

        costoSesionActual = preciosMenus[tipoMenuSeleccionado]



        # Creamos el objeto con la información del cliente.

        cliente = GestionClientes(

            identificacion,

            nombreCompleto,

            generoSeleccionado,

            tipoMenuSeleccionado,

            numeroSesiones,

            fechaRegistro,

            costoSesionActual

        )



        # Calculamos el costo total del servicio.

        total = cliente.calcularCostoTotal(

            cliente.numeroSesiones,

            cliente.costoSesion

        )



        # Mostramos la confirmación del registro.

        messagebox.showinfo(

            "Registro guardado",

            f"Registro guardado correctamente.\n"

            f"Costo total: ${total:,}"

        )



    # Creamos la función que muestra el reporte del cliente.

    def mostrarReporte():



        # Verificamos que exista un registro antes de generar el reporte.

        if cliente is None:

            messagebox.showwarning(

                "Sin registro",

                "Primero debe guardar un registro."

            )

            return



        # Calculamos nuevamente el costo total para mostrarlo en el reporte.

        total = cliente.calcularCostoTotal(

            cliente.numeroSesiones,

            cliente.costoSesion

        )



        # Organizamos la información del cliente.

        reporte = (

            "REPORTE DEL CLIENTE\n\n"

            f"Identificación: {cliente.identificacion}\n"

            f"Nombre completo: {cliente.nombreCompleto}\n"

            f"Género: {cliente.genero}\n"

            f"Tipo de menú: {cliente.tipoMenu}\n"

            f"Número de sesiones: {cliente.numeroSesiones}\n"

            f"Fecha de registro: "

            f"{cliente.fechaRegistro.strftime('%d/%m/%Y %H:%M')}\n"

            f"Costo por sesión: ${cliente.costoSesion:,}\n"

            f"Costo total: ${total:,}"

        )



        # Mostramos el reporte al usuario.

        messagebox.showinfo(

            "Reporte del cliente",

            reporte

        )



    # Creamos la función para salir de la aplicación.

    def salir():

        confirmar = messagebox.askyesno(

            "Salir",

            "¿Está seguro de que desea salir?"

        )



        if confirmar:

            ventana.destroy()



    # Creamos el botón para guardar el registro.

    botonGuardar = tk.Button(

        ventana,

        text="GUARDAR REGISTRO",

        command=guardarRegistro

    )

    botonGuardar.pack(pady=5)



    # Creamos el botón para calcular y mostrar el reporte.

    botonReporte = tk.Button(

        ventana,

        text="CALCULAR Y MOSTRAR REPORTE",

        command=mostrarReporte

    )

    botonReporte.pack(pady=5)



    # Creamos el botón para salir de la aplicación.

    botonSalir = tk.Button(

        ventana,

        text="SALIR",

        command=salir

    )

    botonSalir.pack(pady=5)





# Cuando se abre desde EvaluacionFinal.py, la contraseña FINAL ya fue validada.
# Por eso se omite la pantalla de acceso de esta fase y se muestra el formulario.
if "--integrated" in sys.argv:
    for elemento in ventana.winfo_children():
        elemento.destroy()
    mostrarFormulario()

# Si se ejecuta este archivo por separado, conserva su acceso original.
ventana.mainloop()

