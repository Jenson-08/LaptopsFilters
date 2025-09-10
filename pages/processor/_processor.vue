<template>
  <div class="container">
    <h1>Laptops con procesador: {{ processor }}</h1>

    <!-- Botón de volver -->
    <div class="back-button-container">
      <NuxtLink to="/processor" class="nav-link">← Volver a la lista de procesadores</NuxtLink>
    </div>

    <table v-if="laptops.length">
      <thead>
        <tr>
          <th>Marca</th>
          <th>Modelo</th>
          <th>Procesador</th>
          <th>Sistema Operativo</th>
          <th>RAM (GB)</th>
          <th>Almacenamiento (MB)</th>
          <th>Pantalla (cm)</th>
          <th>Pantalla Táctil</th>
          <th>Precio ($)</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="laptop in laptops" :key="laptop.slug">
          <td>{{ laptop.brand }}</td>
          <td>{{ laptop.model_name }}</td>
          <td>{{ laptop.processor }}</td>
          <td>{{ laptop.operating_system }}</td>
          <td>{{ laptop.ram_gb }}</td>
          <td>{{ laptop.storage_mb }}</td>
          <td>{{ laptop.screen_size }}</td>
          <td>{{ laptop.touch_screen }}</td>
          <td>{{ laptop.price }}</td>
        </tr>
      </tbody>
    </table>

    <p v-else>No se encontraron laptops con este procesador.</p>
  </div>
</template>

<script>
export default {
  async asyncData({ $content, params }) {
    // Decodifica el parámetro (Core%20i5 → Core i5)
    const processor = decodeURIComponent(params.processor)
    console.log("🔎 Param recibido en URL:", params.processor)
    console.log("✅ Param decodificado:", processor)

    // Obtén TODOS los laptops primero
    const allLaptops = await $content('laptops').fetch()
    console.log("📂 Total laptops cargados:", allLaptops.length)

    if (allLaptops.length > 0) {
      console.log("📂 Ejemplo laptop[0]:", allLaptops[0])
    }

    // Filtrar laptops cuyo processor coincide (insensible a mayúsculas/minúsculas)
    const laptops = allLaptops.filter(l =>
      l.processor &&
      l.processor.toLowerCase() === processor.toLowerCase()
    )

    console.log("✅ Laptops filtrados:", laptops.length)

    return { processor, laptops }
  }
}
</script>





<style scoped>
/* Contenedor */
.container {
  max-width: 1100px;
  margin: 2rem auto;
  padding: 1rem;
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

/* Título */
h1 {
  text-align: center;
  margin-bottom: 2rem;
  color: #333;
  font-weight: 600;
}

/* Tabla */
table {
  width: 100%;
  border-collapse: separate;
  border-spacing: 0;
  box-shadow: 0 4px 12px rgba(0,0,0,0.08);
  border-radius: 8px;
  overflow: hidden;
}

/* Cabecera */
th {
  background: linear-gradient(90deg, #4b6cb7, #182848);
  color: white;
  font-weight: 600;
  padding: 0.8rem;
  text-align: center;
}

/* Filas */
td {
  padding: 0.7rem;
  text-align: center;
  background-color: #ffffff;
  border-bottom: 1px solid #eee;
}

/* Filas alternadas */
tbody tr:nth-child(even) td {
  background-color: #f7f9fc;
}

/* Hover fila */
tbody tr:hover td {
  background-color: #e0ebff;
  transition: background-color 0.3s;
}

/* Responsive */
@media (max-width: 900px) {
  table, thead, tbody, th, td, tr {
    display: block;
  }
  thead tr {
    display: none;
  }
  tr {
    margin-bottom: 1rem;
    border: 1px solid #ddd;
    border-radius: 8px;
    padding: 0.5rem;
  }
  td {
    text-align: left;
    padding: 0.5rem 1rem;
    position: relative;
  }
  td::before {
    content: attr(data-label);
    font-weight: bold;
    width: 150px;
    display: inline-block;
  }
}
</style>