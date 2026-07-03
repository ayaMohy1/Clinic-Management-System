import api from "@/api/axios.ts";
import type {AppointmentStatusCount, Appointment} from "@/types/appointments.ts";

export const getAppointmentStatusCounts= async ()=>{
    const result= await api.get<AppointmentStatusCount>("/appointment/status-counts")
    return result.data
}
export const getAppointments= async ()=>{
    const result= await api.get<Appointment>("/appointment/today")
    return result.data
}


export const getDoctorAppointments= async (id: number)=>{
    const result= await api.get<Appointment>(`/appointment/today?doctor_id=${id}`)
    return result.data
}