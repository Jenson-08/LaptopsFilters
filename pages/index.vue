<template>
  <div>
    <!-- Header fuera del container -->
    <SiteHeader />

    <div class="container">
      <div class="row main-content">
        <h2>Laptops Categories</h2>

        <nav class="categories-nav">
          <div class="category-item">
            <NuxtLink to="/brand">Brands</NuxtLink>
            <img src="/images/laptops.png" alt="Brands" class="category-image" />
          </div>

          <div class="category-item">
            <NuxtLink to="/operating_system">Operating System</NuxtLink>
            <img src="/images/opsystem.jpg" alt="Operative System" class="category-image" />
          </div>

          <div class="category-item">
            <NuxtLink to="/processor">Processors</NuxtLink>
            <img src="/images/processor.jpg" alt="Processors" class="category-image"/>
          </div>
        </nav>
      </div>
    </div>

    <!-- Footer fuera del container -->
    <SiteFooter />
  </div>
</template>

<script>
import SiteHeader from '@/components/global/SiteHeader.vue'
import SiteFooter from '@/components/global/SiteFooter.vue'

export default {
  components: {
    SiteHeader,
    SiteFooter
  }
}
</script>

<style scoped>
.category-image {
  width: 180px !important;
  height: 120px !important;
  object-fit: cover !important;
  border-radius: 8px;
  margin-top: 0.8rem;
  display: block;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.categories-nav {
  margin-bottom: 2rem;
  display: flex;
  justify-content: center;    
  gap: 3rem;                  
  flex-wrap: wrap;            
}

.category-item {
  display: flex;
  flex-direction: column;     
  align-items: center;        
  cursor: pointer;
  width: 180px;               
}

.category-item a {
  padding: 0.6rem 1.2rem;
  background-color: #6a6d6d !important;
  border-radius: 6px;
  text-decoration: none;
  color: #fff !important;
  font-weight: 600;
  font-size: 1.3rem;
  text-align: center;
  width: 100%;
  transition: background-color 0.3s, color 0.3s;
}

.category-item a:hover {
  background-color: #555 !important;
  color: #5081ea !important;
}

.category-item img {
  margin-top: 0.8rem;
  width: 100%;
  height: auto;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(194, 21, 21, 0.1);
  object-fit: cover;
}

.main-content h2 {
  text-align: center;
  margin-bottom: 1.5rem;
}
</style>
