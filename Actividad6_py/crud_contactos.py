import os
import tkinter as tk
from tkinter import ttk, messagebox


class ContactoExistenteError(Exception):
    pass


class ContactoNoEncontradoError(Exception):
    pass


class Contacto:
    SEPARADOR = '!'

    def __init__(self, nombre, numero):
        self.nombre = nombre
        self.numero = numero

    def getNombre(self):
        return self.nombre

    def getNumero(self):
        return self.numero

    def setNumero(self, numero):
        self.numero = numero

    def convertir_linea(self):
        return f'{self.nombre}{Contacto.SEPARADOR}{self.numero}'

    @staticmethod
    def desde_linea(linea):
        partes = linea.strip().split(Contacto.SEPARADOR)
        return Contacto(partes[0], int(partes[1]))


class ArchivoContactos:
    def __init__(self, ruta):
        self.ruta = ruta
        self.ruta_temporal = os.path.join(os.path.dirname(ruta), 'temp.txt')
        self.crear_archivo()

    def crear_archivo(self):
        if not os.path.exists(self.ruta):
            open(self.ruta, 'w', encoding='utf-8').close()

    def leer_contactos(self):
        contactos = []
        with open(self.ruta, 'r', encoding='utf-8') as archivo:
            for linea in archivo:
                if linea.strip():
                    contactos.append(Contacto.desde_linea(linea))
        return contactos

    def buscar(self, nombre):
        for contacto in self.leer_contactos():
            if contacto.getNombre() == nombre:
                return contacto
        return None

    def crear(self, contacto):
        for c in self.leer_contactos():
            if c.getNombre() == contacto.getNombre() or c.getNumero() == contacto.getNumero():
                raise ContactoExistenteError('El nombre o el número ya existen')
        with open(self.ruta, 'a', encoding='utf-8') as archivo:
            archivo.write(contacto.convertir_linea() + '\n')

    def actualizar(self, nombre, nuevo_numero):
        if self.buscar(nombre) is None:
            raise ContactoNoEncontradoError('El contacto no existe')
        for c in self.leer_contactos():
            if c.getNumero() == nuevo_numero and c.getNombre() != nombre:
                raise ContactoExistenteError('El número ya pertenece a otro contacto')
        self.reescribir(nombre, nuevo_numero)

    def eliminar(self, nombre):
        if self.buscar(nombre) is None:
            raise ContactoNoEncontradoError('El contacto no existe')
        self.reescribir(nombre, None)

    def reescribir(self, nombre, nuevo_numero):
        # Se copia el archivo línea por línea a un temporal, cambiando o
        # saltando el contacto, y luego el temporal reemplaza al original.
        with open(self.ruta, 'r', encoding='utf-8') as original, \
                open(self.ruta_temporal, 'w', encoding='utf-8') as temporal:
            for linea in original:
                if not linea.strip():
                    continue
                contacto = Contacto.desde_linea(linea)
                if contacto.getNombre() == nombre:
                    if nuevo_numero is None:
                        continue
                    contacto.setNumero(nuevo_numero)
                temporal.write(contacto.convertir_linea() + '\n')
        with open(self.ruta_temporal, 'r', encoding='utf-8') as temporal, \
                open(self.ruta, 'w', encoding='utf-8') as original:
            original.write(temporal.read())
        os.remove(self.ruta_temporal)


def centrar(ventana, ancho, alto):
    x = (ventana.winfo_screenwidth() - ancho) // 2
    y = (ventana.winfo_screenheight() - alto) // 2
    ventana.geometry(f'{ancho}x{alto}+{x}+{y}')


class VentanaPrincipal(tk.Tk):
    def __init__(self, ruta_archivo=None):
        super().__init__()
        if ruta_archivo is None:
            ruta_archivo = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'contactos.txt')
        self.archivo = ArchivoContactos(ruta_archivo)
        self.inicio()
        self.title('CRUD de contactos - Archivo de texto')
        centrar(self, 460, 440)
        self.resizable(False, False)
        self.cargar_tabla()

    def inicio(self):
        self.nombre = tk.Label(self, text='Nombre:', anchor='w')
        self.nombre.place(x=20, y=20, width=100, height=23)
        self.campo_nombre = tk.Entry(self)
        self.campo_nombre.place(x=130, y=20, width=310, height=23)

        self.numero = tk.Label(self, text='Número:', anchor='w')
        self.numero.place(x=20, y=55, width=100, height=23)
        self.campo_numero = tk.Entry(self)
        self.campo_numero.place(x=130, y=55, width=310, height=23)

        self.boton_crear = tk.Button(self, text='Create', command=self.crear)
        self.boton_crear.place(x=20, y=95, width=95, height=28)
        self.boton_leer = tk.Button(self, text='Read', command=self.leer)
        self.boton_leer.place(x=125, y=95, width=95, height=28)
        self.boton_actualizar = tk.Button(self, text='Update', command=self.actualizar)
        self.boton_actualizar.place(x=230, y=95, width=95, height=28)
        self.boton_eliminar = tk.Button(self, text='Delete', command=self.eliminar)
        self.boton_eliminar.place(x=335, y=95, width=105, height=28)

        self.titulo_tabla = tk.Label(self, text=f'Contactos en {os.path.basename(self.archivo.ruta)}:', anchor='w')
        self.titulo_tabla.place(x=20, y=140, width=300, height=23)

        self.tabla = ttk.Treeview(self, columns=('nombre', 'numero'), show='headings')
        self.tabla.heading('nombre', text='Nombre')
        self.tabla.heading('numero', text='Número')
        self.tabla.column('nombre', width=200)
        self.tabla.column('numero', width=200)
        self.tabla.place(x=20, y=168, width=420, height=215)
        self.tabla.bind('<<TreeviewSelect>>', self.seleccionar)

        self.limpiar = tk.Button(self, text='Limpiar campos', command=self.limpiar_campos)
        self.limpiar.place(x=20, y=395, width=420, height=28)

    def cargar_tabla(self):
        for fila in self.tabla.get_children():
            self.tabla.delete(fila)
        contactos = self.archivo.leer_contactos()
        for contacto in contactos:
            self.tabla.insert('', tk.END, values=(contacto.getNombre(), contacto.getNumero()))
        return contactos

    def seleccionar(self, evento):
        seleccion = self.tabla.selection()
        if seleccion:
            nombre, numero = self.tabla.item(seleccion[0], 'values')
            self.limpiar_campos()
            self.campo_nombre.insert(0, nombre)
            self.campo_numero.insert(0, numero)

    def limpiar_campos(self):
        self.campo_nombre.delete(0, tk.END)
        self.campo_numero.delete(0, tk.END)

    def obtener_nombre(self):
        nombre = self.campo_nombre.get().strip()
        if nombre == '' or Contacto.SEPARADOR in nombre:
            raise ValueError('nombre')
        return nombre

    def obtener_numero(self):
        numero = self.campo_numero.get().strip()
        if not numero.isdigit():
            raise ValueError('numero')
        return int(numero)

    def mostrar_error_dato(self, error):
        if str(error) == 'nombre':
            messagebox.showerror('Error', f'Ingrese un nombre válido (sin el carácter "{Contacto.SEPARADOR}")', parent=self)
        else:
            messagebox.showerror('Error', 'El número debe contener solo dígitos', parent=self)

    def crear(self):
        try:
            contacto = Contacto(self.obtener_nombre(), self.obtener_numero())
            self.archivo.crear(contacto)
            self.cargar_tabla()
            self.limpiar_campos()
            messagebox.showinfo('Create', f'Contacto {contacto.getNombre()} agregado al archivo', parent=self)
        except ValueError as e:
            self.mostrar_error_dato(e)
        except ContactoExistenteError:
            messagebox.showerror('Error', 'Ya existe un contacto con ese nombre o número', parent=self)
        except OSError:
            messagebox.showerror('Error', 'No se pudo escribir el archivo', parent=self)

    def leer(self):
        try:
            contactos = self.cargar_tabla()
            texto = ''
            for c in contactos:
                texto += f'Nombre: {c.getNombre()}\nNúmero: {c.getNumero()}\n\n'
            if texto == '':
                texto = 'El archivo no tiene contactos'
            messagebox.showinfo('Read', f'Contactos leídos: {len(contactos)}\n\n{texto}', parent=self)
        except (OSError, ValueError, IndexError):
            messagebox.showerror('Error', 'No se pudo leer el archivo', parent=self)

    def actualizar(self):
        try:
            nombre = self.obtener_nombre()
            numero = self.obtener_numero()
            self.archivo.actualizar(nombre, numero)
            self.cargar_tabla()
            self.limpiar_campos()
            messagebox.showinfo('Update', f'Número de {nombre} actualizado a {numero}', parent=self)
        except ValueError as e:
            self.mostrar_error_dato(e)
        except ContactoNoEncontradoError:
            messagebox.showerror('Error', 'El nombre ingresado no existe en el archivo', parent=self)
        except ContactoExistenteError:
            messagebox.showerror('Error', 'Ese número ya pertenece a otro contacto', parent=self)
        except OSError:
            messagebox.showerror('Error', 'No se pudo actualizar el archivo', parent=self)

    def eliminar(self):
        try:
            nombre = self.obtener_nombre()
            if not messagebox.askyesno('Delete', f'¿Desea eliminar el contacto {nombre}?', parent=self):
                return
            self.archivo.eliminar(nombre)
            self.cargar_tabla()
            self.limpiar_campos()
            messagebox.showinfo('Delete', f'Contacto {nombre} eliminado del archivo', parent=self)
        except ValueError as e:
            self.mostrar_error_dato(e)
        except ContactoNoEncontradoError:
            messagebox.showerror('Error', 'El nombre ingresado no existe en el archivo', parent=self)
        except OSError:
            messagebox.showerror('Error', 'No se pudo actualizar el archivo', parent=self)


def main():
    mi_ventana_principal = VentanaPrincipal()
    mi_ventana_principal.mainloop()


if __name__ == "__main__":
    main()
