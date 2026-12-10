<div align="center">
  <img src="https://raw.githubusercontent.com/notvec00/poo-actividad-1/main/img/UNAL_Logosimbolo.svg.webp" alt="Logo UNAL" width="200">
</div>

# poo-actividad-6

**Semestre:** 2026-2S
**Docente:** Walter H. Arboleda
**Estudiante:** Victor Manuel Rivas Morales

## Tema
Interfaz gráfica y archivos de texto: formulario con los botones **Create**, **Read**, **Update** y **Delete** (CRUD) sobre un archivo de texto, basado en el material guía [File Handling in Java with CRUD operations](https://www.geeksforgeeks.org/java/file-handling-in-java-with-crud-operations/) y llevado a Python con Tkinter.

Cada contacto se guarda en `contactos.txt` en una línea con el formato `Nombre!Número` (el `!` es el separador, como en la guía).

| Botón | Funcionamiento |
|---|---|
| **Create** | Agrega el contacto al final del archivo si no existe ya ese nombre o ese número |
| **Read** | Lee todo el archivo, muestra los contactos en la tabla y en un mensaje |
| **Update** | Busca el contacto por nombre y cambia su número; reescribe el archivo usando `temp.txt` |
| **Delete** | Busca el contacto por nombre, pide confirmación y lo elimina; reescribe el archivo usando `temp.txt` |

Al hacer clic en una fila de la tabla sus datos se cargan en los campos. Los errores (nombre vacío, número con letras, contacto repetido o inexistente) se muestran con cuadros de diálogo.

## Ejecución
```bash
python3 Actividad6_py/crud_contactos.py
```
El archivo `contactos.txt` se crea (si no existe) en la misma carpeta del programa.

## Contenido
Código en archivo `.py`
- [`crud_contactos.py`](Actividad6_py/crud_contactos.py) — clases `Contacto`, `ArchivoContactos` y `VentanaPrincipal`
- [`contactos.txt`](Actividad6_py/contactos.txt) — archivo de texto de ejemplo
- [`actividad6_poo.ipynb`](Actividad6_py/actividad6_poo.ipynb) — versión para Google Colab (interfaz con ipywidgets)

Interfaz de usuario
- [`Ventana principal`](Interfaz/principal.png)
- Create — [datos](Interfaz/create_llenado.png), [contacto agregado](Interfaz/create_ok.png), [contacto repetido](Interfaz/create_duplicado.png), [número inválido](Interfaz/numero_invalido.png)
- Read — [contactos leídos](Interfaz/read.png)
- Update — [contacto seleccionado](Interfaz/update_llenado.png), [número actualizado](Interfaz/update_ok.png), [contacto inexistente](Interfaz/update_no_existe.png)
- Delete — [confirmación](Interfaz/delete_confirmar.png), [contacto eliminado](Interfaz/delete_ok.png)
- [`Estado final del archivo`](Interfaz/archivo_final.png)

Diagramas
- [`Diagrama de clases`](Diagramas/clase.png)
- [`Diagrama de casos de uso`](Diagramas/casos_uso.png)

## Notebook (Google Colab)
🔗 [Ver notebook en Colab](https://colab.research.google.com/github/notvec00/poo-actividad-6/blob/main/Actividad6_py/actividad6_poo.ipynb)

## PDF
- [`PDF con código, interfaz y diagramas`](Actividad6_py/actividad6_poo.pdf)
