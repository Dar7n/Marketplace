<script setup>
import { computed, onMounted, ref } from 'vue';

const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';

const categories = ['Все', 'Электроника', 'Дом', 'Одежда', 'Спорт'];
const selectedCategory = ref('Все');
const search = ref('');
const sortBy = ref('popular');
const cart = ref([]);
const products = ref([]);
const isLoading = ref(true);
const errorMessage = ref('');
const authToken = ref(localStorage.getItem('authToken') || '');
const currentUser = ref(null);
const authMode = ref('login');
const authForm = ref({
  username: '',
  password: '',
});
const authMessage = ref('');
const isAuthLoading = ref(false);

const filteredProducts = computed(() => {
  const normalizedSearch = search.value.trim().toLowerCase();

  const result = products.value.filter((product) => {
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
const isLoggedIn = computed(() => Boolean(currentUser.value));

async function loadProducts() {
  isLoading.value = true;
  errorMessage.value = '';

  try {
    const response = await fetch(`${API_URL}/products`);

    if (!response.ok) {
      throw new Error(`API returned ${response.status}`);
    }

    products.value = await response.json();
  } catch (error) {
    errorMessage.value = 'Не удалось загрузить товары из backend API.';
    console.error(error);
  } finally {
    isLoading.value = false;
  }
}

function addToCart(product) {
  cart.value.push(product);
}

async function loadCurrentUser() {
  if (!authToken.value) return;

  try {
    const response = await fetch(`${API_URL}/auth/me`, {
      headers: {
        Authorization: `Bearer ${authToken.value}`,
      },
    });

    if (!response.ok) {
      throw new Error(`API returned ${response.status}`);
    }

    currentUser.value = await response.json();
  } catch (error) {
    authToken.value = '';
    currentUser.value = null;
    localStorage.removeItem('authToken');
    console.error(error);
  }
}

async function submitAuth() {
  authMessage.value = '';
  isAuthLoading.value = true;

  try {
    const payload = {
      username: authForm.value.username.trim(),
      password: authForm.value.password,
    };

    if (authMode.value === 'register') {
      const registerResponse = await fetch(`${API_URL}/auth/register`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      });

      if (!registerResponse.ok) {
        throw new Error(registerResponse.status === 400 ? 'Такой пользователь уже есть' : 'Ошибка регистрации');
      }
    }

    const loginResponse = await fetch(`${API_URL}/auth/login`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload),
    });

    if (!loginResponse.ok) {
      throw new Error('Неверный логин или пароль');
    }

    const token = await loginResponse.json();
    authToken.value = token.access_token;
    localStorage.setItem('authToken', token.access_token);
    authForm.value.password = '';
    await loadCurrentUser();
  } catch (error) {
    authMessage.value = error.message;
  } finally {
    isAuthLoading.value = false;
  }
}

function logout() {
  authToken.value = '';
  currentUser.value = null;
  localStorage.removeItem('authToken');
}

function formatPrice(value) {
  return new Intl.NumberFormat('ru-RU').format(value);
}

onMounted(() => {
  loadProducts();
  loadCurrentUser();
});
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
        <strong>{{ formatPrice(total) }} ₸</strong>
      </aside>

      <section class="auth-panel" aria-label="Авторизация">
        <div v-if="isLoggedIn" class="user-box">
          <span>{{ currentUser.username }}</span>
          <button type="button" @click="logout">Выйти</button>
        </div>

        <form v-else class="auth-form" @submit.prevent="submitAuth">
          <div class="auth-tabs">
            <button
              type="button"
              :class="{ active: authMode === 'login' }"
              @click="authMode = 'login'"
            >
              Войти
            </button>
            <button
              type="button"
              :class="{ active: authMode === 'register' }"
              @click="authMode = 'register'"
            >
              Регистрация
            </button>
          </div>
          <label>
            <span class="sr-only">Логин</span>
            <input
              v-model="authForm.username"
              type="text"
              minlength="3"
              maxlength="80"
              placeholder="Логин"
              required
            />
          </label>
          <label>
            <span class="sr-only">Пароль</span>
            <input
              v-model="authForm.password"
              type="password"
              minlength="6"
              maxlength="72"
              placeholder="Пароль"
              required
            />
          </label>
          <button type="submit" :disabled="isAuthLoading">
            {{ isAuthLoading ? 'Подождите...' : authMode === 'login' ? 'Войти' : 'Создать аккаунт' }}
          </button>
          <p v-if="authMessage" class="auth-error">{{ authMessage }}</p>
        </form>
      </section>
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

      <p v-if="isLoading" class="empty">Загрузка товаров...</p>
      <p v-else-if="errorMessage" class="empty">{{ errorMessage }}</p>

      <div v-else class="products">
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
              <strong>{{ formatPrice(product.price) }} ₸</strong>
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
