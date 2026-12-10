# POO_Actividad6 – Administrador de contactos

**Actividad:** Sexta actividad de Programación Orientada a Objetos.  
**Asignatura:** POO 2026-2S.  
**Institución:** Universidad Nacional de Colombia – Sede Medellín.  
**Docente:** Walter Hugo Arboleda Mazo.  
**Estudiante:** Wolfgang Alejandro Pineda Misas.

---

## 1. Descripción del proyecto

El proyecto consiste en desarrollar un administrador de contactos utilizando Python y Tkinter. Su propósito es facilitar el registro, la consulta y la organización de información personal mediante una interfaz gráfica sencilla.

La aplicación permite gestionar los contactos registrados, realizar búsquedas, modificar datos existentes y eliminar registros. La información se conserva en un archivo de texto, lo que permite mantener los datos incluso después de cerrar el programa.

## 2. Funcionalidades del sistema

La aplicación cuenta con cinco opciones principales:

| Operación | Funcionamiento |
|---|---|
| **Crear (Create)** | Permite registrar un nuevo contacto con nombre, correo electrónico y número telefónico. |
| **Leer (Read)** | Muestra los contactos guardados. También permite buscar coincidencias utilizando nombre, teléfono o correo. |
| **Actualizar (Update)** | Modifica la información de un contacto seleccionado previamente en la tabla. |
| **Eliminar (Delete)** | Elimina un contacto seleccionado después de solicitar confirmación al usuario. |
| **Vaciar** | Limpia los campos de nombre, correo y teléfono, y quita la selección actual de la tabla para facilitar una nueva operación. |

## 3. Almacenamiento de datos

Para guardar la información se utiliza un archivo de texto denominado `contactos.txt`, ubicado automáticamente en la misma carpeta del programa.

Los registros se almacenan utilizando el punto y coma como separador:

`nombre;teléfono;correo`

Cuando se inicia la aplicación, el sistema comprueba si el archivo existe. Si todavía no ha sido creado, lo genera automáticamente.

## 4. Tecnologías y requisitos

Las herramientas utilizadas para desarrollar el proyecto son:

- **Python:** lenguaje de programación principal.
- **Tkinter:** construcción de ventanas, formularios, botones y tablas.
- **ttk:** componentes gráficos adicionales para organizar la interfaz.
- **OS:** administración de la ubicación y creación del archivo de almacenamiento.
- **RE (expresiones regulares):** validación de los datos ingresados.

**Requisitos para ejecutar el programa:**
- Python 3.8 o superior.
- Tkinter, incluido habitualmente en las instalaciones de Python.
- No requiere instalar paquetes externos adicionales.

## 5. Instalación y ejecución

Para obtener el proyecto desde GitHub, se puede utilizar el siguiente comando:

```bash
git clone https://github.com/wopinedam-lab/POO_Actividad6.git
```

Después de descargarlo, ingresar a la carpeta:

```bash
cd POO_Actividad6
```

Para iniciar la aplicación, ejecutar:

```bash
python agenda.py
```

También es posible abrir la carpeta del proyecto y ejecutar directamente el archivo `agenda.py` desde el entorno de Python.

## 6. Funcionamiento de la interfaz

La ventana principal está organizada en dos secciones:

**Panel de información personal:**
- Contiene los campos para ingresar el nombre completo, correo electrónico y número telefónico.
- Incluye los botones para ejecutar las diferentes operaciones.
- Permite limpiar los campos mediante la opción Vaciar.

**Panel de contactos registrados:**
- Presenta los contactos en una tabla.
- Organiza la información en tres columnas: nombre, correo y teléfono.
- Permite seleccionar un registro para cargar sus datos en el formulario.
- Incluye una barra de desplazamiento vertical para recorrer los registros.
- Muestra mensajes sobre la cantidad de contactos y los resultados de las operaciones.

## 7. Validaciones implementadas

Para evitar registros incorrectos, el programa incorpora diferentes controles:

- El nombre no puede estar vacío.
- No se permiten nombres de contactos repetidos.
- El teléfono debe contener entre 7 y 15 caracteres numéricos, permitiendo espacios y el signo `+` al inicio.
- El correo electrónico debe cumplir con una estructura válida.
- El carácter `;` no puede utilizarse en el nombre, teléfono o correo cuando funciona como separador de información.
- Antes de eliminar un contacto, se solicita autorización mediante un cuadro de confirmación.
- Para actualizar o eliminar información, es necesario seleccionar previamente un contacto de la tabla.

## 8. Estructura y organización del código

El programa está desarrollado mediante tres clases principales, cada una con responsabilidades específicas:

**1. RegistroContacto**

Representa la información de cada contacto. Se encarga de almacenar el nombre, el celular y el correo electrónico. También contiene métodos para convertir los registros a texto, recuperar información desde el archivo y comprobar que los datos sean válidos.

**2. ArchivoAgenda**

Administra el almacenamiento de la información. Se encarga de crear el archivo, cargar los registros, buscar coincidencias, comprobar nombres repetidos y realizar las operaciones de agregar, modificar y eliminar contactos.

3. AdministradorAgenda

Es la clase principal de la aplicación y controla la ventana gráfica. Organiza los campos de entrada, los botones, la tabla de contactos y las acciones que permiten interactuar con el sistema.

Esta separación facilita la comprensión del código y permite distinguir entre el manejo de los datos y el funcionamiento de la interfaz.

9. Diagramas del proyecto

En la carpeta diagramas/ se encuentran los recursos gráficos que complementan el desarrollo:

Diagrama de clases: representa las clases principales, sus atributos, métodos y relaciones.

Diagrama de casos de uso: muestra las acciones que puede realizar el usuario al interactuar con el administrador de contactos.

Estos diagramas permiten comprender de manera visual la organización y el funcionamiento de la aplicación.
