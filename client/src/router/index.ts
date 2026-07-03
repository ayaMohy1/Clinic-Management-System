import { createRouter, createWebHistory } from 'vue-router'

import MainLayout from '../layout/MainLayout.vue'
import Appointment from '../pages/Appointment.vue'
import DoctorProfile from '../pages/DoctorProfile.vue'
import DoctorsList from '../pages/DoctorsList.vue'
import PatientProfile from '../pages/PatientProfile.vue'
import DoctorItem from '../pages/DoctorItem.vue'
import PatientsList from '../pages/PatientsList.vue'
import Login from "@/pages/login.vue";
import Register from "@/pages/register.vue";


const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      component: MainLayout,
      children: [
        {
          path: '',
          name: 'appointment',
          component: Appointment,
        },
        {
          path: 'doctor-profile',
          name: 'doctor-profile',
          component: DoctorProfile,
        },
        {
          path: 'doctors-list',
          name: 'doctors-list',
          component: DoctorsList,
        },
        {
          path: 'doctor/:id',
          name: 'doctor-item',
          component: DoctorItem,
          props: true,
        },

        {
          path: 'patient-profile',
          name: 'patient-profile',
          component: PatientProfile,
        },
        {
          path: 'patients-list',
          name: 'patients-list',
          component: PatientsList,
        },
      ],
    },
    {
      path:'/login',
      component: Login,
    },
    {
      path:'/register',
      component: Register,
    }
  ],
})


router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  const expiration = localStorage.getItem('tokenExpiration')

  const publicPages = ['/login', '/register']
  const isPublic = publicPages.includes(to.path)

  let isAuthenticated = false

  if (token && expiration) {
    const expirationTime = Number(expiration)

    if (Date.now() < expirationTime) {
      // Token is still valid
      isAuthenticated = true
    } else {
      // Token expired
      localStorage.removeItem('token')
      localStorage.removeItem('tokenExpiration')
    }
  }

  // Not authenticated and trying to access protected page
  if (!isAuthenticated && !isPublic) {
    return next('/login')
  }

  // Already authenticated and trying to access login/register
  if (isAuthenticated && isPublic) {
    return next('/')
  }

  next()
})
export default router
