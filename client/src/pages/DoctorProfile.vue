<script setup lang="ts">
import {getCurrentUser} from "@/services/authService.ts"
import {onMounted, ref} from "vue";

const profileData = ref()
onMounted(async () => {
  try {
    const result=await getCurrentUser()
    profileData.value= result

  } catch (error) {
    console.log(error)
  }
})

</script>

<template>
  <section class="module-page">
    <header class="module-page__header">
      <div>
        <p class="module-page__eyebrow">Clinician</p>
        <h1 class="module-page__title">Doctor profile</h1>
        <p class="module-page__copy">
          Open a clinician record to see workload, specialties, and the next steps for the shift.
        </p>
      </div>

      <span class="mini-pill">On duty</span>
    </header>

    <div class="module-grid module-grid--two">
      <article class="module-card"  v-if="profileData">
        <h3>Profile</h3>
        <div class="module-stack">
          <div class="module-row">
            <div>
              <strong>{{profileData.full_name}}</strong>
              <small>{{profileData.specialization}}</small>
            </div>
            <span class="mini-pill">{{profileData.status}}</span>
          </div>
          <div class="module-row">
            <div>
              <strong>Experience</strong>
              <small>{{profileData.experience_years}} years in clinical care</small>
            </div>
            <span class="mini-pill">{{profileData.title}}</span>
          </div>
          <div class="module-row">
            <div>
              <strong>Location</strong>
              <small>{{profileData.wing}} - {{profileData.room_number}}</small>
            </div>
            <span class="mini-pill">{{profileData.work_mode}}</span>
          </div>
        </div>
      </article>
    </div>
  </section>
</template>
