export interface AppointmentStatusCount{
    waiting:string
    in_progress:string
    completed:string
    no_show:string
}

export interface Appointment{
    id: number
    appointment_date: string
    specialization: string
    status:string
    type: string
    patient_id: number
    doctor_id: number
    notes: string
}