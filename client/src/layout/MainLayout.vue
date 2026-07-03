<template>
  <div class="clinic-shell">
    <div class="clinic-shell__glow clinic-shell__glow--one"></div>
    <div class="clinic-shell__glow clinic-shell__glow--two"></div>

    <aside class="clinic-sidebar">
      <div class="clinic-brand">
        <div class="clinic-brand__mark">CM</div>
        <div>
          <p class="clinic-brand__eyebrow">Clinic Management</p>
          <h1>Northwind Health</h1>
        </div>
      </div>

      <nav class="clinic-nav" aria-label="Primary">
        <RouterLink
          v-for="item in navItems"
          :key="item.to"
          :to="item.to"
          class="clinic-nav__link"
        >
          <span>
            <strong>{{ item.label }}</strong>
            <small>{{ item.hint }}</small>
          </span>
          <span class="clinic-nav__chevron">></span>
        </RouterLink>
      </nav>

      <div class="clinic-sidebar__panel">
        <p class="clinic-sidebar__label">Today</p>
        <strong>{{ todayLabel }}</strong>
        <p>Shift coverage is stable. Use the schedule to keep follow-ups in motion.</p>
      </div>
    </aside>

    <div class="clinic-workspace">
      <header class="clinic-topbar">
        <div>
          <p class="clinic-topbar__eyebrow">{{ currentSection.eyebrow }}</p>
          <h2>{{ currentSection.title }}</h2>
        </div>

        <div class="clinic-topbar__actions">
          <RouterLink to="/doctor-profile" class="clinic-button">profile</RouterLink>
        </div>
      </header>
      <section class="clinic-grid">
        <div class="clinic-content">
          <div class="clinic-content__body">
            <RouterView />
          </div>
        </div>


      </section>
    </div>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { RouterLink, RouterView, useRoute } from 'vue-router'

import '../styles/main-layout.css'

const navItems = [
  { to: '/', label: 'Appointment', hint: 'Schedule' },
  { to: '/doctor-profile', label: 'Doctor Profile', hint: 'Clinician detail' },
  { to: '/doctors-list', label: 'Doctors List', hint: 'Team directory' },
  { to: '/patients-list', label: 'Patients List', hint: 'Registry' },
] as const

const sectionCopy = {
  appointment: {
    eyebrow: 'Scheduling',
    title: 'Appointment board',
    description: "See today's bookings, the queue, and what needs attention first.",
  },
  'doctor-profile': {
    eyebrow: 'Clinician',
    title: 'Doctor profile',
    description: "Review an individual doctor's workload, specialty, and availability.",
  },
  'doctors-list': {
    eyebrow: 'Team',
    title: 'Doctors list',
    description: 'Keep a clear view of the full care team and their active shifts.',
  },
  'patient-profile': {
    eyebrow: 'Record',
    title: 'Patient profile',
    description: 'Open a patient record to check history, notes, and the next step.',
  },
  'patients-list': {
    eyebrow: 'Registry',
    title: 'Patients list',
    description: 'Scan the patient registry and find the right record quickly.',
  },
} as const

type SectionName = keyof typeof sectionCopy

const route = useRoute()

const currentSection = computed(() => {
  const routeName = route.name

  if (typeof routeName === 'string' && routeName in sectionCopy) {
    return sectionCopy[routeName as SectionName]
  }

  return sectionCopy.appointment
})

const todayLabel = new Intl.DateTimeFormat('en-US', {
  weekday: 'long',
  month: 'short',
  day: 'numeric',
}).format(new Date())

const metrics = [
  { label: 'Check-ins', value: '18', detail: '+4 from yesterday' },
  { label: 'Doctors on duty', value: '6', detail: '2 specialties covered' },
  { label: 'Open slots', value: '12', detail: 'Next 4 hours' },
]
</script>
