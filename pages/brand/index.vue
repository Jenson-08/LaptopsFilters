<template>
  <div class="container">
    <h1>Brand</h1>
    <ul class="article-list">
      <li v-for="b in brands" :key="b" class="article-card">
        <NuxtLink :to="`/brand/${b}`">{{ b }}</NuxtLink>
      </li>
    </ul>
    <NuxtLink to="/" class="nav-link">← Back to Home</NuxtLink>
  </div>
</template>

<script>


export default {
  async asyncData({ $content }) {
    const items = await $content('laptops').only(['brand']).fetch()
    const brands = [...new Set(items.map(i => i.brand))]
    return { brands }
  }
}
</script>
