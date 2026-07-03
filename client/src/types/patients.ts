export interface Patient{
    id: number
    full_name: string
    phone: string
    age: number
    specialization:string
}

export interface PatientPayload{
    full_name: string
    phone: string
    age: number
    specialization:string
}