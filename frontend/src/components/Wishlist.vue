<template>
  <div class="wishlist-container">
    <h1>Wishlist Manager</h1>
    <p class="subtitle"> Control de Lista de Deseos</p>
    
    <div class="add-form">
      <input v-model="newItem.product_name" type="text" placeholder="Nombre del producto (Ej. Laptop Asus)" />
      <input v-model.number="newItem.price" type="number" placeholder="Precio ($)" />
      <button @click="addToWishlist">Añadir a la Wishlist</button>
    </div>

    <ul v-if="wishlist.length > 0">
      <li v-for="(item, index) in wishlist" :key="index">
        <span class="prod-name"> {{ item.product_name }}</span>
        <span class="prod-price">$ {{ (Number(item.price) || 0).toFixed(2) }}</span>
      </li>
    </ul>
    
    <p v-else class="empty-msg">Tu wishlist está vacía.</p>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'

// --- ESTADOS REACTIVOS ---
const wishlist = ref([]) // Guarda los productos traídos desde la API de Flask
const newItem = ref({
  product_id: "",
  product_name: "",
  price: null
})

const API_URL = '/api/wishlist'

// --- ACCIÓN 1: OBTENER DATOS (GET) ---
const fetchWishlist = async () => {
  try {
    const response = await fetch(API_URL)
    if (!response.ok) throw new Error("Error en la respuesta del servidor")
    wishlist.value = await response.json()
  } catch (error) {
    console.error("Error al conectar con el backend:", error)
  }
}

// --- ACCIÓN 2: ENVIAR DATOS (POST) ---
const addToWishlist = async () => {
  // Validación del lado del cliente para evitar campos vacíos o nulos
  if (!newItem.value.product_name || !newItem.value.price) {
    alert("Por favor, completa los campos de nombre y precio.")
    return
  }

  try {

    newItem.value.product_id = "PROD-" + Date.now()
    
    const response = await fetch(API_URL, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(newItem.value) 
    })
    
    if (response.ok) {
      fetchWishlist() // Recarga la lista desde MongoDB inmediatamente para pintar el nuevo item
      newItem.value = { product_id: "", product_name: "", price: null } 
    }
  } catch (error) {
    console.error("Error al guardar en la wishlist:", error)
  }
}


onMounted(() => {
  fetchWishlist()
})
</script>
<style scoped>
.wishlist-container { max-width: 500px; margin: 20px auto; font-family: Arial, sans-serif; }
.add-form { display: flex; gap: 10px; margin-bottom: 20px; }
input { padding: 8px; border: 1px solid #ccc; border-radius: 4px; }
button { background-color: #42b983; color: white; border: none; padding: 8px 12px; cursor: pointer; border-radius: 4px; }
ul { list-style-type: none; padding: 0; }
li { padding: 10px; background: #f9f9f9; border-bottom: 1px solid #ddd; display: flex; justify-content: space-between; }
</style>