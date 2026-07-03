<script setup lang="ts">
import {onMounted, ref} from "vue";
import {getAppointmentStatusCounts,getAppointments} from "@/services/appointmentService.ts"
import type {AppointmentStatusCount,Appointment} from "@/types/appointments.ts";
import {formatText, appointmentStatusMap, formatTime} from "@/utils/formatters.ts"
import { computed } from "vue";

const appointmentBoardCount = ref<AppointmentStatusCount>()
const appointments = ref<Appointment>()
const formattedAppointmentBoard = computed(() => {
  if (!appointmentBoardCount.value) return [];

  return Object.entries(appointmentBoardCount.value).map(([key, value]) => {
    const meta = appointmentStatusMap[key as keyof typeof appointmentStatusMap];

    return {
      key,
      count: value,
      label: meta?.label ?? key,
      description: meta?.description ?? "",
    };
  });
});

onMounted(async () => {
  try{
    const [result1, result2] =await Promise.all([getAppointmentStatusCounts(), getAppointments()])
    appointmentBoardCount.value = result1
    appointments.value = result2
  }
  catch (error){
    console.log(error)
  }

})
</script>

<template>
  <section class="module-page">
    <header class="module-page__header">
      <div>
        <p class="module-page__eyebrow">Scheduling</p>
        <h1 class="module-page__title">Appointment board</h1>
        <p class="module-page__copy">
          Review today's bookings, queue flow, and the next appointments that need attention.
        </p>
      </div>

    </header>

    <div class="module-grid module-grid--four">

      <article class="module-card" :class="index==3 && 'module-card--solid'" v-for="(item, index) in formattedAppointmentBoard">
        <p class="module-card__label" >{{formatText(item.label)}}</p>
        <div class="module-card__value">{{item.count}}</div>
        <p class="module-card__copy">{{item.description}}</p>
      </article>
    </div>

    <div class="module-grid module-grid--two">
      <article class="module-card">
        <h3>Today's timeline</h3>
        <ul class="module-list--bare">
          <li v-for="item in appointments">
            <strong>{{formatTime(item.appointment_date)}}</strong>
            <span>{{item.doctor_name}} - {{item.specialization}}</span>
          </li>
          <li>
            <strong>09:30</strong>
            <span>Marcus Lee - follow-up</span>
          </li>
          <li>
            <strong>11:00</strong>
            <span>Ella Gomez - intake review</span>
          </li>
        </ul>
      </article>

      <article class="module-card module-card--solid">
        <h3>Booking rules</h3>
        <div class="module-stack">
          <div class="module-row">
            <div>
              <strong>Same-day bookings</strong>
              <small>Allowed until 2:00 PM</small>
            </div>
            <span class="mini-pill">Open</span>
          </div>
          <div class="module-row">
            <div>
              <strong>Follow-ups</strong>
              <small>Auto-prioritized in the queue</small>
            </div>
            <span class="mini-pill">Ready</span>
          </div>
        </div>
      </article>
    </div>
  </section>
</template>
