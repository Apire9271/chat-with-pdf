# 📄 Chat con tu PDF

<div align="center">

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![LangChain](https://img.shields.io/badge/LangChain-Latest-green.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.29+-red.svg)
![OpenAI](https://img.shields.io/badge/OpenAI-GPT--3.5-orange.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)

**Una aplicación web RAG (Retrieval-Augmented Generation) moderna y profesional**

Sube archivos PDF y haz preguntas sobre su contenido usando inteligencia artificial

[Demo](#-capturas-de-pantalla) • [Instalación](#-instalación) • [Uso](#-uso) • [Tecnologías](#-stack-tecnológico)

</div>

---

## 🎯 Características

- ✅ **Interfaz moderna y profesional** con diseño personalizado
- ✅ **Carga de archivos PDF** a través de interfaz web intuitiva
- ✅ **Procesamiento inteligente** con chunking optimizado
- ✅ **Base de datos vectorial** con ChromaDB
- ✅ **Chat conversacional** con memoria de contexto
- ✅ **Respuestas precisas** basadas únicamente en el contenido del PDF
- ✅ **Visualización de fuentes** para verificar la información
- ✅ **Diseño responsive** con animaciones suaves

## 🛠️ Stack Tecnológico

### Backend & IA
- **Python 3.9+** - Lenguaje de programación
- **LangChain** - Framework de orquestación LLM
  - LCEL (LangChain Expression Language)
  - Integración con OpenAI
  - Loaders y utilidades
- **OpenAI API**
  - `gpt-3.5-turbo` - Modelo de lenguaje
  - `text-embedding-3-small` - Embeddings
- **ChromaDB** - Base de datos vectorial

### Frontend
- **Streamlit** - Framework web interactivo
- **CSS personalizado** - Diseño moderno con gradientes

### Procesamiento
- **PyPDF** - Extracción de texto de PDFs
- **RecursiveCharacterTextSplitter** - Segmentación inteligente

## 📋 Requisitos Previos

- Python 3.9 o superior
- API Key de OpenAI ([Obtener aquí](https://platform.openai.com))
- pip (gestor de paquetes de Python)

## 🚀 Instalación

### 1. Clonar el repositorio

```bash
git clone https://github.com/tu-usuario/chat-with-pdf.git
cd chat-with-pdf
```

### 2. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 3. Configurar API Key

Renombra el archivo `.env.example` a `.env` y agrega tu API key de OpenAI:

```bash
# En Windows
Move-Item -Path ".env.example" -Destination ".env"

# En Linux/Mac
mv .env.example .env
```

Edita el archivo `.env` y agrega tu API key:

```env
OPENAI_API_KEY=tu-api-key-aqui
```

### 4. Ejecutar la aplicación

```bash
streamlit run app.py
```

La aplicación se abrirá automáticamente en `http://localhost:8501`

## 📖 Uso

1. **Cargar PDF**: Usa el botón "Browse files" en la barra lateral
2. **Procesar**: Haz clic en "🚀 Procesar PDF" y espera a que se complete
3. **Preguntar**: Escribe tus preguntas en el chat
4. **Explorar**: Revisa los fragmentos relevantes del documento en cada respuesta

## 🏗️ Arquitectura

### Flujo RAG (Retrieval-Augmented Generation)

```
1. Carga del PDF → PyPDFLoader extrae texto
2. Segmentación → RecursiveCharacterTextSplitter (chunks de 1000 caracteres)
3. Embeddings → OpenAI text-embedding-3-small
4. Almacenamiento → ChromaDB (base vectorial)
5. Consulta → Búsqueda de similitud (top-3 chunks)
6. Generación → GPT-3.5-turbo genera respuesta con contexto
```

### Estructura del Código

```
app.py
├── Configuración de página
├── Estilos CSS personalizados
├── Funciones auxiliares
│   ├── verificar_api_key()
│   ├── cargar_pdf()
│   ├── dividir_en_chunks()
│   ├── crear_vectorstore()
│   ├── crear_cadena_rag()
│   └── procesar_pregunta()
├── Inicialización del estado
└── Interfaz principal (main)
```

## 🎨 Capturas de Pantalla

### Interfaz Principal
![Interfaz moderna con gradientes](screenshots/interface-top.png)

### Sidebar con Información
![Sidebar con diseño profesional](screenshots/interface-sidebar.png)

## ⚙️ Configuración Avanzada

### Parámetros Ajustables

En `app.py` puedes modificar:

```python
# Tamaño de chunks
chunk_size = 1000
chunk_overlap = 200

# Temperatura del modelo (creatividad)
temperature = 0.7

# Número de fragmentos a recuperar
k = 3

# Tokens máximos de respuesta
max_tokens = 500
```

## 🔑 Características Técnicas

### 1. **Código Modular y Limpio**
- Funciones separadas por responsabilidad
- Docstrings completos
- Type hints para mejor legibilidad

### 2. **Manejo de Estado Robusto**
```python
st.session_state.mensajes          # Historial del chat
st.session_state.vectorstore       # Base de datos vectorial
st.session_state.cadena            # Chain RAG
st.session_state.chat_history_text # Contexto conversacional
```

### 3. **Diseño Moderno**
- Gradientes personalizados
- Animaciones suaves (fadeIn)
- Tipografía Inter de Google Fonts
- Efectos hover en botones
- Scrollbar personalizado

### 4. **Manejo de Errores**
- Try/except en funciones críticas
- Validación de API key
- Mensajes de error descriptivos

## 📊 Optimizaciones RAG

- **Chunking inteligente**: 1000 caracteres con 200 de overlap para mejor contexto
- **Top-K retrieval**: Recupera los 3 fragmentos más relevantes
- **Memoria conversacional**: Mantiene contexto entre preguntas
- **Embeddings eficientes**: Usa `text-embedding-3-small` (económico y rápido)

## 🐛 Solución de Problemas

### Error: "No se encontró OPENAI_API_KEY"
- Verifica que el archivo `.env` existe
- Asegúrate de que la API key está correctamente configurada
- Reinicia la aplicación

### Error al instalar dependencias
```bash
# Actualiza pip primero
python -m pip install --upgrade pip setuptools wheel

# Luego instala las dependencias
pip install -r requirements.txt
```

### La aplicación no carga el PDF
- Verifica que el PDF no esté corrupto
- Asegúrate de que el PDF contiene texto (no solo imágenes)

## 🚧 Roadmap

- [ ] Soporte para múltiples PDFs simultáneos
- [ ] Persistencia de ChromaDB en disco
- [ ] Exportar conversaciones en Markdown
- [ ] Métricas de costos de API
- [ ] Autenticación de usuarios
- [ ] Soporte para otros formatos (DOCX, TXT)

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📝 Licencia

Este proyecto está bajo la Licencia MIT. Ver el archivo `LICENSE` para más detalles.

## 👨‍💻 Autor

**A. Pire**

- GitHub: [@apire](https://github.com/apire)
- LinkedIn: [A. Pire](https://linkedin.com/in/apire)

## 🙏 Agradecimientos

- [LangChain](https://www.langchain.com/) - Framework de orquestación
- [OpenAI](https://openai.com/) - Modelos de IA
- [Streamlit](https://streamlit.io/) - Framework web
- [ChromaDB](https://www.trychroma.com/) - Base de datos vectorial

---

<div align="center">

**⭐ Si este proyecto te fue útil, considera darle una estrella ⭐**

Desarrollado con ❤️ por A. Pire

</div>

Una aplicación web de **Retrieval-Augmented Generation (RAG)** que permite a los usuarios subir archivos PDF y hacer preguntas sobre su contenido usando inteligencia artificial.

## 🎯 Características

- ✅ Carga de archivos PDF a través de interfaz web
- ✅ Procesamiento inteligente de documentos con chunking optimizado
- ✅ Base de datos vectorial con ChromaDB
- ✅ Chat conversacional con memoria de contexto
- ✅ Respuestas basadas únicamente en el contenido del PDF
- ✅ Interfaz moderna y responsive con Streamlit

## 🛠️ Stack Tecnológico

- **Lenguaje:** Python 3.9+
- **Framework Web:** Streamlit
- **Orquestación:** LangChain
- **LLM:** OpenAI GPT-3.5-turbo
- **Embeddings:** OpenAI text-embedding-3-small
- **Vector Database:** ChromaDB
- **Procesamiento PDF:** PyPDFLoader

## 📋 Requisitos Previos

1. **Python 3.9 o superior** instalado en tu sistema
2. **API Key de OpenAI** - Obtén una en [platform.openai.com](https://platform.openai.com)

## 🚀 Instalación y Ejecución

### Paso 1: Configurar la API Key de OpenAI

**En Windows (PowerShell):**
```powershell
$env:OPENAI_API_KEY="tu-api-key-aqui"
```

**En Windows (CMD):**
```cmd
set OPENAI_API_KEY=tu-api-key-aqui
```

**En Linux/Mac:**
```bash
export OPENAI_API_KEY="tu-api-key-aqui"
```

### Paso 2: Instalar Dependencias

```bash
cd C:\Users\aanpi\.gemini\antigravity\scratch\chat-with-pdf
pip install -r requirements.txt
```

### Paso 3: Ejecutar la Aplicación

```bash
streamlit run app.py
```

La aplicación se abrirá automáticamente en tu navegador en `http://localhost:8501`

## 📖 Cómo Usar

1. **Cargar PDF:** Usa la barra lateral para subir tu archivo PDF
2. **Procesar:** Haz clic en "🚀 Procesar PDF" y espera a que se complete
3. **Preguntar:** Escribe tus preguntas en el chat
4. **Explorar:** Revisa los fragmentos relevantes del documento en cada respuesta

## 🏗️ Arquitectura del Código

```
app.py
├── Configuración de la página
├── Funciones auxiliares
│   ├── verificar_api_key()      # Validación de credenciales
│   ├── cargar_pdf()              # Carga de archivos PDF
│   ├── dividir_en_chunks()       # Segmentación de texto
│   ├── crear_vectorstore()       # Creación de base vectorial
│   ├── crear_cadena_conversacional()  # Setup del chain RAG
│   └── procesar_pregunta()       # Manejo de queries
├── Inicialización del estado     # Gestión de st.session_state
└── Interfaz principal            # UI de Streamlit
```

## 🔑 Características Técnicas Destacadas

### 1. **Manejo de Estado Robusto**
- Uso de `st.session_state` para persistir:
  - Historial de conversación
  - Base de datos vectorial
  - Cadena conversacional de LangChain

### 2. **Código Modular y Limpio**
- Funciones separadas por responsabilidad
- Documentación completa con docstrings
- Manejo de errores con try/except

### 3. **Optimización RAG**
- Chunking con superposición (overlap) para mejor contexto
- Recuperación de top-3 fragmentos más relevantes
- Memoria conversacional para seguimiento de contexto

### 4. **Experiencia de Usuario**
- Interfaz intuitiva con Streamlit
- Feedback visual durante el procesamiento
- Visualización de fuentes de información

## 🧪 Ejemplo de Uso

```
Usuario: "¿Cuál es el tema principal del documento?"
Asistente: [Respuesta basada en el contenido del PDF]

Usuario: "¿Puedes darme más detalles sobre ese punto?"
Asistente: [Respuesta con contexto de la conversación anterior]
```

## 📊 Parámetros Configurables

En el código puedes ajustar:

- **chunk_size:** Tamaño de los fragmentos de texto (default: 1000)
- **chunk_overlap:** Superposición entre chunks (default: 200)
- **temperature:** Creatividad del modelo (default: 0.7)
- **k:** Número de fragmentos a recuperar (default: 3)

## ⚠️ Notas Importantes

- La aplicación usa ChromaDB en memoria, los datos se pierden al cerrar
- Cada consulta consume tokens de tu cuenta de OpenAI
- El modelo `gpt-3.5-turbo` es económico y eficiente para este caso de uso

## 🎓 Propósito del Proyecto

Este proyecto está diseñado como un **portafolio end-to-end** que demuestra:

- ✅ Conocimientos de Python y ML/AI
- ✅ Implementación de arquitecturas RAG
- ✅ Uso de LangChain y OpenAI API
- ✅ Desarrollo de aplicaciones web con Streamlit
- ✅ Buenas prácticas de código limpio y documentación

## 📝 Licencia

Este proyecto es de código abierto y está disponible para fines educativos y de portafolio.

---

**Desarrollado con ❤️ usando Python, LangChain y OpenAI**
