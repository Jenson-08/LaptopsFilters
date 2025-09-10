<template>
  <div class="container">
    <h1>Processors</h1>
    <ul class="article-list">
      <li v-for="cpu in processors" :key="cpu" class="article-card">
        <NuxtLink :to="`/processor/${cpu}`">{{ cpu }}</NuxtLink>
      </li>
    </ul>
    <NuxtLink to="/" class="nav-link">← Back to Home</NuxtLink>
  </div>
</template>

<script>
export default {
  async asyncData({ $content }) {
    const items = await $content('laptops').only(['processor']).fetch()
    const processors = [...new Set(items.map(i => i.processor))]
    return { processors }
  }
}
</script>
