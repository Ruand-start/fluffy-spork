import streamlit as st
import urllib.parse

# Configuración de la página
st.set_page_config(page_title="Catálogo de Accesorios", layout="wide")
st.title("Tienda de Mochilas y Accesorios")
st.write("Elige tus productos y armamos tu pedido por WhatsApp.")

# Crear columnas para el catálogo
col1, col2 = st.columns(2)

with col1:
    # st.image("ruta_a_tu_imagen.jpg") # Aquí puedes poner fotos locales después
    st.subheader("Mochila Urbana")
    st.write("Resistente al agua, ideal para el día a día.")
    cant_mochila = st.number_input("Cantidad Mochilas", min_value=0, value=0)

with col2:
    # st.image("ruta_a_tu_imagen2.jpg")
    st.subheader("Jockey Clásico")
    st.write("Algodón 100%, varios colores disponibles.")
    cant_jockey = st.number_input("Cantidad Jockeys", min_value=0, value=0)

st.divider()
st.subheader("Finalizar Pedido")
detalles = st.text_area("¿Algún color en especial o detalle para el fabricante?")

# Lógica del botón de WhatsApp
if st.button("Enviar pedido por WhatsApp"):
    if cant_mochila == 0 and cant_jockey == 0:
        st.warning("Por favor selecciona al menos un producto.")
    else:
        # Construir el resumen del pedido
        resumen = "¡Hola! Tengo un nuevo pedido:\n"
        if cant_mochila > 0:
            resumen += f"- {cant_mochila}x Mochila(s) Urbana(s)\n"
        if cant_jockey > 0:
            resumen += f"- {cant_jockey}x Jockey(s) Clásico(s)\n"
        
        resumen += f"\nDetalles: {detalles}"
        
        # Número de WhatsApp (Recuerda poner el 569 y los 8 dígitos)
        numero = "56912345678" 
        mensaje_codificado = urllib.parse.quote(resumen)
        link = f"https://wa.me/{numero}?text={mensaje_codificado}"
        
        st.success("Pedido listo. Haz clic en el enlace de abajo:")
        st.markdown(f"**[👉 Ir a WhatsApp con el fabricante]({link})**")