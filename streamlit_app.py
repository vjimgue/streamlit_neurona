import streamlit as st

def calcular_y(X, W, b=0):
    y = float()

    for x, w in zip(X, W):
        y += x * w 
    y += b
    return y

# Cargad el modelo preentrenado
st.image("./img/neurona.png")
st.title("Neuranas basicas")

tabs = st.tabs(["Una entrada", "Dos entradas", "Tres entradas y sesgo"])


with tabs[0]:
    st.header("Una neurona con una entrada y un peso")
    W = [st.slider("Peso", 0., 5., key="w1_t1")]
    X = [st.number_input("Introduzca el valor de la entrada", 0., key="x1_t1")]
    if st.button("Calcular", key="btn_t1"):
        st.write(f"La salida de la neurona es {calcular_y(X, W)}")
    
with tabs[1]:
    st.header("Una neurona con dos entradas")
    columns = st.columns(2)
    W2 = []
    X2 = []
    for i, col in enumerate(columns):
        with col:
            # Usamos el índice i para que la key sea única: w_0_t2, w_1_t2...
            W2.append(st.slider(f"Peso W{i}", 0., 5., key=f"w_{i}_t2"))
            X2.append(st.number_input(f"Entrada X{i}", 0., key=f"x_{i}_t2"))
    if st.button("Calcular", key="btn_t2"):
        st.write(f"La salida de la neurona es {calcular_y(X2, W2)}")    
  
with tabs[2]:
    st.header("Una neurona con tres entradas y sesgo")
    columns = st.columns(3)
    W3 = []
    X3 = []
    for i, col in enumerate(columns):
        with col:
            W3.append(st.slider(f"Peso W{i}", 0., 5., key=f"w_{i}_t3"))
            X3.append(st.number_input(f"Entrada X{i}", 0., key=f"x_{i}_t3"))
    
    b = st.number_input("Introduzca el valor del sesgo", key="bias_t3")        
    if st.button("Calcular", key="btn_t3"):
        # Asegúrate de que calcular_y acepte el sesgo (b)
        st.write(f"La salida de la neurona es {calcular_y(X3, W3, b)}")
    



