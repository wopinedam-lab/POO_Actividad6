# Actividad 6 – Agenda de contactos

**Programación Orientada a Objetos | 2026-2S**  
Universidad Nacional de Colombia – Sede Medellín

---

## 1. ¿En qué consiste el proyecto?

Este proyecto consiste en desarrollar una aplicación de escritorio que permite administrar una agenda de contactos mediante una interfaz gráfica construida con Python y Tkinter.

La aplicación facilita el registro y la organización de información personal, como nombres, números telefónicos y correos electrónicos. Además, permite consultar, modificar y eliminar registros sin necesidad de editar manualmente el archivo donde se almacenan los datos.

## 2. Funcionalidades principales

El programa implementa las cuatro operaciones fundamentales del modelo CRUD:

| Funcionalidad | Descripción |
|---|---|
| **Crear** | Registra nuevos contactos con su respectiva información. |
| **Consultar** | Presenta los contactos almacenados y permite realizar búsquedas. |
| **Modificar** | Actualiza la información de un contacto previamente seleccionado. |
| **Eliminar** | Retira un contacto de la agenda después de solicitar confirmación. |
| **vaciar** | Limpia los campos de nombre, correo y número telefónico para dejar el formulario listo para realizar una nueva búsqueda, registrar un contacto o actualizar información. |

## 3. Almacenamiento de información

Para conservar los registros se utiliza un archivo de texto llamado `contactos.txt`.

Cada contacto ocupa una línea y sus datos se separan mediante punto y coma, siguiendo esta estructura:

`nombre;teléfono;correo`

El archivo se genera automáticamente cuando se ejecuta el programa por primera vez, por lo que no es necesario crearlo manualmente.

## 4. Herramientas utilizadas

- **Python:** lenguaje utilizado para desarrollar la aplicación.
- **Tkinter:** biblioteca encargada de construir la interfaz gráfica.
- **Archivos de texto:** mecanismo empleado para guardar y recuperar los contactos.

**Requisitos:** Python 3.8 o una versión posterior. No se necesitan paquetes adicionales.

## 5. Instalación y ejecución

Para probar el proyecto, primero se debe descargar el repositorio:

```bash
git clone https://github.com/wopinedam-lab/POO_Actividad6.git
```

Ingresar a la carpeta del proyecto:

```bash
cd POO_Actividad6
```

Finalmente, ejecutar el archivo principal:

```bash
python agenda.py
```

## 6. Guía de utilización

1. **Agregar un contacto:** completar los campos del formulario y seleccionar la opción para crear el registro.
2. **Consultar información:** utilizar la opción de lectura para visualizar todos los contactos o buscar uno mediante sus datos.
3. **Editar un registro:** seleccionar un contacto de la tabla, cambiar la información necesaria y guardar los cambios.
4. **Quitar un contacto:** elegir el registro correspondiente y confirmar su eliminación.

## 7. Controles y validaciones

Para mantener la consistencia de la información, el programa contempla las siguientes restricciones:

- El nombre debe estar diligenciado y no puede estar duplicado.
- El teléfono debe contener entre 7 y 15 dígitos y puede incluir el signo `+` al comienzo.
- El correo electrónico debe cumplir con una estructura válida.
- No se permite utilizar el carácter `;` dentro de los campos, ya que funciona como separador de los datos.

## 8. Organización del programa

El desarrollo se encuentra dividido en tres componentes principales:

- **Contacto:** representa cada registro de la agenda y contiene sus respectivos datos y validaciones.
- **RepositorioContactos:** administra la información almacenada en el archivo de texto y ejecuta las operaciones CRUD.
- **VentanaAgenda:** controla la interfaz gráfica y permite al usuario interactuar con las funcionalidades del sistema.

Esta organización permite separar el manejo de los datos de los elementos visuales de la aplicación.

## 9. Material complementario

En la carpeta `diagramas/` se encuentran los recursos gráficos correspondientes al desarrollo:

- Diagrama de clases.
- Diagrama de casos de uso.

Estos elementos permiten comprender la estructura del programa y las interacciones disponibles para el usuario.

---

## 10. Información del proyecto

**Actividad:** Sexta actividad de Programación Orientada a Objetos.  
**Asignatura:** POO 2026-2S.  
**Institución:** Universidad Nacional de Colombia – Sede Medellín.  
**Docente:** Walter Hugo Arboleda Mazo.  
**Estudiante:** Wolfgang Alejandro Pineda Misas.

**Proyecto académico desarrollado como ejercicio práctico de programación orientada a objetos, interfaces gráficas y persistencia de información en Python.**
