<template>
  <div>
    <h1>Debug Laptops</h1>
    <ul>
      <li v-for="laptop in laptops" :key="laptop.slug">
        {{ laptop.brand }} - {{ laptop.processor }}
      </li>
    </ul>
  </div>
</template>

<script>
export default {
  async asyncData({ $content }) {
    const laptops = await $content('laptops').fetch()
    return { laptops }
  }
}
</script>
