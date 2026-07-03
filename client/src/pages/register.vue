
<template>
  <section class="auth-page">
    <div class="auth-container">
      <header class="auth-header">
        <p class="module-page__eyebrow">Welcome back</p>

        <h1 class="module-page__title">
          Sign in to Clinic Management
        </h1>

        <p class="module-page__copy">
          Access patient records, appointments, and doctor schedules
          from one secure place.
        </p>
      </header>

      <article class="module-card auth-card">
        <div class="auth-card__header">
          <div>
            <p class="module-card__label">Authentication</p>

            <h3>Login to your account</h3>

            <p class="auth-card__copy">
              Enter your credentials to continue.
            </p>
          </div>

          <span class="mini-pill">
            {{ loading ? 'Signing in...' : 'Secure access' }}
          </span>
        </div>

        <form
          class="auth-form"
          @submit.prevent="onSubmit"
        >
          <div class="form-group">
            <label
              for="username"
              class="form-label"
            >
              Username
            </label>

            <input
              id="username"
              v-model="username"
              type="text"
              class="form-input"
              placeholder="Enter your username"
              autocomplete="username"
            />
          </div>

            <div class="form-group">
            <label
              for="email"
              class="form-label"
            >
              Email
            </label>

            <input
              id="email"
              v-model="email"
              type="email"
              class="form-input"
              placeholder="Enter your email"
              autocomplete="email"
            />
          </div>

          <div class="form-group">
            <label
              for="password"
              class="form-label"
            >
              Password
            </label>

            <input
              id="password"
              v-model="password"
              type="password"
              class="form-input"
              placeholder="Enter your password"
              autocomplete="current-password"
            />
          </div>

          <div
            v-if="errorMessage"
            class="form-error"
          >
            {{ errorMessage }}
          </div>

          <button
            type="submit"
            class="btn auth-button"
            :disabled="loading"
          >
            {{ loading ? 'Signing in...' : 'Register' }}
          </button>

            <p class="auth-card__copy">
              Already have an account
                <router-link  to="/login" class="btn-primary">Login</router-link>
            </p>
        </form>
      </article>
    </div>
  </section>
</template>


<script setup lang="ts">
import { ref } from 'vue'
import { useRouter } from 'vue-router'

import { registerUser } from '@/services/authService'
import type { RegisterPayload } from '@/types/auth'

const router = useRouter()

const email = ref('')
const password = ref('')

const loading = ref(false)
const errorMessage = ref('')

const onSubmit = async () => {
  errorMessage.value = ''

  if (!email.value || !password.value) {
    errorMessage.value = 'Please enter all fields.'
    return
  }

  loading.value = true

  try {
    const payload: RegisterPayload = {
      username: username.value,
      email: email.value,
      password: password.value,
    }

    const response = await registerUser(payload)


    if (!response.status == 200) {
      errorMessage.value = 'Invalid email or password.'
      return
    }


    await router.push('/')
  } catch (error: any) {
    errorMessage.value =
      error?.response?.data?.detail ||
      'Unable to login right now. Please try again.'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.auth-page {
  min-height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  padding: 2rem;
}

.auth-container {
  width: 100%;
  max-width: 500px;
}

.auth-header {
  margin-bottom: 2rem;
}

.auth-card {
  padding: 2rem;
}
.btn-primary{
  color: #2563eb;
}
.auth-card__header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 1rem;
  margin-bottom: 2rem;
}

.auth-card__copy {
  margin-top: 0.5rem;
  color:  #6b7280;
}

.auth-form {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.form-label {
  font-weight: 600;
  font-size: 0.95rem;
}

.form-input {
  width: 100%;
  padding: 0.875rem 1rem;
  border: 1px solid #d1d5db;
  border-radius: 12px;
  font-size: 1rem;
  transition:
    border-color 0.2s ease,
    box-shadow 0.2s ease;
}

.form-input:focus {
  outline: none;
  border-color:  #2563eb;
  box-shadow: 0 0 0 3px rgb(37 99 235 / 0.15);
}

.form-error {
  padding: 0.875rem 1rem;
  border-radius: 12px;
  background: rgb(239 68 68 / 0.1);
  color: #dc2626;
  font-size: 0.95rem;
}

.auth-button {
  width: 100%;
  margin-top: 0.5rem;
}

.auth-button:disabled {
  opacity: 0.7;
  cursor: not-allowed;
}
</style>