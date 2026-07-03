export interface Doctor {
    id: number
    full_name: string
    phone: string
    age: number
    specialization: string
    title: string
    experience_years: number
    bio: string
    status: string
    work_mode: string
    wing: string
    room_number: string
}

export interface DoctorPayload{
    full_name: string
    phone: string
    age: number
    specialization:string
}