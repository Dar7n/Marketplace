<script setup>
import { computed, ref } from 'vue';

const categories = ['Все', 'Электроника', 'Дом', 'Одежда', 'Спорт'];
const selectedCategory = ref('Все');
const search = ref('');
const sortBy = ref('popular');
const cart = ref([]);

const products = [
  {
    id: 1,
    title: 'Беспроводные наушники Nova',
    category: 'Электроника',
    price: 8990,
    rating: 4.8,
    orders: 1240,
    badge: 'Хит',
    image: 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?auto=format&fit=crop&w=900&q=80'
  },
  {
    id: 2,
    title: 'Умная лампа Aura',
    category: 'Дом',
    price: 3490,
    rating: 4.6,
    orders: 820,
    badge: 'Скидка',
    image: 'https://images.unsplash.com/photo-1513506003901-1e6a229e2d15?auto=format&fit=crop&w=900&q=80'
  },
  {
    id: 3,
    title: 'Кроссовки Pulse Runner',
    category: 'Спорт',
    price: 11990,
    rating: 4.7,
    orders: 640,
    badge: 'Новинка',
    image: 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?auto=format&fit=crop&w=900&q=80'
  },
  {
    id: 4,
    title: 'Рюкзак City Pack',
    category: 'Одежда',
    price: 5290,
    rating: 4.5,
    orders: 430,
    badge: 'Топ',
    image: 'https://images.unsplash.com/photo-1553062407-98eeb64c6a62?auto=format&fit=crop&w=900&q=80'
  },
  {
    id: 5,
    title: 'Кофеварка Barista Mini',
    category: 'Дом',
    price: 15990,
    rating: 4.9,
    orders: 510,
    badge: 'Премиум',
    image: 'https://images.unsplash.com/photo-1495474472287-4d71bcdd2085?auto=format&fit=crop&w=900&q=80'
  },
  {
    id: 6,
    title: 'Смарт-часы Vector',
    category: 'Электроника',
    price: 12990,
    rating: 4.7,
    orders: 930,
    badge: 'Выбор',
    image: 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?auto=format&fit=crop&w=900&q=80'
  }
];

const filteredProducts = computed(() => {
  const normalizedSearch = search.value.trim().toLowerCase();

  const result = products.filter((product) => {
    const matchesCategory =
      selectedCategory.value === 'Все' || product.category === selectedCategory.value;
    const matchesSearch = product.title.toLowerCase().includes(normalizedSearch);

    return matchesCategory && matchesSearch;
  });

  return [...result].sort((a, b) => {
    if (sortBy.value === 'priceAsc') return a.price - b.price;
    if (sortBy.value === 'priceDesc') return b.price - a.price;
    if (sortBy.value === 'rating') return b.rating - a.rating;
    return b.orders - a.orders;
  });
});

const total = computed(() => cart.value.reduce((sum, item) => sum + item.price, 0));

function addToCart(product) {
  cart.value.push(product);
}

function formatPrice(value) {
  return new Intl.NumberFormat('ru-RU').format(value);
}
</script>

<template>
  <main class="page">
    <header class="topbar">
      <a class="brand" href="#" aria-label="MarketHub">
        <span class="brand-mark">M</span>
        <span>MarketHub</span>
      </a>

      <label class="search">
        <span class="sr-only">Поиск товаров</span>
        <input v-model="search" type="search" placeholder="Найти товары" />
      </label>

      <aside class="cart-pill" aria-label="Корзина">
        <span>{{ cart.length }} товаров</span>
        <strong>{{ formatPrice(total) }} ₽</strong>
      </aside>
    </header>

    <section class="hero">
      <div class="hero-copy">
        <p class="eyebrow">Быстрые покупки каждый день</p>
        <h1>Маркетплейс с товарами для дома, спорта и работы</h1>
        <p>
          Подберите популярные товары, сравните цены и добавьте нужное в корзину за пару кликов.
        </p>
      </div>
      <div class="hero-panel" aria-label="Промо подборка">
        <span>До 30%</span>
        <strong>на подборку недели</strong>
      </div>
    </section>

    <section class="catalog">
      <div class="catalog-toolbar">
        <nav class="categories" aria-label="Категории">
          <button
            v-for="category in categories"
            :key="category"
            type="button"
            :class="{ active: selectedCategory === category }"
            @click="selectedCategory = category"
          >
            {{ category }}
          </button>
        </nav>

        <label class="sort">
          <span>Сортировка</span>
          <select v-model="sortBy">
            <option value="popular">По популярности</option>
            <option value="rating">По рейтингу</option>
            <option value="priceAsc">Сначала дешевле</option>
            <option value="priceDesc">Сначала дороже</option>
          </select>
        </label>
      </div>

      <div class="products">
        <article v-for="product in filteredProducts" :key="product.id" class="product-card">
          <div class="product-image">
            <img :src="product.image" :alt="product.title" />
            <span>{{ product.badge }}</span>
          </div>
          <div class="product-info">
            <p>{{ product.category }}</p>
            <h2>{{ product.title }}</h2>
            <div class="meta">
              <span>★ {{ product.rating }}</span>
              <span>{{ product.orders }} заказов</span>
            </div>
            <div class="buy-row">
              <strong>{{ formatPrice(product.price) }} ₽</strong>
              <button type="button" @click="addToCart(product)">В корзину</button>
            </div>
          </div>
        </article>

        <p v-if="filteredProducts.length === 0" class="empty">
          Ничего не найдено. Попробуйте изменить поиск или категорию.
        </p>
      </div>
    </section>
  </main>
</template>
