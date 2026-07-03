<script setup lang="ts">
</script>

<template>
  <section class="module-page">
    <header class="module-page__header">
      <div>
        <p class="module-page__eyebrow">Record</p>
        <h1 class="module-page__title">Patient profile</h1>
        <p class="module-page__copy">
          Open a patient record to check history, notes, and the next step in care.
        </p>
      </div>

      <span class="mini-pill">MRN 2048</span>
    </header>

    <div class="module-grid module-grid--two">
      <article class="module-card">
        <h3>Patient details</h3>
        <div class="module-stack">
          <div class="module-row">
            <div>
              <strong>Ravi Shah</strong>
              <small>Age 42 - male</small>
            </div>
            <span class="mini-pill">Stable</span>
          </div>
          <div class="module-row">
            <div>
              <strong>Primary contact</strong>
              <small>(555) 014-2234</small>
            </div>
            <span class="mini-pill">Verified</span>
          </div>
          <div class="module-row">
            <div>
              <strong>Last visit</strong>
              <small>Today at 09:30 AM</small>
            </div>
            <span class="mini-pill">Recent</span>
          </div>
        </div>
      </article>

      <article class="module-card module-card--solid">
        <h3>Care notes</h3>
        <ul class="module-list--bare">
          <li>
            <strong>Medication</strong>
            <span>Refill requested</span>
          </li>
          <li>
            <strong>Lab work</strong>
            <span>Results pending review</span>
          </li>
          <li>
            <strong>Follow-up</strong>
            <span>Booked for next week</span>
          </li>
        </ul>
      </article>
    </div>
  </section>
</template>
