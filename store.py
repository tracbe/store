import streamlit as st 
from PIL import Image
import os 

products = { "A" : {"price": 10.00 , "image":"81mr-3ZSarL._UF350,350_QL80_.jpg"} ,
             "B" : {"price": 25.00 , "image":"images (2).jpeg"},
             "c" : {"price": 50.00 , "image":"images (3).jpeg"},
             "D" : {"price": 50.00 , "image":"images (4).jpeg"} }


st.title("Product selection and checkout")
st.write("welecome to online store")
st.markdown("---")


st.header("Available products")

select_product = []
c1 , c2 , c3 = st.columns(3)

with c1 :
    st.subheader("A")
    st.image(products["A"]["image"])
    st.write(products["A"]["price"])
    quantity = st.number_input("quantity for A " , min_value=0 , max_value=10 , value=0 , key="A")
    if quantity >0 :
        select_product.append({"name" : "A" , "price":products["A"]["price"] , "quantity":quantity})
with c2 :
    st.subheader("B")
    st.image(products["B"]["image"])
    st.write(products["B"]["price"])
    quantity = st.number_input("quantity for B ", min_value=0 , max_value=10 , value=0 , key="B")
    if quantity >0 :
        select_product.append({"name" : "B" , "price":products["B"]["price"],"quantity":quantity})
with c3 :
    st.subheader("c")
    st.image(products["c"]["image"])
    st.write(products["c"]["price"])
    quantity = st.number_input("quantity for c ", min_value=0 , max_value=10 , value=0 , key= "c")
    if quantity >0 :
        select_product.append({"name" : "c" , "price":products["c"]["price"],"quantity":quantity})
with c1 :
    st.subheader("D")
    st.image(products["D"]["image"])
    st.write(products["D"]["price"])
    quantity = st.number_input("quantity for D ", min_value=0 , max_value=10 , value=0 , key="D")
    if quantity >0 :
        select_product.append({"name" : "D" , "price":products["D"]["price"],"quantity":quantity})


st.markdown("---")

st.header("your cart")
if select_product :
    total_cost = 0
    st.write("here are the items you`have selected :")
    for item in select_product :
        item_total = item["price"] * item['quantity']
        total_cost = total_cost + item_total 
        st.write(f"- {item["name"]} x {item['quantity']} = ${item_total:.2f}")

    st.markdown("---")
    st.subheader(f"Total Amount : ${total_cost:.2f}")
else :
    st.info("your cart is empty . please select some product.")