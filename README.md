# Proyecto Django: Gestión de Eventos en Arica

Este proyecto es una aplicación web simple desarrollada con Django para gestionar eventos en la ciudad de Arica. A través de este sistema, se podrán crear, ver, editar y eliminar eventos. Cabe señalar que es un proyecto simple basado en la funcionalidad básica de los formularios de Django y no así en componentes estéticos más elaborados.

El objetivo principal de este `README.md` es explicar un par de conceptos clave que se han utilizado en el desarrollo, especialmente en lo que respecta a los formularios de Django y cómo organizamos nuestras plantillas HTML para que nuestro código sea más limpio y fácil de mantener.

## Conceptos Clave

### 1. Formularios de Django (`forms.py`)

Para manejar la creación y edición de eventos, utilizamos el sistema de formularios de Django. Esto nos permite definir los campos que el usuario necesitará para ingresar la información de un evento.

En nuestro archivo `eventos/forms.py`, creamos una clase que hereda de `forms.ModelForm`. Esto es especialmente útil para que Django pueda renderizar  un formulario a partir de un modelo que ya hemos definido en el fichero `models.py`.

```python
# eventos/forms.py
from django import forms
from .models import Evento

class EventoForm(forms.ModelForm):
    class Meta:
        model = Evento
        fields = ['nombre', 'descripcion', 'fecha', 'ubicacion']
```

Este formulario se utiliza en nuestras vistas (`views.py`) para mostrarle los campos al usuario y para validar los datos que nos envía.

### 2. Herencia de Plantillas (`{% extends %}`)

Cuando se navega por diferentes páginas de un mismo sitio web, normalmente hay elementos comunes, como lo son el encabezado, el menú de navegación y el pie de página: Contra la filosoffía __DRY__ (Don't Repeat Yourself) sería muy ineficiente copiar y pegar ese código en cada uno de nuestros archivos HTML en un servidor DJANGO.

En este sentido, es importante mencionar que Django utiliza la **herencia de plantillas**, en la cual:

- **`base.html`**: Es una plantilla que contiene toda la estructura común de nuestro sitio. En esta plantilla, se definen bloques (`{% block %}`) que actuarán como espacios reservados para el contenido específico de cada página.

```html
<!-- templates/base.html -->
<!DOCTYPE html>
<html>
<head>
    <title>{% block title %}Mi Sitio de Eventos{% endblock %}</title>
</head>
<body>
    <header>
        <h1>Eventos Arica</h1>
    </header>

    <main>
        {% block content %}
        <!-- El contenido específico de cada página irá aquí -->
        {% endblock %}
    </main>

    <footer>
        <!-- ... pie de página ... -->
    </footer>
</body>
</html>
```

- **Otras plantillas**: Las demás plantillas, como `lista_eventos.html` o `crear_evento.html`, "heredan" de `base.html` usando la etiqueta `{% extends 'base.html' %}`. Luego, sólo necesitan rellenar los bloques definidos en la plantilla base.

```html
<!-- templates/lista_eventos.html -->
{% extends 'base.html' %}

{% block title %}Lista de Eventos - Mi Sitio{% endblock %}

{% block content %}
    <h2>Próximos Eventos</h2>
    <!-- Aquí va el código para mostrar la lista de eventos -->
{% endblock %}
```

De esta forma, si queremos cambiar algo en el encabezado, sólo se nececitaría hacerlo en `base.html` y el cambio se reflejará en todas las páginas que hereden de ella.

### 3. Inclusión de Plantillas (`{% include %}`)

A veces, tenemos un fragmento de código HTML que queremos reutilizar en varios lugares, pero que no forma parte de la estructura principal de `base.html`. Un buen ejemplo es el pie de página (`footer`).

Para esto, usamos la etiqueta `{% include %}`.

- **`footer.html`**: Creamos un archivo sólo con el código del pie de página.

```html
<!-- templates/footer.html -->
<p>&copy; 2025 - Eventos Arica. Todos los derechos reservados.</p>
```

- **Inclusión en `base.html`**: Luego, en nuestra plantilla base (o en cualquier otra plantilla donde lo necesitemos), simplemente lo incluimos.

```html
<!-- templates/base.html -->
...
    <footer>
        {% include 'footer.html' %}
    </footer>
...
```

Esto hace que nuestro código sea más modular y fácil de leer y de mantener. Si necesitamos actualizar el pie de página, sólo editamos el archivo dedicado `footer.html`.

## Estructura del Proyecto Relevante

- `eventos/forms.py`: Fichero que define los formularios para la entrada de datos.
- `eventos/views.py`: Fichero que contiene la lógica para procesar los formularios y renderizar las plantillas.
- `eventos/templates/`: Carpeta en la cual se alojan nuestros archivos HTML.
  - `base.html`: Fichero plantilla maestra.
  - `footer.html`: Fichero que contiene el pie de página.
  - `index.html`: Fichero que contiene la página principal (landing, la primera página que ve nuestro visitante).
  - `lista_eventos.html`, `crear_evento.html`, etc.: Plantillas que heredan de `base.html`.

Atentamente.-<br>
**Jorge Cárdenas Yañez**