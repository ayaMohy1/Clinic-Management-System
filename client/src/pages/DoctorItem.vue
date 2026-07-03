<script setup lang="ts">
import { getDoctorById} from "@/services/doctorsService.ts";
import {getDoctorAppointments} from "@/services/appointmentService.ts"
import { useRoute } from 'vue-router'
import {onMounted, ref} from "vue";
import {formatText, formatTime} from "@/utils/formatters.ts";

const route = useRoute()
const doctorData = ref({
  full_name: "",
  specialization: "",
  status: "",
  experience_years: 0,
  title: "",
  wing: "",
  room_number: "",
  work_mode: "",
})
const doctorTimeline = ref()
onMounted(async () => {
  try {
    const id = Number(route.params.id);
    const [result1, result2] = await Promise.all([getDoctorById(id), getDoctorAppointments(id)])
    doctorData.value = result1
    doctorTimeline.value = result2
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
      <article class="module-card">
        <h3>Profile</h3>
        <div class="module-stack">
          <div class="module-row">
            <div>
              <strong>{{doctorData.full_name}}</strong>
              <small>{{doctorData.specialization}}</small>
            </div>
            <span class="mini-pill">{{doctorData.status}}</span>
          </div>
          <div class="module-row">
            <div>
              <strong>Experience</strong>
              <small>{{doctorData.experience_years}} years in clinical care</small>
            </div>
            <span class="mini-pill">{{doctorData.title}}</span>
          </div>
          <div class="module-row">
            <div>
              <strong>Location</strong>
              <small>{{doctorData.wing}} - {{doctorData.room_number}}</small>
            </div>
            <span class="mini-pill">{{doctorData.work_mode}}</span>
          </div>
        </div>
      </article>

      <article class="module-card module-card--solid">
        <h3>Today</h3>
        <ul class="module-list--bare">
          <li v-for="item in doctorTimeline">
            <strong>{{formatTime(item?.appointment_date)}}</strong>
            <span>{{formatText(item?.type)}}</span>
          </li>
        </ul>
      </article>
    </div>
  </section>
</template>
