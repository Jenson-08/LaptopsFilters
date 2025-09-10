<template>
  <div>
    <h1>{{ laptop.model_name }}</h1>
    <p>Marca: {{ laptop.brand }}</p>
    <p>Procesador: {{ laptop.processor }}</p>
    <p>Sistema Operativo: {{ laptop.operating_system }}</p>
  </div>
</template>

<script>
export default {
  async asyncData({ $content, params, error }) {
    const laptops = await $content('laptops').where({ slug: params.slug }).fetch()
    if (!laptops.length) return error({ statusCode: 404, message: 'Laptop no encontrada' })
    return { laptop: laptops[0] }
  }
}
</script>
