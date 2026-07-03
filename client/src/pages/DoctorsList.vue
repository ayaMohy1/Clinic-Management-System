<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { getAllDoctors } from '@/services/doctorsService.ts'
import type { Doctor } from '@/types/doctors.ts'

const doctorsList = ref<Doctor[]>([])
const isLoading = ref(true)
const loadError = ref('')
const router = useRouter()

const handleClick=(id: string) => {
  console.log(id)
  router.push({ path: `/doctor/${id}` })
}
onMounted(async () => {
  try {
    doctorsList.value = await getAllDoctors()
  } catch {
    loadError.value = 'Unable to load doctors right now.'
  } finally {
    isLoading.value = false
  }
})
</script>

<template>
  <section class="module-page">
    <header class="module-page__header">
      <div>
        <p class="module-page__eyebrow">Team</p>
        <h1 class="module-page__title">Doctors list</h1>
        <p class="module-page__copy">
          Keep a clear view of the full care team, their specialties, and active shifts.
        </p>
      </div>

      <span class="mini-pill">
        {{ isLoading ? 'Loading...' : `${doctorsList.length} records` }}
      </span>
    </header>

    <article class="module-card doctors-table-card">
      <div class="doctors-table-card__header">
        <div>
          <p class="module-card__label">Directory</p>
          <h3>Registered doctors</h3>
          <p class="doctors-table-card__copy">
            Name, phone, age, and specialization for each clinician record.
          </p>
        </div>
      </div>

      <div v-if="isLoading" class="table-state">Loading doctors...</div>

      <div v-else-if="loadError" class="table-state table-state--error">
        {{ loadError }}
      </div>

      <div v-else-if="doctorsList.length" class="table-scroll">
        <table class="doctors-table">
          <thead>
            <tr>
              <th scope="col">ID</th>
              <th scope="col">Full name</th>
              <th scope="col">Phone</th>
              <th scope="col">Age</th>
              <th scope="col">Specialization</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="doctor in doctorsList" :key="doctor.id" @click="handleClick(doctor.id)">
              <td data-label="ID">#{{ doctor.id }}</td>
              <td data-label="Full name">
                <strong>{{ doctor.full_name }}</strong>
              </td>
              <td data-label="Phone">{{ doctor.phone }}</td>
              <td data-label="Age">{{ doctor.age }}</td>
              <td data-label="Specialization">
                <span class="specialization-pill">{{ doctor.specialization }}</span>
              </td>
            </tr>
          </tbody>
        </table>
      </div>

      <div v-else class="table-state">No doctors found.</div>
    </article>
  </section>
</template>

<style scoped src="../styles/doctors-list.css"></style>
