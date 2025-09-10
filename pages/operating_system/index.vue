<template>
  <div class="container">
    <h1>Operating System</h1>
    <ul class="article-list">
      <li v-for="op in operating_systems" :key="op" class="article-card">
        <NuxtLink :to="`/operating_system/${op}`">{{ op }}</NuxtLink>
      </li>
    </ul>
    <NuxtLink to="/" class="nav-link">← Back to Home</NuxtLink>
  </div>
</template>

<script>
import Operating_system from './_operating_system.vue';

export default {
  async asyncData({ $content }) {
    const items = await $content('laptops').only(['operating_system']).fetch()
    const operating_systems = [...new Set(items.map(i => i.operating_system))]
    return { operating_systems }
  }
}
</script>
