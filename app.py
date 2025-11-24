"""
Chat con tu PDF - Aplicación RAG End-to-End
===========================================
Una aplicación de Retrieval-Augmented Generation que permite a los usuarios
subir archivos PDF y hacer preguntas sobre su contenido usando OpenAI y LangChain.

Autor: A. Pire
Tecnologías: Python, LangChain, Streamlit, ChromaDB, OpenAI
"""

import os
import tempfile
from typing import List, Optional
import streamlit as st
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader
from langchain_chroma import Chroma
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

# Cargar variables de entorno desde .env si existe
load_dotenv()


# ============================================================================
# CONFIGURACIÓN DE LA PÁGINA
# ============================================================================

st.set_page_config(
    page_title="Chat con tu PDF",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================================
# ESTILOS CSS PERSONALIZADOS
# ============================================================================

def aplicar_estilos():
    """Aplica estilos CSS personalizados para una interfaz moderna y profesional."""
    st.markdown("""
    <style>
    /* Importar fuente moderna */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Variables de color */
    :root {
        --primary-color: #6366f1;
        --secondary-color: #8b5cf6;
        --accent-color: #ec4899;
        --bg-gradient: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        --text-primary: #1f2937;
        --text-secondary: #6b7280;
    }
    
    /* Fuente global */
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    /* Fondo principal con gradiente sutil */
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    }
    
    /* Título principal con gradiente */
    h1 {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-weight: 700;
        font-size: 3rem !important;
        margin-bottom: 0.5rem !important;
        animation: fadeInDown 0.8s ease-out;
    }
    
    /* Subtítulos */
    h2, h3 {
        color: var(--text-primary);
        font-weight: 600;
    }
    
    /* Sidebar con diseño moderno */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #ffffff 0%, #f8fafc 100%);
        border-right: 1px solid #e5e7eb;
        box-shadow: 2px 0 10px rgba(0,0,0,0.05);
    }
    
    [data-testid="stSidebar"] h2 {
        color: #6366f1;
        font-weight: 600;
        padding: 1rem 0;
    }
    
    /* Botones con efecto hover mejorado */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(102, 126, 234, 0.6);
    }
    
    .stButton > button:active {
        transform: translateY(0);
    }
    
    /* Input de chat mejorado */
    .stChatInput {
        border-radius: 12px;
        border: 2px solid #e5e7eb;
        transition: all 0.3s ease;
    }
    
    .stChatInput:focus-within {
        border-color: #6366f1;
        box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.1);
    }
    
    /* Mensajes de chat con diseño moderno */
    [data-testid="stChatMessage"] {
        background: white;
        border-radius: 16px;
        padding: 1.25rem;
        margin: 0.75rem 0;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        animation: fadeInUp 0.4s ease-out;
    }
    
    /* Mensajes del usuario */
    [data-testid="stChatMessage"][data-testid*="user"] {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
    }
    
    /* Mensajes del asistente */
    [data-testid="stChatMessage"][data-testid*="assistant"] {
        background: white;
        border-left: 4px solid #6366f1;
    }
    
    /* File uploader mejorado */
    [data-testid="stFileUploader"] {
        background: white;
        border-radius: 12px;
        padding: 1.5rem;
        border: 2px dashed #d1d5db;
        transition: all 0.3s ease;
    }
    
    [data-testid="stFileUploader"]:hover {
        border-color: #6366f1;
        background: #f9fafb;
    }
    
    /* Alertas y mensajes */
    .stAlert {
        border-radius: 12px;
        border: none;
        box-shadow: 0 2px 8px rgba(0,0,0,0.08);
    }
    
    /* Success messages */
    .stSuccess {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        color: white;
    }
    
    /* Error messages */
    .stError {
        background: linear-gradient(135deg, #ef4444 0%, #dc2626 100%);
        color: white;
    }
    
    /* Info messages */
    .stInfo {
        background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
        color: white;
    }
    
    /* Expander mejorado */
    .streamlit-expanderHeader {
        background: white;
        border-radius: 12px;
        border: 1px solid #e5e7eb;
        font-weight: 500;
        transition: all 0.3s ease;
    }
    
    .streamlit-expanderHeader:hover {
        background: #f9fafb;
        border-color: #6366f1;
    }
    
    /* Spinner personalizado */
    .stSpinner > div {
        border-color: #6366f1 transparent transparent transparent;
    }
    
    /* Markdown mejorado */
    .stMarkdown {
        color: var(--text-primary);
        line-height: 1.6;
    }
    
    /* Animaciones */
    @keyframes fadeInDown {
        from {
            opacity: 0;
            transform: translateY(-20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(20px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    
    /* Scrollbar personalizado */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f1f1f1;
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(135deg, #764ba2 0%, #667eea 100%);
    }
    
    /* Mejoras responsive */
    @media (max-width: 768px) {
        h1 {
            font-size: 2rem !important;
        }
    }
    </style>
    """, unsafe_allow_html=True)


# ============================================================================
# FUNCIONES AUXILIARES
# ============================================================================

def verificar_api_key() -> bool:
    """
    Verifica que la API key de OpenAI esté configurada en las variables de entorno.
    
    Returns:
        bool: True si la API key existe, False en caso contrario.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        st.error("⚠️ No se encontró OPENAI_API_KEY en las variables de entorno.")
        st.info("Por favor, configura tu API key de OpenAI antes de continuar.")
        return False
    return True


def cargar_pdf(archivo_subido) -> Optional[List]:
    """
    Carga y procesa un archivo PDF usando PyPDFLoader.
    
    Args:
        archivo_subido: Objeto UploadedFile de Streamlit con el PDF.
        
    Returns:
        List: Lista de documentos extraídos del PDF, o None si hay error.
    """
    try:
        # Guardar el archivo subido temporalmente (PyPDFLoader necesita una ruta)
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
            tmp_file.write(archivo_subido.getvalue())
            tmp_path = tmp_file.name
        
        # Cargar el PDF usando LangChain
        loader = PyPDFLoader(tmp_path)
        documentos = loader.load()
        
        # Limpiar el archivo temporal
        os.unlink(tmp_path)
        
        return documentos
    
    except Exception as e:
        st.error(f"❌ Error al cargar el PDF: {str(e)}")
        return None


def dividir_en_chunks(documentos: List, chunk_size: int = 1000, chunk_overlap: int = 200) -> List:
    """
    Divide los documentos en chunks más pequeños para mejorar la recuperación.
    
    Args:
        documentos: Lista de documentos de LangChain.
        chunk_size: Tamaño máximo de cada chunk en caracteres.
        chunk_overlap: Superposición entre chunks consecutivos.
        
    Returns:
        List: Lista de chunks de texto.
    """
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
        separators=["\n\n", "\n", " ", ""]
    )
    
    chunks = text_splitter.split_documents(documentos)
    return chunks


def crear_vectorstore(chunks: List) -> Optional[Chroma]:
    """
    Crea una base de datos vectorial usando ChromaDB y OpenAI Embeddings.
    
    Args:
        chunks: Lista de chunks de documentos.
        
    Returns:
        Chroma: Objeto vectorstore, o None si hay error.
    """
    try:
        # Inicializar embeddings de OpenAI
        embeddings = OpenAIEmbeddings(
            model="text-embedding-3-small"
        )
        
        # Crear vectorstore en memoria
        vectorstore = Chroma.from_documents(
            documents=chunks,
            embedding=embeddings,
            collection_name="pdf_collection"
        )
        
        return vectorstore
    
    except Exception as e:
        st.error(f"❌ Error al crear la base vectorial: {str(e)}")
        return None


def crear_cadena_rag(vectorstore: Chroma):
    """
    Crea una cadena RAG usando LCEL (LangChain Expression Language).
    
    Args:
        vectorstore: Base de datos vectorial de ChromaDB.
        
    Returns:
        Cadena RAG configurada.
    """
    try:
        # Inicializar el LLM de OpenAI
        llm = ChatOpenAI(
            model_name="gpt-3.5-turbo",
            temperature=0.7,
            max_tokens=500
        )
        
        # Crear el retriever
        retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
        
        # Template del prompt
        template = """Eres un asistente útil que responde preguntas basándose únicamente en el contexto proporcionado.
Si no puedes encontrar la respuesta en el contexto, di "No tengo suficiente información en el documento para responder esa pregunta."

Contexto del documento:
{context}

Historial de conversación:
{chat_history}

Pregunta del usuario: {question}

Respuesta:"""
        
        prompt = ChatPromptTemplate.from_template(template)
        
        # Función para formatear documentos
        def format_docs(docs):
            return "\n\n".join(doc.page_content for doc in docs)
        
        # Crear la cadena RAG usando LCEL
        rag_chain = (
            {
                "context": retriever | format_docs,
                "question": RunnablePassthrough(),
                "chat_history": lambda x: st.session_state.get("chat_history_text", "")
            }
            | prompt
            | llm
            | StrOutputParser()
        )
        
        return rag_chain, retriever
    
    except Exception as e:
        st.error(f"❌ Error al crear la cadena RAG: {str(e)}")
        return None, None


def procesar_pregunta(cadena, retriever, pregunta: str) -> dict:
    """
    Procesa una pregunta del usuario usando la cadena RAG.
    
    Args:
        cadena: Cadena RAG de LangChain.
        retriever: Retriever para obtener documentos relevantes.
        pregunta: Pregunta del usuario.
        
    Returns:
        dict: Respuesta con 'answer' y 'source_documents'.
    """
    try:
        # Obtener documentos relevantes usando invoke (método actual de LangChain)
        docs = retriever.invoke(pregunta)
        
        # Generar respuesta
        respuesta = cadena.invoke(pregunta)
        
        return {
            "answer": respuesta,
            "source_documents": docs
        }
    
    except Exception as e:
        st.error(f"❌ Error al procesar la pregunta: {str(e)}")
        return {
            "answer": "Lo siento, ocurrió un error al procesar tu pregunta.",
            "source_documents": []
        }


# ============================================================================
# INICIALIZACIÓN DEL ESTADO DE LA SESIÓN
# ============================================================================

def inicializar_estado():
    """
    Inicializa las variables de estado de Streamlit para mantener
    el historial del chat y la base vectorial entre interacciones.
    """
    if "mensajes" not in st.session_state:
        st.session_state.mensajes = []
    
    if "chat_history_text" not in st.session_state:
        st.session_state.chat_history_text = ""
    
    if "vectorstore" not in st.session_state:
        st.session_state.vectorstore = None
    
    if "cadena" not in st.session_state:
        st.session_state.cadena = None
    
    if "retriever" not in st.session_state:
        st.session_state.retriever = None
    
    if "pdf_procesado" not in st.session_state:
        st.session_state.pdf_procesado = False


# ============================================================================
# INTERFAZ PRINCIPAL
# ============================================================================

def main():
    """
    Función principal que ejecuta la aplicación Streamlit.
    """
    # Aplicar estilos personalizados
    aplicar_estilos()
    
    # Inicializar estado
    inicializar_estado()
    
    # Verificar API key
    if not verificar_api_key():
        st.stop()
    
    # Título y descripción
    st.title("📄 Chat con tu PDF")
    st.markdown("""
    <div style='background: white; padding: 1.5rem; border-radius: 12px; box-shadow: 0 2px 8px rgba(0,0,0,0.08); margin-bottom: 2rem;'>
        <p style='font-size: 1.1rem; color: #4b5563; margin: 0;'>
            🚀 <strong>Sube un archivo PDF</strong> y haz preguntas sobre su contenido.<br>
            🤖 La IA responderá basándose <strong>únicamente</strong> en la información del documento.<br>
            ✨ Powered by <strong>GPT-3.5</strong> + <strong>ChromaDB</strong> + <strong>LangChain</strong>
        </p>
    </div>
    """, unsafe_allow_html=True)
    
    # ========================================================================
    # SIDEBAR: Carga de PDF
    # ========================================================================
    
    with st.sidebar:
        st.header("📁 Cargar Documento")
        
        archivo_pdf = st.file_uploader(
            "Sube tu archivo PDF",
            type=["pdf"],
            help="Selecciona un archivo PDF para analizar"
        )
        
        if archivo_pdf is not None:
            st.success(f"✅ Archivo cargado: {archivo_pdf.name}")
            
            # Botón para procesar el PDF
            if st.button("🚀 Procesar PDF", type="primary"):
                with st.spinner("Procesando el documento..."):
                    
                    # 1. Cargar el PDF
                    documentos = cargar_pdf(archivo_pdf)
                    if documentos is None:
                        st.stop()
                    
                    st.info(f"📖 Se extrajeron {len(documentos)} página(s)")
                    
                    # 2. Dividir en chunks
                    chunks = dividir_en_chunks(documentos)
                    st.info(f"✂️ Se crearon {len(chunks)} fragmentos de texto")
                    
                    # 3. Crear vectorstore
                    vectorstore = crear_vectorstore(chunks)
                    if vectorstore is None:
                        st.stop()
                    
                    st.info("🗄️ Base de datos vectorial creada")
                    
                    # 4. Crear cadena RAG
                    cadena, retriever = crear_cadena_rag(vectorstore)
                    if cadena is None:
                        st.stop()
                    
                    # 5. Guardar en session_state
                    st.session_state.vectorstore = vectorstore
                    st.session_state.cadena = cadena
                    st.session_state.retriever = retriever
                    st.session_state.pdf_procesado = True
                    st.session_state.mensajes = []  # Limpiar historial anterior
                    st.session_state.chat_history_text = ""
                    
                    st.success("✅ ¡PDF procesado! Ahora puedes hacer preguntas.")
        
        # Información adicional
        st.markdown("---")
        st.markdown("""
        <div style='background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); padding: 1.5rem; border-radius: 12px; color: white; margin-top: 1rem;'>
            <h3 style='color: white; margin-top: 0;'>ℹ️ Información</h3>
            <p style='margin-bottom: 0.5rem;'><strong>🛠️ Tecnologías:</strong></p>
            <ul style='margin-left: 1rem; margin-bottom: 1rem;'>
                <li>LangChain (LCEL)</li>
                <li>OpenAI GPT-3.5</li>
                <li>ChromaDB</li>
                <li>Streamlit</li>
            </ul>
            <p style='margin-bottom: 0.3rem;'><strong>🤖 Modelo:</strong> <code style='background: rgba(255,255,255,0.2); padding: 0.2rem 0.5rem; border-radius: 4px;'>gpt-3.5-turbo</code></p>
            <p style='margin-bottom: 0;'><strong>🔢 Embeddings:</strong> <code style='background: rgba(255,255,255,0.2); padding: 0.2rem 0.5rem; border-radius: 4px;'>text-embedding-3-small</code></p>
        </div>
        """, unsafe_allow_html=True)
    
    # ========================================================================
    # ÁREA PRINCIPAL: Chat
    # ========================================================================
    
    if not st.session_state.pdf_procesado:
        st.info("👈 Por favor, carga y procesa un PDF desde la barra lateral para comenzar.")
    else:
        # Mostrar historial de mensajes
        for mensaje in st.session_state.mensajes:
            with st.chat_message(mensaje["role"]):
                st.markdown(mensaje["content"])
        
        # Input del usuario
        if pregunta := st.chat_input("Escribe tu pregunta sobre el PDF..."):
            
            # Agregar pregunta del usuario al historial
            st.session_state.mensajes.append({"role": "user", "content": pregunta})
            with st.chat_message("user"):
                st.markdown(pregunta)
            
            # Generar respuesta
            with st.chat_message("assistant"):
                with st.spinner("Pensando..."):
                    respuesta = procesar_pregunta(
                        st.session_state.cadena,
                        st.session_state.retriever,
                        pregunta
                    )
                    respuesta_texto = respuesta["answer"]
                    
                    st.markdown(respuesta_texto)
                    
                    # Mostrar fuentes (opcional, para debugging)
                    if respuesta.get("source_documents"):
                        with st.expander("📚 Ver fragmentos relevantes del documento"):
                            for i, doc in enumerate(respuesta["source_documents"], 1):
                                st.markdown(f"**Fragmento {i}:**")
                                st.text(doc.page_content[:300] + "...")
                                st.markdown("---")
            
            # Agregar respuesta al historial
            st.session_state.mensajes.append({"role": "assistant", "content": respuesta_texto})
            
            # Actualizar historial de texto para contexto
            st.session_state.chat_history_text += f"\nUsuario: {pregunta}\nAsistente: {respuesta_texto}\n"


# ============================================================================
# PUNTO DE ENTRADA
# ============================================================================

if __name__ == "__main__":
    main()
